import argparse
import json
from pathlib import Path
from .fusion import fuse, sample


def main():
    parser = argparse.ArgumentParser(description="Fuse PNG and sensor evidence")
    parser.add_argument("--image", type=Path)
    parser.add_argument("--temperature", type=float, default=81)
    parser.add_argument("--vibration", type=float, default=5.1)
    args = parser.parse_args()
    data = args.image.read_bytes() if args.image else sample()
    print(json.dumps(fuse(data, args.temperature, args.vibration), indent=2))


if __name__ == "__main__":
    main()
