import pandas as pd

data = {
    "review": [
        "Battery life is very bad",
        "Camera quality is amazing",
        "Screen is very bright and clear",
        "Battery drains quickly",
        "Performance is very fast",
        "Phone heats up sometimes",
        "Charging is slow",
        "Camera is good in daylight",
        "Build quality feels premium",
        "Battery backup is poor"
    ],
    "rating": [2, 5, 4, 2, 5, 3, 2, 4, 5, 2]
}

df = pd.DataFrame(data)

df.to_csv("data/reviews.csv", index=False)

print("reviews.csv created successfully!")
