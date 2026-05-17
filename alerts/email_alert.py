import pandas as pd
import os

# ==============================
# NEW INTERNSHIP DETECTION
# ==============================
def get_new_internships(df):
    sent_file = "data/sent_internships.csv"

    # Safety check
    if "link" not in df.columns:
        raise ValueError("'link' column missing in internships.csv")

    # Create sent file if missing or empty
    if not os.path.exists(sent_file) or os.path.getsize(sent_file) == 0:
        sent_df = pd.DataFrame(columns=df.columns)
        sent_df.to_csv(sent_file, index=False)
    else:
        sent_df = pd.read_csv(sent_file)

        # Fix corrupted sent file
        if "link" not in sent_df.columns:
            sent_df = pd.DataFrame(columns=df.columns)
            sent_df.to_csv(sent_file, index=False)

    # Find new internships
    new_df = df[~df["link"].isin(sent_df["link"])]

    # Update sent file
    if not new_df.empty:
        updated = pd.concat([sent_df, new_df], ignore_index=True)
        updated.drop_duplicates(subset=["link"], inplace=True)
        updated.to_csv(sent_file, index=False)

    return new_df


# ==============================
# NOTIFICATION (DEMO MODE)
# ==============================
def send_email(df):
    if df.empty:
        print("ℹ No new internships found")
        return

    print("\n NOTIFICATION SENT (DEMO MODE)\n")
    for _, row in df.iterrows():
        print(
            f"{row.get('title','')} | "
            f"{row.get('company','')} | "
            f"{row.get('source','')} | "
            f"{row.get('link','')}"
        )
