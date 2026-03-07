<<<<<<< HEAD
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

clean_df = clean_df.drop_duplicates()

clean_df = clean_df.sample(frac=1).reset_index(drop=True)

clean_df = clean_df.head(5000)

clean_df.to_csv("quotes_clean.csv", index=False)

print("Dataset cleaned successfully!")
print("Total quotes:", len(clean_df))
=======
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

clean_df = clean_df.drop_duplicates()

clean_df = clean_df.sample(frac=1).reset_index(drop=True)

clean_df = clean_df.head(5000)

clean_df.to_csv("quotes_clean.csv", index=False)

print("Dataset cleaned successfully!")

print("Total quotes:", len(clean_df))
>>>>>>> e3ee5323859b615da2fafa93306adb2b8c1c641c
