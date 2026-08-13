import argparse
from datetime import datetime
from pathlib import Path

from pybaseball import statcast

def validate_date(date_string):
    try:
        datetime.strptime(date_string, "%Y-%m-%d")
        return date_string
    except ValueError:
        raise argparse.ArgumentTypeError(
            f"Invalid date: {date_string}. Use YYYY-MM-DD format."
        )

def extract_statcast(start_date, end_date):
    data = statcast(start_date, end_date)
    return data

def save_statcast(data, start_date, end_date):
    output_dir = Path("data/raw/statcast")
    output_dir.mkdir(parents=True, exist_ok=True
    )

    output_file = output_dir / f"statcast_{start_date}_{end_date}.parquet"
    data.to_parquet(output_file, index=False)

    return output_file

def main():
    parser = argparse.ArgumentParser()

    parser.add_argument("--start-date", required=True, type=validate_date)
    parser.add_argument("--end-date", required=True, type=validate_date)

    args = parser.parse_args()

    if args.end_date < args.start_date:
        parser.error("--end-date cannot be earlier than --start date.")

    data = extract_statcast(args.start_date, args.end_date)
    output_file = save_statcast(data, args.start_date, args.end_date)

    print(
        data.head()[
            ["game_date", "player_name", "pitch_type", "release_speed"]
        ]
    )
    print()
    print(f"Rows: {len(data)}")
    print(f"Columns: {len(data.columns)}")
    print(f"Saved to: {output_file}")

if __name__ == "__main__":
    main()