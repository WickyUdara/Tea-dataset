import pandas as pd
import numpy as np
from datetime import datetime

np.random.seed(42)

# Date range: 4 years
dates = pd.date_range(start="2021-01-01", end="2024-12-31", freq="W")  # Weekly auctions

grades = {
    "BOP": (1100, 1600),
    "FBOP": (1300, 1800),
    "OP": (900, 1300),
    "Pekoe": (1000, 1400),
    "Dust": (600, 1000)
}

vendors = [f"Vendor_{i}" for i in range(1, 21)]

data = []

for date in dates:
    for _ in range(15):  # 15 auction entries per week
        
        grade = np.random.choice(list(grades.keys()))
        base_price = np.random.uniform(*grades[grade])
        
        # Seasonal adjustment
        if date.month in [1, 2, 3, 12]:
            base_price *= 1.1
        elif date.month in [5, 6, 7, 8]:
            base_price *= 0.95
        
        quantity = np.random.uniform(200, 2000)
        vendor = np.random.choice(vendors)
        
        data.append([
            date,
            date.year,
            date.month,
            date.isocalendar()[1],
            vendor,
            grade,
            round(quantity, 2),
            round(base_price, 2)
        ])

columns = [
    "date",
    "year",
    "month",
    "week_of_year",
    "vendor_id",
    "tea_grade",
    "quantity_kg",
    "price_lkr"
]

df = pd.DataFrame(data, columns=columns)

df.to_csv("tea_auction_4years.csv", index=False)

print("Dataset generated successfully!")
print(df.head())
