import random
import csv

with open("data.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["Age", "Score"])

    for i in range(100):
        writer.writerow([
            random.randint(18, 50),
            random.randint(0, 100)
        ])

print("Dataset created")