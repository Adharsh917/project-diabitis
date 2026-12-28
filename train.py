
import pandas as pd

# Read diabetes dataset
data = pd.read_csv("C:\\Users\\yaram\\Downloads\\diabetes.csv.csv")

# Display first 5 rows
print("FIRST 5 ROWS:")
print(data.head())

# Display number of rows and columns
print("\nDATASET SHAPE:")
print(data.shape)

# Display column names
print("\nCOLUMN NAMES:")
print(data.columns)

