import os

LINE = "u up? fourth visit tonight and you still just stare — commit to the rice or stop ghosting us."


def main():
    text = " ".join(LINE.split())
    n = len(text)
    assert 1 <= n <= 160, n
    os.makedirs("/output", exist_ok=True)
    fd = os.open("/output/entry.txt", os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)
    with os.fdopen(fd, "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
