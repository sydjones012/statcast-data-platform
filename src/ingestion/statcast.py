from pybaseball import statcast

from pathlib import Path

start_date = "2025-04-01"
end_date = "2025-04-01"

data = statcast(start_date, end_date)

output_dir = Path("data/raw/statcast")
output_dir .mkdir(parents=True, exist_ok=True)

output_file = output_dir / f"statcast_{start_date}.parquet"

data.to_parquet(output_file, index=False)

print(data.head())
print()
print(f"Rows: {len(data)}")
print(f"Columns: {len(data.columns)}")
print(f"Saved to: {output_file}")