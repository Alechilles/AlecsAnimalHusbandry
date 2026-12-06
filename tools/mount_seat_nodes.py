"""Builds the mount models that carry a rider seat node for Hytale 0.8.

Hytale 0.8 seats the rider of a native NPC mount on a node of the mount's model. The old offset in blocks
(MountAnchorX/Y/Z) is gone. Vanilla names the node "Mount-Attachment" and only the Horse, Camel, Ram and
Skeleton Horse models have one. For every other species this pack lets you ride, this script writes a copy of
the vanilla model with that one node added. A copy sits on the vanilla model's own path, so it replaces the
vanilla file for every animal of the species, tamed or wild, new or already in a save. Nothing else in a copy
differs from vanilla.

Run it after every game update, and whenever a seat in SEATS changes:

    python tools/mount_seat_nodes.py --assets <path to the game's Assets.zip>
    python tools/mount_seat_nodes.py --assets <path to the game's Assets.zip> --check

--check writes nothing and fails when a copy in the pack is not what the script would build, which is what
happens when a game update changed a vanilla model. It also fails when vanilla has gained its own seat node
for a species: remove that entry from SEATS and delete the copy.

How the client places the seat (Entity.TryComputeNodeOffset in the 0.8 client): it adds up the rest pose from
the node to the root, position + rotate(shape offset) + rotate(what came before), each with the node's own
orientation. Animations are not applied. The offset in blocks in the mount's body frame is then
(-x, y, -z) * model scale / 64. So a seat of (X, Y, Z) blocks is a rest position of (-X, Y, -Z) * 64 / scale
model units, and the node scales with the animal.
"""
from __future__ import annotations

import argparse
import json
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
NODE_NAME = "Mount-Attachment"
UNITS_PER_BLOCK = 64.0

# Model folder under Common/NPC -> seat in blocks (right, up, toward the tail: the values MountAnchorX/Y/Z
# had), the model scale the seat is right at (the middle of the Model asset's MinScale and MaxScale), and the
# node the seat hangs from. Vanilla hangs it from Belly; a model whose Belly is missing or has no children
# uses Pelvis, which puts the rider in the same place. A model shared by species with different old offsets
# uses their average (Tiger_Sabertooth: Sabertooth Tiger and Snow Leopard).
SEATS = {
    "Beast/Bear_Grizzly": ((0, 1.75, 0.1), 1.075, "Belly"),
    "Beast/Bear_Polar": ((0, 1.7, 0.1), 1.075, "Belly"),
    "Beast/Emberwulf": ((0, 1.9, 0), 1.0, "Belly"),
    "Beast/Raptor_Cave": ((0, 1.55, 0.2), 1.05, "Belly"),
    "Beast/Rex_Cave": ((0, 3, 0), 1.05, "Belly"),
    "Beast/Scorpion": ((0, 0.6, 0.1), 1.0, "Belly"),
    "Beast/Spider": ((0, 0.6, 0.1), 1.0, "Belly"),
    "Beast/Spider_Cave": ((0, 0.6, 0.1), 1.0, "Belly"),
    "Beast/Tiger_Sabertooth": ((0, 1.175, 0.05), 1.0, "Pelvis"),
    "Beast/Toad_Rhino": ((0, 1.3, 0.1), 1.0, "Belly"),
    "Beast/Wolf": ((0, 1, 0), 0.85, "Belly"),
    "Livestock/Bison": ((0, 2, 0), 1.2, "Belly"),
    "Livestock/Cow": ((0, 1.6, 0), 1.0, "Belly"),
    "Livestock/Mouflon": ((0, 0.7, 0.2), 1.0, "Belly"),
    "Swimming_Beast/Crab": ((0, 0.6, 0.1), 1.0, "Belly"),
    "Swimming_Beast/Crocodile": ((0, 1, 0), 1.25, "Belly"),
    "Swimming_Beast/Lobster": ((0, 0.6, 0.1), 1.0, "Pelvis"),
    "Wildlife/Antelope": ((0, 1.45, 0.2), 1.0, "Belly"),
    "Wildlife/Deer": ((0, 1.1, 0.2), 0.875, "Belly"),
    "Wildlife/Moose": ((0, 1.9, 0.1), 1.1, "Belly"),
    "Wildlife/Mosshorn": ((0, 1.7, 0), 1.1, "Belly"),
    "Wildlife/Tetrabird": ((0, 1.2, 0.2), 1.0, "Belly"),
    "Wildlife/Tortoise": ((0, 1.2, 0), 1.0, "Belly"),
    "Wildlife/Trillodon": ((0, 1.8, 0.15), 1.0, "Belly"),
}


def model_path(folder: str) -> str:
    return "Common/NPC/%s/Models/Model.blockymodel" % folder


# ---- rest pose math, the way the client does it


