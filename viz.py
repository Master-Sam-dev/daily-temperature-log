# viz.py (unchanged)
from classes import Weather
from typing import List
import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd

def plot_temperature(records: List[Weather]) -> None:
    if not records:
        print("No data to plot.")
        return
    df = pd.DataFrame([{"date": r.date, "temp": r.temp} for r in records])
    plt.figure(figsize=(10, 5))
    plt.plot(df["date"], df["temp"], marker="o", linestyle="-", color="tab:blue")
    plt.title("Temperature Over Time", fontsize=14)
    plt.xlabel("Date")
    plt.ylabel("Temperature (°C)")
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.show()

def plot_condition_frequency(records: List[Weather]) -> None:
    if not records:
        print("No data to plot.")
        return
    df = pd.DataFrame([{"condition": r.condition} for r in records])
    plt.figure(figsize=(6, 4))
    sns.countplot(data=df, x="condition", palette="coolwarm")
    plt.title("Weather Condition Frequency")
    plt.xlabel("Condition")
    plt.ylabel("Count")
    plt.tight_layout()
    plt.show()