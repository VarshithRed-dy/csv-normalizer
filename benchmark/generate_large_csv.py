import pandas as pd
import numpy as np
import os

ROWS = 1_000_000

data = {
    "User Name": np.random.choice(["Alice", "Bob", "Charlie", "NA"], ROWS),
    "Age ": np.random.randint(18, 70, ROWS),
    "Country": np.random.choice(["India", "USA", "UK", ""], ROWS),
}

df = pd.DataFrame(data)

# Get the project root directory
project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FILE_PATH = os.path.join(project_root, "data", "raw", "large_dataset.csv")

df.to_csv(FILE_PATH, index=False)

print("Generated CSV with", ROWS, "rows")
