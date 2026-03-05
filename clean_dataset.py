import pandas as pd

# load dataset
df = pd.read_csv("Quote_data.csv")

# keep useful columns
df = df[['Quote', 'revised_tags']]

categories = ["success", "inspirational", "love", "humor", "life"]

quotes = []

for index, row in df.iterrows():
    tags = str(row["revised_tags"]).lower()

    for tag in categories:

        # special handling for humor
        if tag == "humor":
            if any(k in tags for k in ["humor", "funny", "humorous", "joke"]):
                quotes.append({
                    "category": "humor",
                    "quote": row["Quote"]
                })

        else:
            if tag in tags:
                quotes.append({
                    "category": tag,
                    "quote": row["Quote"]
                })

clean_df = pd.DataFrame(quotes)

# remove duplicates
clean_df = clean_df.drop_duplicates()

# shuffle dataset
clean_df = clean_df.sample(frac=1).reset_index(drop=True)

# limit size
clean_df = clean_df.head(5000)

# save dataset
clean_df.to_csv("quotes_clean.csv", index=False)

print("Dataset cleaned successfully!")
print("Total quotes:", len(clean_df))