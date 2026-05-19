# classes.py (unchanged – date is internal)
from __future__ import annotations
from datetime import date
from typing import List

class Weather:
    VALID_CONDITIONS = {"Sunny", "Rainy", "Cloudy"}

    def __init__(self, date_obj: date, temp: float, condition: str):
        if not isinstance(date_obj, date):
            raise TypeError("date must be datetime.date")
        if not (-50 <= temp <= 60):
            raise ValueError("Temperature must be between -50 and 60°C")
        if condition not in self.VALID_CONDITIONS:
            raise ValueError(f"Condition must be one of {self.VALID_CONDITIONS}")

        self.date = date_obj
        self.temp = float(temp)
        self.condition = condition.title()

    def __repr__(self) -> str:
        return f"Weather({self.date}, {self.temp}°C, {self.condition})"

class Logger:
    def __init__(self):
        self.records: List[Weather] = []

    def add_record(self, record: Weather) -> None:
        if any(r.date == record.date for r in self.records):
            print(f"Warning: Record for {record.date.strftime('%d-%m-%Y')} already exists!")
            return
        self.records.append(record)
        print(f"Success: Record added for {record.date.strftime('%d-%m-%Y')}")

    def get_all(self) -> List[Weather]:
        return sorted(self.records, key=lambda x: x.date)

    def get_weekly_avg(self) -> None:
        import pandas as pd
        if not self.records:
            print("No data for weekly average.")
            return
        df = pd.DataFrame([{"date": r.date, "temp": r.temp} for r in self.records])
        df["date"] = pd.to_datetime(df["date"])
        df.set_index("date", inplace=True)
        weekly = df["temp"].resample("W-MON").mean()
        print("\nWeekly Average Temperature:")
        for wk, avg in weekly.items():
            print(f"  Week of {wk.strftime('%d-%m-%Y')}: {avg:.2f}°C")

    def count_rainy_days_in_month(self, year: int, month: int) -> None:
        import pandas as pd
        month_records = [r for r in self.records if r.date.year == year and r.date.month == month]
        if not month_records:
            print(f"No data for {year}-{month:02d}")
            return
        df = pd.DataFrame([{"condition": r.condition} for r in month_records])
        counts = df["condition"].value_counts()
        rainy = counts.get("Rainy", 0)
        print(f"\nRainy days in {year}-{month:02d}: {rainy}")

    def find_hottest_coldest(self) -> None:
        import numpy as np
        if not self.records:
            print("No data available.")
            return
        temps = np.array([r.temp for r in self.records])
        dates = [r.date for r in self.records]
        hottest_idx = np.argmax(temps)
        coldest_idx = np.argmin(temps)
        print(f"Hottest: {dates[hottest_idx].strftime('%d-%m-%Y')} → {temps[hottest_idx]:.1f}°C")
        print(f"Coldest: {dates[coldest_idx].strftime('%d-%m-%Y')} → {temps[coldest_idx]:.1f}°C")