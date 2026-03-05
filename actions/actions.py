import random
import pandas as pd
from rasa_sdk import Action, Tracker
from rasa_sdk.executor import CollectingDispatcher


class ActionGetQuote(Action):

    def name(self):
        return "action_get_quote"

    def run(self, dispatcher: CollectingDispatcher,
            tracker: Tracker,
            domain: dict):

        # get latest intent
        intent = tracker.latest_message.get("intent").get("name")

        # map intents to categories
        intent_map = {
            "ask_motivation": "inspirational",
            "ask_success": "success",
            "ask_love": "love",
            "ask_humor": "humor",
            "ask_life": "inspirational"
        }

        category = intent_map.get(intent, "inspirational")

        # load dataset
        df = pd.read_csv("quotes_clean.csv")

        # filter quotes by category
        quotes = df[df["category"] == category]["quote"].tolist()

        # limit dataset for faster selection
        quotes = quotes[:300]

        # keywords to improve accuracy
        keywords_map = {
            "inspirational": ["believe", "dream", "hope", "strength", "achieve", "goal"],
            "success": ["success", "hard work", "achieve", "goal", "win"],
            "love": ["love", "heart", "romance", "forever", "kiss"],
            "humor": ["funny", "laugh", "joke", "humor"],
            "life": ["life", "living", "experience", "journey"]
        }

        # apply keyword filtering
        if category in keywords_map:
            keywords = keywords_map[category]
            filtered_quotes = [q for q in quotes if any(k in q.lower() for k in keywords)]

            if filtered_quotes:
                quotes = filtered_quotes

        # safety check
        if not quotes:
            dispatcher.utter_message(text="Sorry, I couldn't find a quote right now.")
            return []

        # pick random quote
        quote = random.choice(quotes)

        dispatcher.utter_message(text=quote)

        return []