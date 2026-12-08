import os

ENTRY = (
    "My manager booked a five-minute quick call at 4:55. "
    "Forty minutes later he said, "
    "'One last thing,' and his last thing "
    "had three parts."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
