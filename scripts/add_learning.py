import os
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

def main():
    learning = os.environ.get("JOURNAL_LEARNING", "").strip()

    if not learning:
        raise ValueError("Learning cannot be empty.")

    today = datetime.now(ZoneInfo("Asia/Kolkata"))

    year = today.strftime("%Y")
    month = today.strftime("%B")
    date_heading = today.strftime("%d %B %Y")

    journal_dir = Path(year)
    journal_dir.mkdir(exist_ok=True)

    journal_file = journal_dir / f"{month}.md"

    if not journal_file.exists():
        journal_file.write_text(
            f"# {month} {year}\n\n",
            encoding="utf-8"
        )

    content = journal_file.read_text(encoding="utf-8")

    if f"## {date_heading}" not in content:
        with journal_file.open("a", encoding="utf-8") as file:
            file.write(f"\n## {date_heading}\n\n")

    with journal_file.open("a", encoding="utf-8") as file:
        file.write(f"- {learning}\n")

    print(f"Learning added to {journal_file}")


if __name__ == "__main__":
    main()
