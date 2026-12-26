import pandas as pd

# Create sample data
data = {
    "Name": ["Alice", "Bob", "Charlie"],
    "Age": [25, 30, 35],
    "City": ["Pune", "Mumbai", "Bengaluru"]
}

# Load into a DataFrame
df = pd.DataFrame(data)

# Print the result
print(df)
