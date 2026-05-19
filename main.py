# main.py
from datetime import date, datetime  # ← datetime added
from classes import Weather, Logger
import data
import viz

DATE_FORMAT = "%d-%m-%Y"  # DD-MM-YYYY


def get_valid_date() -> date:
    while True:
        try:
            s = input("Enter date (DD-MM-YYYY): ").strip()
            dt = datetime.strptime(s, DATE_FORMAT)
            return dt.date()
        except ValueError:
            print("Invalid date. Use DD-MM-YYYY format.")


def get_valid_temp() -> float:
    while True:
        try:
            t = float(input("Enter temperature (°C): "))
            if -50 <= t <= 60:
                return t
            print("Temperature must be -50 to 60.")
        except ValueError:
            print("Enter a number.")


def get_valid_condition() -> str:
    while True:
        c = input("Condition (Sunny/Rainy/Cloudy): ").strip().title()
        if c in {"Sunny", "Rainy", "Cloudy"}:
            return c
        print("Choose Sunny, Rainy, or Cloudy.")


def main():
    logger: Logger = data.load_data()

    while True:
        print("\n" + "="*40)
        print("     DAILY WEATHER LOGGER")
        print("="*40)
        print("1. Add Weather Record")
        print("2. View All Records")
        print("3. Weekly Average Temperature")
        print("4. Count Rainy Days in Month")
        print("5. Hottest & Coldest Day")
        print("6. Plot Temperature Trend")
        print("7. Plot Condition Frequency")
        print("8. Exit")
        choice = input("\nChoose (1-8): ").strip()

        if choice == "1":
            d = get_valid_date()
            t = get_valid_temp()
            c = get_valid_condition()
            record = Weather(d, t, c)
            logger.add_record(record)

        elif choice == "2":
            records = logger.get_all()
            if not records:
                print("No records.")
                continue
            print("\nDate       | Temp | Condition")
            print("-" * 32)
            for r in records:
                print(f"{r.date.strftime(DATE_FORMAT)} | {r.temp:4.1f} | {r.condition}")

        elif choice == "3":
            logger.get_weekly_avg()

        elif choice == "4":
            try:
                y = int(input("Year: "))
                m = int(input("Month (1-12): "))
                if not (1 <= m <= 12):
                    raise ValueError
            except ValueError:
                print("Invalid input.")
                continue
            logger.count_rainy_days_in_month(y, m)

        elif choice == "5":
            logger.find_hottest_coldest()

        elif choice == "6":
            viz.plot_temperature(logger.get_all())

        elif choice == "7":
            viz.plot_condition_frequency(logger.get_all())

        elif choice == "8":
            data.save_data(logger)
            print("Goodbye!")
            break

        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()