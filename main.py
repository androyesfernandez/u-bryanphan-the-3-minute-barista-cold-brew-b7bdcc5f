"""Cold brew, kept simple and repeatable.

A strong concentrate is steeped overnight at a 1:6 ratio, then
paper-filtered gently and diluted over ice water for serving.
A pinch of salt rounds off the bitter edge without sweetening,
so the finished glass tastes smooth, chocolatey, and clean.
"""

import os

LINE = (
    "100g coarse coffee (sea salt)+600g 20°C water (1:6) in jar; "
    "stir 30s, cover, steep 14h. Paper-filter, never squeeze. "
    "Serve 100g+150g ice water (1:1.5); 0.3g salt kills bitterness."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
