import os
import sys
PROJECT_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)

from app.data_loader import load_csv, normalize_column
import csv

# Create a temp CSV (no external files needed)
rows = [{"value": i} for i in [1,2,3,4,5]]
with open('tmp.csv', 'w', newline='', encoding='utf-8') as fh:
    writer = csv.DictWriter(fh, fieldnames=['value'])
    writer.writeheader()
    writer.writerows(rows)

data = load_csv("tmp.csv")
norm = normalize_column(data, "value")

print("Normalization OK:", norm[:3])
