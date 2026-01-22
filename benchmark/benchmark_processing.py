import time
import os
from app.processor import process_csv

# Get the project root directory
project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FILE_PATH = os.path.join(project_root, "data", "raw", "creditcard.csv")

start_time = time.time()

df = process_csv(FILE_PATH)

end_time = time.time()

print("Rows processed:", df.shape[0])
print("Columns:", df.shape[1])
print("Processing time (seconds):", round(end_time - start_time, 2))
