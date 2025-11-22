import pandas as pd
import numpy as np
import os

FILE_PATH = "data.csv"

def generate_sample_csv(path):
    df = pd.DataFrame({
        "Name": ["Ayesha", "Rahim", "Tania", None, "Karim"],
        "Age": [22, 25, None, 28, 30],
        "Score": [88, None, 92, 85, 79],
        "City": ["Dhaka", "Chittagong", "Sylhet", "Dhaka", None]
    })
    df.to_csv(path, index=False)
    print(f"[INFO] Sample CSV auto-generated at: {path}")

def load_data(path):
    if not os.path.exists(path):
        print("[WARNING] CSV not found! Generating sample CSV...")
        generate_sample_csv(path)
    return pd.read_csv(path)

def clean_data(df):
    df["Age"] = df["Age"].fillna(df["Age"].mean())
    df["Score"] = df["Score"].fillna(df["Score"].median())
    df["City"] = df["City"].fillna("Unknown")
    df["Name"] = df["Name"].fillna("Unknown")
    return df

def main():
    df = load_data(FILE_PATH)
    df = clean_data(df)
    df.to_csv("cleaned_data.csv", index=False)
    print("[INFO] Cleaned data saved as cleaned_data.csv")

if __name__ == "__main__":
    main()
