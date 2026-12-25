"""Generates the tranquilizer indicator that floats above wild beasts.

Writes four things that have to stay in step:
- the sprite sheet (one 64 px frame per picture)
- one particle system and spawner per picture
- the role component that picks the picture for the beast's current tranquilizer
- the icon pictures the wiki shows

A beast that needs N darts shows a pie with N slices. Lit slices are darts that still count, dark slices are darts
still needed. Once it has had enough, the pie is replaced by a heart (too healthy to fall asleep) or a check mark
(asleep, feed it).

Usage: python tools/generate_tranquilizer_pie.py   (from the repo root)
"""
import json
import math
from pathlib import Path

from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parent.parent
FOLDER = "AnimalHusbandry/Tranquilizer"
TEXTURE = f"Particles/Textures/{FOLDER}/AH_Tranquilizer_Pie.png"
MAX_DARTS = 6
SECONDS_PER_DART = 30       # Duration of Tamework's Tw_Status_Tranquilized, which each dart extends
REFRESH = 0.4               # seconds between re-spawns by the role
LIFE = 0.55                 # a little longer, so a late refresh leaves no gap
SLEEP_REFRESH = 1.5
SIZE = 0.6                  # blocks
FRAME, COLUMNS, ROWS, SS = 64, 8, 3, 8

LILAC, RED, AMBER, GREEN = "#d08cff", "#ff4a3d", "#ffb02e", "#7dff6a"
OUTLINE, EMPTY, LIT = 24, 84, 255

# One-dart beasts have no partial pie: their first dart is already enough.
PIES = [(darts, lit) for darts in range(2, MAX_DARTS + 1) for lit in range(darts)]
PICTURES = [f"AH_Tranquilizer_Pie{d}_{k}" for d, k in PIES] + ["AH_Tranquilizer_Weaken", "AH_Tranquilizer_Ready"]


def disc(draw, radius, tone):
    c = FRAME * SS / 2
    r = radius * SS
    draw.ellipse((c - r, c - r, c + r, c + r), fill=(tone, tone, tone, 255))


def pie(darts, lit):
    image = Image.new("RGBA", (FRAME * SS,) * 2)
    draw = ImageDraw.Draw(image)
    c, r = FRAME * SS / 2, 26 * SS
    disc(draw, 30, OUTLINE)
    for i in range(darts):
        tone = LIT if i < lit else EMPTY
        a = 360 / darts
        draw.pieslice((c - r, c - r, c + r, c + r), i * a - 90, (i + 1) * a - 90, fill=(tone, tone, tone, 255))
    for i in range(darts):
        a = math.radians(i * 360 / darts - 90)
        draw.line((c, c, c + math.cos(a) * r, c + math.sin(a) * r), fill=(OUTLINE,) * 3 + (255,), width=4 * SS)
    disc(draw, 2, OUTLINE)
    return image


def badge(symbol):
    image = Image.new("RGBA", (FRAME * SS,) * 2)
    draw = ImageDraw.Draw(image)
    disc(draw, 30, OUTLINE)
    disc(draw, 26, LIT)
    dark = (OUTLINE,) * 3 + (255,)
    if symbol == "heart":
        points = []
        for i in range(120):
            t = i / 120 * 2 * math.pi
            x = 16 * math.sin(t) ** 3
            y = 13 * math.cos(t) - 5 * math.cos(2 * t) - 2 * math.cos(3 * t) - math.cos(4 * t)
            points.append(((32 + x * .98) * SS, (31 - y * .98) * SS))
        draw.polygon(points, fill=dark)
    else:
        points = [(18, 33), (28, 43), (46, 22)]
        draw.line([(x * SS, y * SS) for x, y in points], fill=dark, width=8 * SS, joint="curve")
        for x, y in points:
            draw.ellipse(((x - 4) * SS, (y - 4) * SS, (x + 4) * SS, (y + 4) * SS), fill=dark)
    return image


def pixelate(image):
    small = image.resize((FRAME, FRAME), Image.BOX)
    alpha = small.getchannel("A").point(lambda a: 255 if a >= 128 else 0)
    # Straight colour under a hard edge: BOX already averages only colour that is there.
    out = Image.new("RGBA", small.size)
    out.paste(small, mask=alpha)
    out.putalpha(alpha)
    return out


