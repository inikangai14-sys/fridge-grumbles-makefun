import os

LINE = "2:08 AM: I chilled the ring box 3 weeks while you rehearsed kneeling to my crisper. She said yes to you; I handled the cold open."


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
