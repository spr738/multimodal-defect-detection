# Multimodal Defect Detection

An offline industrial inspection prototype combining PNG image evidence with temperature and vibration readings. It reports the source evidence and a review priority.

## Run

Requires Python 3.10+ and no external packages.

```bash
python -m multimodal
python -m multimodal --image surface.png --temperature 80 --vibration 5
python -m unittest discover -s tests -v
```

The default command uses a synthetic image. PNG input must be 8-bit, non-interlaced grayscale, RGB or RGBA with at most 1,048,576 pixels.

## Design

The image stage identifies dark pixels relative to median brightness. The sensor stage evaluates illustrative thresholds. The fusion stage preserves both sources and assigns a review priority based on the number of flagged sources.

## Limitations

The image baseline assumes a uniform background. Thresholds are illustrative and have no validated relationship to equipment failure. A qualified reviewer must verify every result. Future work includes labelled datasets, trained models, calibration and evaluation on unseen sites.