def write_json(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8", newline="\n")


def same(value):
    return {"Min": value, "Max": value}


def write_sheet():
    sheet = Image.new("RGBA", (FRAME * COLUMNS, FRAME * ROWS))
    images = [pie(*p) for p in PIES] + [badge("heart"), badge("check")]
    for i, image in enumerate(images):
        sheet.paste(pixelate(image), (i % COLUMNS * FRAME, i // COLUMNS * FRAME))
    path = ROOT / "Common" / TEXTURE
    path.parent.mkdir(parents=True, exist_ok=True)
    sheet.save(path, optimize=True)


def write_wiki_icons():
    """Icons in their in-game colour: every state of a four-dart beast, and one example per slice count."""
    def icon(image, color):
        art = pixelate(image)
        tint = [int(color[i:i + 2], 16) / 255 for i in (1, 3, 5)]
        channels = [c.point(lambda v, t=t: round(v * t)) for c, t in zip(art.split(), tint)]
        return Image.merge("RGBA", (*channels, art.getchannel("A")))

    folder = ROOT / "docs/wiki-images/tranquilizer"
    folder.mkdir(parents=True, exist_ok=True)
    for lit in range(4):
        icon(pie(4, lit), LILAC).save(folder / f"icon-slices-{lit}-of-4.png", optimize=True)
    icon(badge("heart"), RED).save(folder / "icon-heart.png", optimize=True)
    icon(badge("check"), GREEN).save(folder / "icon-check.png", optimize=True)
    for darts in (2, 3, 5, 6):
        icon(pie(darts, darts - 1), LILAC).save(folder / f"icon-{darts}-darts.png", optimize=True)


def write_particles():
    scale = round(SIZE * 32 / FRAME, 4)     # at scale 1 a pixel is 1/32 block
    for frame, name in enumerate(PICTURES):
        color = {"AH_Tranquilizer_Weaken": RED, "AH_Tranquilizer_Ready": GREEN}.get(name, LILAC)
        animation = {"0": {"FrameIndex": same(frame), "Opacity": 1, "Color": color}}
        if name.endswith("Weaken"):
            # The cycle repeats after REFRESH seconds, so an old and a new particle match while they overlap.
            cycle = round(REFRESH / LIFE * 100)
            animation[str(cycle // 2)] = {"Color": AMBER}
            animation[str(cycle)] = {"Color": RED}
            animation["100"] = {"FrameIndex": same(frame), "Opacity": 1, "Color": AMBER}
        else:
            animation["100"] = {"FrameIndex": same(frame), "Opacity": 1, "Color": color}
        folder = ROOT / "Server/Particles" / FOLDER
        write_json(folder / "Spawners" / f"{name}.particlespawner", {
            "ParticleRotationInfluence": "Billboard",
            "RenderMode": "Erosion",
            "LightInfluence": 0,
            "LinearFiltering": False,
            "ParticleRotateWithSpawner": False,
            "TrailSpawnerPositionMultiplier": 0,     # moves with the beast instead of trailing behind it
            "MaxConcurrentParticles": 1,
            "TotalParticles": same(1),
            "SpawnRate": same(1),
            "SpawnBurst": True,
            "ParticleLifeSpan": same(LIFE),
            "Particle": {
                "Texture": TEXTURE,
                "FrameSize": {"Width": FRAME, "Height": FRAME},
                "ScaleRatioConstraint": "OneToOne",
                "SoftParticles": "Disable",
                "InitialAnimationFrame": {"Scale": {"X": same(scale), "Y": same(scale)}},
                "Animation": animation,
            },
        })
        write_json(folder / f"{name}.particlesystem", {
            "$Comment": "Held picture of the tranquilizer indicator. AH_Component_Tranquilizer_Indicator re-spawns it "
                        f"every {REFRESH} s, so it is gone within {LIFE} s of the last refresh.",
            "Spawners": [{"SpawnerId": name}],
            "CullDistance": 64,
            "IsImportant": True,
        })


def write_sleep():
    write_json(ROOT / "Server/Particles" / FOLDER / "AH_Tranquilizer_Sleep.particlesystem", {
        "$Comment": "Vanilla Zzz in short runs, so they stop soon after the beast is tamed or wakes. "
                    "AH_Component_Tranquilizer_Indicator repeats it.",
        "Spawners": [{"SpawnerId": "Zzzz", "PositionOffset": {"X": 0.1, "Y": 0.35, "Z": -0.1}}],
        "LifeSpan": SLEEP_REFRESH,
        "CullDistance": 40,
    })


def compute(expression):
    return {"Compute": expression}


def effect(minimum=None):
    sensor = {"Type": "TameworkEffectActive", "EffectId": "Tw_Status_Tranquilized"}
    if minimum:
        sensor["MinRemainingSeconds"] = compute(minimum)
    return sensor


def spawn(system):
    return {"Type": "SpawnParticles", "ParticleSystem": system, "Offset": compute("IndicatorOffset"),
            "Scale": compute("IndicatorScale")}


def restart(timer, seconds):
    return [{"Type": "TimerStart", "Name": timer, "StartValueRange": [seconds, seconds], "RestartValueRange": [seconds, seconds]},
            {"Type": "TimerRestart", "Name": timer}]


def write_component():
    threshold = "SleepThresholdSeconds"
    pies = []
    for darts in range(2, MAX_DARTS + 1):
        lower, upper = (darts - 1) * SECONDS_PER_DART, darts * SECONDS_PER_DART
        enabled = f"{threshold} > {lower}" + (f" && {threshold} <= {upper}" if darts < MAX_DARTS else "")
        steps = []
        for lit in range(darts - 1, -1, -1):
            step = {"Actions": [spawn(f"AH_Tranquilizer_Pie{darts}_{lit}")]}
            if lit:
                # Lit while the missing darts alone would still reach the threshold.
                step = {"Sensor": effect(f"{threshold} - {(darts - lit) * SECONDS_PER_DART}"), **step}
            steps.append(step)
        pies.append({"$Comment": f"Beasts that need {darts} darts.", "Enabled": compute(enabled), "Instructions": steps})
    timer, sleep_timer = "Tranquilizer_Indicator_Refresh", "Tranquilizer_Sleep_Refresh"
    write_json(ROOT / "Server/NPC/Roles/_Core/Components/AH_Component_Tranquilizer_Indicator.json", {
        "$Comment": "Generated by tools/generate_tranquilizer_pie.py. Shows above a tranquilized beast how many more "
                    "darts it needs, that it is still too healthy to fall asleep, or that it can be tamed.",
        "Type": "Component",
        "Class": "Instruction",
        "Parameters": {
            "SleepThresholdSeconds": {"Value": 50, "Description": "Remaining tranquilizer seconds that make the beast fall asleep."},
            "SleepHealthRange": {"Value": [0, 0.2], "Description": "Health ratio range in which the beast falls asleep and can be tamed."},
            "IndicatorOffset": {"Value": [0, 2, 0], "Description": "Offset of the indicator from the model's root bone, before model scale."},
            "IndicatorScale": {"Value": 1, "Description": "Size of the indicator, before model scale."},
        },
        "Content": {
            "Continue": True,
            "Sensor": {"Type": "And", "Sensors": [effect(), {"Type": "Timer", "Name": timer, "State": "Stopped"}]},
            "Instructions": [
                {
                    "Continue": True,
                    "Actions": restart(timer, REFRESH),
                },
                {
                    # A component cannot test the role's main states, but a beast that meets both of these is asleep.
                    "$Comment": "Enough darts, and weak enough to sleep: ready to tame.",
                    "Sensor": {"Type": "And", "Sensors": [
                        {"Type": "Flag", "Name": "TranquilizerSleepEligible"},
                        {"Type": "Self", "Filters": [{"Type": "Stat", "StatTarget": "Value", "RelativeTo": "Health", "Stat": "Health",
                                                      "RelativeToTarget": "Max", "ValueRange": compute("SleepHealthRange")}]},
                    ]},
                    "Instructions": [
                        {
                            "Continue": True,
                            "Sensor": {"Type": "Timer", "Name": sleep_timer, "State": "Stopped"},
                            "Actions": [{"Type": "SpawnParticles", "ParticleSystem": "AH_Tranquilizer_Sleep", "TargetNodeName": "Head"},
                                        *restart(sleep_timer, SLEEP_REFRESH)],
                        },
                        {"Actions": [spawn("AH_Tranquilizer_Ready")]},
                    ],
                },
                {
                    "$Comment": "Enough darts, but still too healthy to fall asleep.",
                    "Sensor": {"Type": "Flag", "Name": "TranquilizerSleepEligible"},
                    "Actions": [spawn("AH_Tranquilizer_Weaken")],
                },
                *pies,
            ],
        },
    })


if __name__ == "__main__":
    write_sheet()
    write_particles()
    write_sleep()
    write_component()
    write_wiki_icons()
