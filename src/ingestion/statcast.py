from pybaseball import statcast

start_date = "2025-04-01"
end_date = "2025-04-01"

data = statcast(start_date, end_date)

print(data.head())
print()
print(f"Rows: {len(data)}")
print(f"Columns: {len(data.columns)}")