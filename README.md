# Quote Recommendation Chatbot 🤖

An **NLP-based Quote Recommendation Chatbot** built using **Rasa** that suggests relevant quotes based on user input such as motivation, success, love, humor, or life.
The chatbot understands user intent using **Natural Language Processing (NLU)** and returns meaningful quotes from a dataset to inspire or engage users.

---

# Project Overview

In today’s fast-paced digital world, people often look for quick motivation, inspiration, humor, or emotional reassurance. Searching manually for relevant quotes can be time-consuming.

This chatbot solves that problem by providing **instant quote recommendations based on user intent**. It analyzes the user’s message using **Rasa NLU**, identifies the intent, and returns a relevant quote from the dataset.

The chatbot supports multiple categories such as:

* Motivation
* Success
* Love
* Humor
* Life

The system also uses **custom actions and a quotes dataset** to generate responses dynamically.

---

# Features

* NLP-based chatbot using **Rasa**
* Detects user intent from natural language input
* Quote recommendation from dataset
* Multiple quote categories
* Custom actions using **Rasa SDK**
* Dataset preprocessing using **Pandas**
* REST API support for web integration
* Easy to extend with new quote categories

---

# Technologies Used

* Python
* Rasa Open Source
* Rasa SDK
* Pandas
* YAML
* HTML, CSS, JavaScript (Frontend)
* NLP (Natural Language Processing)

---

# Dataset

The chatbot uses a **Quotes dataset collected from Kaggle**.

Dataset fields include:

* Quote
* Author
* Tags
* Revised Tags

The dataset is cleaned and filtered to extract quotes belonging to specific categories such as **motivation, success, love, humor, and life**.

---

# Project Structure

```
quote-recommendation-chatbot
│
├── actions
│   ├── actions.py
│   └── __init__.py
│
├── data
│   ├── nlu.yml
│   ├── rules.yml
│   └── stories.yml
│
├── frontend
│   ├── index.html
│   ├── style.css
│   └── script.js
│
├── clean_dataset.py
├── quotes_clean.csv
├── domain.yml
├── config.yml
├── credentials.yml
├── endpoints.yml
├── requirements.txt
├── README.md
└── LICENSE
```

---

# How to Run the Project

## 1. Install Dependencies

```
pip install rasa pandas
```

## 2. Train the Rasa Model

```
rasa train
```

## 3. Run the Action Server

```
rasa run actions
```

## 4. Run the Chatbot

```
rasa shell
```

Now you can interact with the chatbot through the terminal.

---

# Example User Queries

* motivate me
* give me a success quote
* tell me something funny
* love quote
* life advice

The chatbot will return a relevant quote based on the detected intent.

---

# Deployment

## Frontend Deployment

The chatbot interface is deployed using **Netlify**.

Live Demo:
https://storied-salmiakki-7fb2f2.netlify.app

## Backend Deployment

The chatbot backend is deployed using **Render**, where the Rasa server and action server are hosted.

This allows the frontend chatbot interface to communicate with the backend through API requests.

---

# Future Enhancements

* Web interface improvements
* Integration with messaging platforms
* Sentiment analysis for better recommendations
* Larger quote dataset
* Personalized quote recommendations

---

# Team

**Team Lead:** Shikha Baghel
**Team Member:** Devraj Singh Gurjar, Dhruv Mishra

---

# License

This project is licensed under the **MIT License**.
