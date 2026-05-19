# data.py
import csv
from datetime import date, timedelta, datetime  # ← datetime added
from pathlib import Path
from classes import Weather, Logger

FILENAME = "weather.csv"
HEADER = ["date", "temp", "condition"]
DATE_FORMAT = "%d-%m-%Y"  # DD-MM-YYYY


def _create_sample_data() -> None:
    """Generate 18 sample entries if CSV is missing or corrupted."""
    start = date(2025, 10, 1)
    conditions = ["Sunny", "Cloudy", "Rainy"]
    records = []
    for i in range(18):
        d = start + timedelta(days=i)
        temp = 15 + 10 * (i % 7 < 3) + (-5 if conditions[i % 3] == "Rainy" else 0)
        cond = conditions[i % 3]
        records.append(Weather(d, temp, cond))
    _save_to_csv(records)
    print("Sample data created (18 entries).")


def load_data() -> Logger:
    """Load CSV safely. Regenerate if invalid."""
    path = Path(FILENAME)
    logger = Logger()

    if not path.exists():
        print("No data file found. Creating sample data...")
        _create_sample_data()
        return load_data()

    with path.open("r", newline="", encoding="utf-8") as f:
        try:
            reader = csv.reader(f)
            first_row = next(reader, None)
            if first_row != HEADER:
                print("Invalid header. Regenerating...")
                _create_sample_data()
                return load_data()

            for row in reader:
                if len(row) < 3:
                    continue
                d_str, t_str, c = row[0].strip(), row[1].strip(), row[2].strip()
                try:
                    d = datetime.strptime(d_str, DATE_FORMAT).date()  # ← Correct
                    record = Weather(d, float(t_str), c)
                    logger.records.append(record)
                except Exception:
                    continue  # Skip bad rows
        except Exception as e:
            print(f"Corrupted CSV ({e}). Regenerating sample...")
            _create_sample_data()
            return load_data()

    logger.records.sort(key=lambda x: x.date)
    print(f"Loaded {len(logger.records)} records.")
    return logger


def save_data(logger: Logger) -> None:
    """Save all records to CSV."""
    _save_to_csv(logger.get_all())
    print("Data saved to weather.csv")


def _save_to_csv(records: list) -> None:
    """Write records to CSV in DD-MM-YYYY format."""
    with Path(FILENAME).open("w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(HEADER)
        for r in records:
            writer.writerow([r.date.strftime(DATE_FORMAT), r.temp, r.condition])