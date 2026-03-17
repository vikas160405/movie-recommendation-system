# AI Movie Recommendation System

## Project Overview

This project is a simple **AI-based Movie Recommendation System** developed using **Python, Flask, and Machine Learning techniques**.
The system recommends movies based on similarity between genres using a **Content-Based Filtering approach**.

Users can select a movie from the dropdown menu and the system will suggest similar movies.

---

## Technologies Used

* Python
* Flask
* Pandas
* Scikit-learn
* CountVectorizer
* Cosine Similarity
* HTML
* CSS

---

## Machine Learning Concept Used

The recommendation system uses **Content-Based Filtering**.

Steps involved:

1. Movie genres are converted into numerical vectors using **CountVectorizer**.
2. **Cosine Similarity** is used to measure similarity between movies.
3. Based on similarity scores, the system recommends the top similar movies.

---

## Features

* Simple and user-friendly interface
* Movie selection dropdown
* AI-based recommendation system
* Real-time movie suggestions
* Flask web application

---

## How It Works

1. User selects a movie from the dropdown.
2. The system checks similarity with other movies in the dataset.
3. Top 5 similar movies are recommended.

---

## Project Structure

app.py
index.html

---

## Installation

Clone the repository:

git clone https://github.com/your-username/movie-recommendation-system

Install dependencies:

pip install flask pandas scikit-learn

Run the application:

python app.py

Open browser and visit:

http://127.0.0.1:5000/

---

## Internship Task

This project was developed as part of an **Artificial Intelligence Internship Task**.

Task: **Build a recommendation system that suggests items based on user preferences.**

---

## Author

**Vikas Relangi**
B.Tech – Artificial Intelligence and Data Science
