"""Write the one-line excuse entry to /output/entry.txt."""

import os

LINE = "I set the cache TTL to 'forever' so it would feel secure, and now every user is logged in as Dave from 2023."


def main() -> None:
    assert 1 <= len(LINE) <= 180
    assert "\n" not in LINE and "\r" not in LINE
    assert LINE == LINE.strip()
    assert 1 <= len(LINE.encode("utf-8")) <= 180
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
