import os

ENTRY = (
    "Sunpatch Day: find the warm square of light on your floor, "
    "stand in it barefoot with your tea, and stay put, cat-style, until it moves on."
)

def main():
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")
    os.chmod(path, 0o644)

if __name__ == "__main__":
    main()
