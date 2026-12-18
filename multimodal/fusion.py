"""Combine image candidates with independent sensor observations."""
from .images import decode_png, encode_gray, fixture


def image_evidence(rows, threshold=35):
    flat = sorted(v for row in rows for v in row)
    median = flat[len(flat) // 2]
    dark = [(x, y) for y, row in enumerate(rows) for x, v in enumerate(row)
            if v < median - threshold]
    fraction = len(dark) / len(flat)
    box = None
    if dark:
        xs, ys = zip(*dark)
        box = [min(xs), min(ys), max(xs) - min(xs) + 1, max(ys) - min(ys) + 1]
    return {"dark_fraction": round(fraction, 5), "box": box,
            "flag": len(dark) >= 8}


def fuse(png, temperature, vibration):
    if not all(isinstance(v, (int, float)) and not isinstance(v, bool)
               and -1000 < v < 1000 for v in (temperature, vibration)):
        raise ValueError("Sensor values must be finite numbers in the demo range")
    if vibration < 0:
        raise ValueError("Vibration must be nonnegative")
    visual = image_evidence(decode_png(png))
    sensors = {"temperature_c": temperature, "vibration_mm_s": vibration,
               "flag": temperature >= 75 or vibration >= 4.5}
    flags = int(visual["flag"]) + int(sensors["flag"])
    priority = ["routine", "review", "priority review"][flags]
    return {"image": visual, "sensors": sensors, "priority": priority,
            "review_required": True,
            "explanation": f"{flags} of 2 evidence sources crossed demo thresholds."}


def sample():
    return encode_gray(fixture())
