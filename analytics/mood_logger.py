import csv
from datetime import datetime

def log_mood(mood):
    with open("analytics/mood_data.csv", "a", newline="") as f:
        writer = csv.writer(f)
        writer.writerow([datetime.now(), mood])
