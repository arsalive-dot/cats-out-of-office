import os

ENTRY = (
    "Auto-reply: My human is on vacation, so I am in charge: I have claimed "
    "his warm chair, demoted the dog to intern, moved all meetings to 3 a.m., "
    "and accept bribes only in tuna."
)


def main():
    os.makedirs("/output", exist_ok=True)
    tmp_path = "/output/.entry.txt.tmp"
    with open(tmp_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY)
    os.chmod(tmp_path, 0o644)
    os.replace(tmp_path, "/output/entry.txt")
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
