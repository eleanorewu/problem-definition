"""Compare two opaque sRGB #RRGGBB colors for UI review."""
import re
import sys

def luminance(value: str) -> float:
    if not re.fullmatch(r"#[0-9A-Fa-f]{6}", value):
        raise ValueError("請提供不透明的 #RRGGBB 色碼")
    channels = [int(value[i:i+2], 16) / 255 for i in (1, 3, 5)]
    linear = [x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4 for x in channels]
    return sum(c * w for c, w in zip(linear, (0.2126, 0.7152, 0.0722)))

if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit("Usage: contrast.py '#RRGGBB' '#RRGGBB'")
    try:
        low, high = sorted(luminance(v) for v in sys.argv[1:])
    except ValueError as error:
        sys.exit(str(error))
    ratio = (high + 0.05) / (low + 0.05)
    print(f"{ratio:.4f}:1 | >=4.5 {ratio >= 4.5} | >=3 {ratio >= 3}")