def _matrix(q: dict) -> tuple:
    """Rotation matrix of a quaternion as the client applies it. Model files round their quaternions, so
    they are not quite unit length and the matrix is not quite a rotation."""
    x, y, z, w = q.get("x", 0.0), q.get("y", 0.0), q.get("z", 0.0), q.get("w", 1.0)
    x2, y2, z2 = x + x, y + y, z + z
    wx, wy, wz = w * x2, w * y2, w * z2
    xx, xy, xz = x * x2, x * y2, x * z2
    yy, yz, zz = y * y2, y * z2, z * z2
    return (
        (1.0 - yy - zz, xy - wz, xz + wy),
        (xy + wz, 1.0 - xx - zz, yz - wx),
        (xz - wy, yz + wx, 1.0 - xx - yy),
    )


def _apply(m: tuple, v: tuple) -> tuple:
    return tuple(m[i][0] * v[0] + m[i][1] * v[1] + m[i][2] * v[2] for i in range(3))


def _inverse(m: tuple) -> tuple:
    (a, b, c), (d, e, f), (g, h, i) = m
    det = a * (e * i - f * h) - b * (d * i - f * g) + c * (d * h - e * g)
    return (
        ((e * i - f * h) / det, (c * h - b * i) / det, (b * f - c * e) / det),
        ((f * g - d * i) / det, (a * i - c * g) / det, (c * d - a * f) / det),
        ((d * h - e * g) / det, (b * g - a * h) / det, (a * e - b * d) / det),
    )


def _vec(d: dict | None) -> tuple:
    d = d or {}
    return (d.get("x", 0.0), d.get("y", 0.0), d.get("z", 0.0))


def _chains(model: dict, name: str) -> list:
    """For every node called name, the nodes from the root down to it."""
    found = []

    def walk(node: dict, above: list) -> None:
        here = above + [node]
        if node.get("name") == name:
            found.append(here)
        for child in node.get("children") or []:
            walk(child, here)

    for node in model["nodes"]:
        walk(node, [])
    return found


def _chain(model: dict, name: str) -> list:
    """Nodes from the root down to the one called name. The name must be on exactly one node."""
    found = _chains(model, name)
    if len(found) != 1:
        raise ValueError("expected one node called %s, found %d" % (name, len(found)))
    return found[0]


def rest_position(chain: list) -> tuple:
    """Rest position of the last node of the chain, in model units."""
    pos = (0.0, 0.0, 0.0)
    for node in reversed(chain):
        m = _matrix(node.get("orientation") or {})
        p = _vec(node.get("position"))
        o = _apply(m, _vec((node.get("shape") or {}).get("offset")))
        r = _apply(m, pos)
        pos = (p[0] + o[0] + r[0], p[1] + o[1] + r[1], p[2] + o[2] + r[2])
    return pos


def local_position(parent_chain: list, target: tuple) -> tuple:
    """Position to give a new child of the last node of parent_chain so that it rests at target."""
    inner = target
    for node in parent_chain:
        m = _matrix(node.get("orientation") or {})
        p = _vec(node.get("position"))
        o = _apply(m, _vec((node.get("shape") or {}).get("offset")))
        inner = _apply(_inverse(m), (inner[0] - p[0] - o[0], inner[1] - p[1] - o[1], inner[2] - p[2] - o[2]))
    return inner


def seat_target(seat: tuple, scale: float) -> tuple:
    k = UNITS_PER_BLOCK / scale
    return (-seat[0] * k, seat[1] * k, -seat[2] * k)


def seat_of(model: dict, scale: float) -> tuple:
    """Where the model's seat node puts the rider, in blocks."""
    pos = rest_position(_chain(model, NODE_NAME))
    k = scale / UNITS_PER_BLOCK
    return (-pos[0] * k, pos[1] * k, -pos[2] * k)


# ---- adding the node to the model text, so the rest of the file stays as vanilla wrote it

_SPACE = " \t\r\n"


def _skip(text: str, i: int) -> int:
    while text[i] in _SPACE:
        i += 1
    return i


def _string_end(text: str, i: int) -> int:
    i += 1
    while text[i] != '"':
        i += 2 if text[i] == "\\" else 1
    return i + 1


def _scan(text: str, i: int) -> tuple:
    """Read one JSON value at i. Returns ((kind, start, end, parts), end): parts is a dict of the members
    of an object, a list of the items of an array, and None for anything else."""
    start = i
    if text[i] == "{":
        members = {}
        i = _skip(text, i + 1)
        while text[i] != "}":
            key_end = _string_end(text, i)
            key = json.loads(text[i:key_end])
            i = _skip(text, key_end)
            if text[i] != ":":
                raise ValueError("expected ':' at %d" % i)
            members[key], i = _scan(text, _skip(text, i + 1))
            i = _skip(text, i)
            if text[i] == ",":
                i = _skip(text, i + 1)
        return ("object", start, i + 1, members), i + 1
    if text[i] == "[":
        items = []
        i = _skip(text, i + 1)
        while text[i] != "]":
            item, i = _scan(text, i)
            items.append(item)
            i = _skip(text, i)
            if text[i] == ",":
                i = _skip(text, i + 1)
        return ("array", start, i + 1, items), i + 1
    if text[i] == '"':
        end = _string_end(text, i)
        return ("value", start, end, None), end
    end = i
    while text[end] not in ",]}" + _SPACE:
        end += 1
    return ("value", start, end, None), end


