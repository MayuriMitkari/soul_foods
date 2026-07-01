import pandas as pd

# Read the three CSV files
df1 =pd.read_csv(r"C:\Users\Mayuri\OneDrive\Desktop\task\daily_sales_data_0.csv")
df2 = pd.read_csv(r"C:\Users\Mayuri\OneDrive\Desktop\task\daily_sales_data_1.csv")
df3 = pd.read_csv(r"C:\Users\Mayuri\OneDrive\Desktop\task\daily_sales_data_2.csv")

# Merge all files
df = pd.concat([df1, df2, df3], ignore_index=True)

# Keep only Pink Morsels
df = df[df["product"] == "Pink Morsels"]

# Remove the '$' sign from price and convert to float
df["price"] = df["price"].replace("[$]", "", regex=True).astype(float)

# Create Sales column
df["Sales"] = df["quantity"] * df["price"]

# Keep required columns
output = df[["Sales", "date", "region"]]

# Rename columns
output.columns = ["Sales", "Date", "Region"]

# Save output
output.to_csv("formatted_output.csv", index=False)

print("Output file created successfully!")