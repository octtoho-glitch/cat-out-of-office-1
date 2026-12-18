import os

# Auto-reply set by the cat: chair, inbox, and router spot now belong to it.
TEXT = (
    "My human is on vacation until Monday. I have taken his chair, his inbox, "
    "and the warm spot on the router; urgent matters may be left under the door with tuna."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