def _children_of(text: str, name: str) -> list:
    """Spans of the children of the one node called name."""
    root, _ = _scan(text, _skip(text, 0))
    found = []

    def walk(node: tuple) -> None:
        members = node[3]
        label = members.get("name")
        children = members.get("children")
        if label is not None and json.loads(text[label[1]:label[2]]) == name:
            found.append(children[3] if children else [])
        for child in children[3] if children else []:
            walk(child)

    for node in root[3]["nodes"][3]:
        walk(node)
    if len(found) != 1:
        raise ValueError("expected one node called %s, found %d" % (name, len(found)))
    if not found[0]:
        raise ValueError("%s has no children to add the seat after" % name)
    return found[0]


def _number(value: float) -> str:
    value = round(value, 2) + 0.0
    return str(int(value)) if value == int(value) else repr(value)


def _node_lines(node_id: str, position: tuple) -> list:
    """The seat node, written the way vanilla writes the Horse's."""
    return [
        "{",
        '  "id": "%s",' % node_id,
        '  "name": "%s",' % NODE_NAME,
        '  "position": {"x": %s, "y": %s, "z": %s},' % tuple(_number(v) for v in position),
        '  "orientation": {"x": 0, "y": 0, "z": 0, "w": 1},',
        '  "shape": {',
        '    "type": "none",',
        '    "offset": {"x": 0, "y": 0, "z": 0},',
        '    "stretch": {"x": 1, "y": 1, "z": 1},',
        '    "settings": {',
        '      "isPiece": false',
        "    },",
        '    "textureLayout": {},',
        '    "unwrapMode": "custom",',
        '    "visible": true,',
        '    "doubleSided": false,',
        '    "shadingMode": "flat"',
        "  }",
        "}",
    ]


def _next_id(model: dict) -> str:
    ids = []

    def walk(node: dict) -> None:
        ids.append(int(node["id"]))
        for child in node.get("children") or []:
            walk(child)

    for node in model["nodes"]:
        walk(node)
    return str(max(ids) + 1)


def add_seat(text: str, parent: str, seat: tuple, scale: float) -> str:
    """The model text with a seat node added as the last child of parent."""
    model = json.loads(text)
    position = local_position(_chain(model, parent), seat_target(seat, scale))
    last = _children_of(text, parent)[-1]
    line_start = text.rfind("\n", 0, last[1]) + 1
    lead = text[line_start:last[1]]
    indent = lead if not lead.strip() else lead[: len(lead) - len(lead.lstrip())] + "  "
    newline = "\r\n" if "\r\n" in text else "\n"
    node = (newline + indent).join(_node_lines(_next_id(model), position))
    out = text[: last[2]] + "," + newline + indent + node + text[last[2]:]

    # The result must be the input plus this one node, and the client must put the rider on the seat.
    built = json.loads(out)
    siblings = _chain(built, parent)[-1]["children"]
    added = siblings.pop()
    if added.get("name") != NODE_NAME or built != model:
        raise ValueError("the copy differs from its source by more than the seat node")
    got = seat_of(json.loads(out), scale)
    if max(abs(got[i] - seat[i]) for i in range(3)) > 0.001:
        raise ValueError("seat lands at %s, wanted %s" % (got, seat))
    return out


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("--assets", required=True, help="path to the game's Assets.zip (Hytale 0.8)")
    parser.add_argument("--check", action="store_true", help="write nothing; fail when a copy is out of date")
    args = parser.parse_args()

    problems = 0
    written = 0
    with zipfile.ZipFile(args.assets) as assets:
        for folder, (seat, scale, parent) in sorted(SEATS.items()):
            path = model_path(folder)
            try:
                source = assets.read(path).decode("utf-8")
                if _chains(json.loads(source), NODE_NAME):
                    raise ValueError("vanilla has its own %s now: drop the entry and the copy" % NODE_NAME)
                built = add_seat(source, parent, seat, scale)
            except (KeyError, ValueError) as error:
                print("FAIL  %s: %s" % (folder, error))
                problems += 1
                continue
            target = ROOT / path
            current = target.read_bytes().decode("utf-8") if target.exists() else None
            if current is not None and current.replace("\r\n", "\n") == built.replace("\r\n", "\n"):
                print("ok    %s" % folder)
            elif args.check:
                print("STALE %s: %s" % (folder, "differs from what vanilla gives now" if current else "copy missing"))
                problems += 1
            else:
                target.parent.mkdir(parents=True, exist_ok=True)
                with open(target, "w", encoding="utf-8", newline="") as handle:
                    handle.write(built)
                print("wrote %s" % folder)
                written += 1

    print("%d seat models, %d written, %d problem(s)" % (len(SEATS), written, problems))
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
