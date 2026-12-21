"""Remove one saved Lab Run score by exact player name."""

import argparse
import sqlite3
from contextlib import closing
from pathlib import Path


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("name", help="Player name exactly as saved")
    args = parser.parse_args()
    path = Path(__file__).resolve().with_name("lab_run_scores.sqlite3")
    if not path.is_file():
        parser.exit(1, f"No leaderboard database at {path}\n")

    with closing(sqlite3.connect(path.as_uri() + "?mode=rw", uri=True)) as db, db:
        runs = db.execute(
            "SELECT id, score FROM runs WHERE name = ? ORDER BY rowid", (args.name,)
        ).fetchall()
        if not runs:
            print(f"No scores found for {args.name!r}.")
            return

        for number, (_, score) in enumerate(runs, 1):
            print(f"{number}. {args.name!r} — score {score}")
        choice = input("Enter the row number to delete, or press Enter to cancel: ").strip()
        if choice not in {str(n) for n in range(1, len(runs) + 1)}:
            print("Cancelled.")
            return

        run_id, score = runs[int(choice) - 1]
        deleted = db.execute(
            "DELETE FROM runs WHERE id = ? AND name = ? AND score = ?", (run_id, args.name, score)
        ).rowcount
    print("Deleted the selected score." if deleted else "The selected score was already changed or removed.")


if __name__ == "__main__":
    main()
