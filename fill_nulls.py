import pandas as pd
df = pd.read_csv("cleaned_NYC_311.csv")
for col in df.columns:
    if col == "closed_date":
        df[col] = df[col].fillna("Not closed")
    elif df[col].dtype == "object":
        df[col] = df[col].fillna("Unknown")
    else:
        df[col] = df[col].fillna(0)
    print("\nNull values after filling:\n", df.isnull().sum())
    df.to_csv("cleaned_NYC_311.csv", index=False)
    print("\nSuccessfully filled all null values and saved!")
        
    