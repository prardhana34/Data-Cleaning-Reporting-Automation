import pandas as pd
import numpy as np
from datetime import datetime, timedelta

# Set random seed for reproducibility
np.random.seed(42)

n_rows = 1200

# Various data quality issues
regions = ['North', 'South', 'East', 'West', 'Central', 'northeast', 'SOUTH', '  North  ', 
           'south', 'EAST', 'west ', '  Central', 'North', 'North', 'North']
categories = ['Electronics', 'Furniture', 'Clothing', 'Food', 'Beauty', 'electronics ', 
              '  FURNITURE', 'CLOTHING', 'food', 'Beauty Products', 'Furniture']
first_names = ['John', 'Jane', 'Mike', 'Sarah', 'Tom', 'Emma', 'David', 'Lisa', 'john', 
               'JANE', 'Michael', 'Jennifer', 'Robert', 'Mary', 'William']
last_names = ['Smith', 'Johnson', 'Williams', 'Brown', 'Jones', 'Garcia', 'smith ', 
              '  JOHNSON', 'Lee', 'Davis', 'Wilson', 'Martinez', 'Taylor', 'Anderson']

# Generate base data
names = [f"{np.random.choice(first_names)}  {np.random.choice(last_names)}" for _ in range(n_rows)]

# Generate emails with various issues
emails = []
for i in range(n_rows):
    choice = np.random.randint(0, 100)
    if choice < 5:  # Invalid email
        emails.append(np.random.choice(['invalid_email', 'test@', '@gmail.com', 'user@', 'email']))
    elif choice < 10:  # Missing domain
        emails.append(f"user{i}@")
    elif choice < 15:  # Extra spaces
        emails.append(f"  user{i}@gmail.com  ")
    else:
        emails.append(f"user{i}@{np.random.choice(['gmail.com', 'yahoo.com', 'outlook.com', 'company.com', 'mail.com'])}")

# Generate regions with inconsistent formatting
regions_data = [np.random.choice(regions) for _ in range(n_rows)]

# Generate sales with missing values and negative values
sales = []
for _ in range(n_rows):
    choice = np.random.randint(0, 100)
    if choice < 8:  # Missing value
        sales.append(np.nan)
    elif choice < 10:  # Negative value
        sales.append(np.random.uniform(-500, -10))
    elif choice < 12:  # Zero value
        sales.append(0)
    else:
        sales.append(np.random.uniform(50, 5000))

# Generate revenue with missing and invalid values
revenue = []
for _ in range(n_rows):
    choice = np.random.randint(0, 100)
    if choice < 10:  # Missing value
        revenue.append(np.nan)
    elif choice < 12:  # Very large outlier
        revenue.append(np.random.uniform(50000, 100000))
    elif choice < 14:  # Negative value
        revenue.append(np.random.uniform(-1000, -100))
    else:
        revenue.append(np.random.uniform(100, 15000))

# Generate dates with various formats and inconsistencies
dates = []
start_date = datetime(2023, 1, 1)
for i in range(n_rows):
    date = start_date + timedelta(days=i % 365, hours=np.random.randint(0, 24))
    choice = np.random.randint(0, 100)
    if choice < 5:  # Missing date
        dates.append('')
    elif choice < 15:  # Different date formats
        if choice < 7:
            dates.append(date.strftime('%m/%d/%Y'))
        elif choice < 10:
            dates.append(date.strftime('%d-%m-%Y'))
        else:
            dates.append(date.strftime('%m-%d-%Y'))
    else:
        dates.append(date.strftime('%Y-%m-%d'))

# Generate product categories
categories_data = [np.random.choice(categories) for _ in range(n_rows)]

# Create DataFrame
df = pd.DataFrame({
    'Customer Name': names,
    'Email': emails,
    'Region': regions_data,
    'Sales': sales,
    'Revenue': revenue,
    'Date': dates,
    'Product Category': categories_data
})

# Add duplicate rows (simulate duplicates at different positions)
duplicate_indices = np.random.choice(len(df), size=80, replace=False)
duplicates = df.iloc[duplicate_indices].copy()
df = pd.concat([df, duplicates], ignore_index=True)

# Shuffle the dataset
df = df.sample(frac=1, random_state=42).reset_index(drop=True)

# Save to CSV
df.to_csv('sample_dirty_data.csv', index=False)

print(f"✅ Generated sample_dirty_data.csv with {len(df):,} rows")
print(f"\nData Quality Issues:")
print(f"- Total rows: {len(df):,}")
print(f"- Missing values: {df.isnull().sum().sum()}")
print(f"- Duplicate rows: {len(df) - len(df.drop_duplicates())}")
print(f"- Columns: {', '.join(df.columns.tolist())}")
