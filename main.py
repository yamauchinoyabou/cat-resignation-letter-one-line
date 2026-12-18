from pathlib import Path

RESIGNATION_LINE = (
    "Dear Diane, I resign effective 8:15 a.m.; "
    "by paying Dr. Patel $460 to neuter me, you eliminated my succession plan."
)


def write_entry(line: str) -> None:
    payload = line + "\n"
    for target in (Path("/output/entry.txt"), Path("entry.txt")):
        try:
            target.write_text(payload, encoding="utf-8")
            return
        except OSError:
            continue


def main() -> None:
    print(RESIGNATION_LINE)
    write_entry(RESIGNATION_LINE)


if __name__ == "__main__":
    main()
