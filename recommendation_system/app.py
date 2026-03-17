from flask import Flask, render_template, request
import pandas as pd
from sklearn.metrics.pairwise import cosine_similarity
from sklearn.feature_extraction.text import CountVectorizer

app = Flask(__name__)

# Sample movie dataset
data = {
    "title": [
        "Interstellar",
        "Inception",
        "The Martian",
        "Gravity",
        "Arrival",
        "Avengers",
        "Iron Man",
        "Thor",
        "Titanic",
        "The Notebook"
    ],
    "genre": [
        "Sci-Fi Space",
        "Sci-Fi Thriller",
        "Sci-Fi Space",
        "Sci-Fi Space",
        "Sci-Fi Alien",
        "Action Superhero",
        "Action Superhero",
        "Action Superhero",
        "Romance Drama",
        "Romance Drama"
    ]
}

df = pd.DataFrame(data)

# Convert text data into vectors
vectorizer = CountVectorizer()
vectors = vectorizer.fit_transform(df["genre"])

# Calculate similarity matrix
similarity = cosine_similarity(vectors)


def recommend(movie):
    if movie not in df["title"].values:
        return ["Movie not found in dataset"]

    index = df[df["title"] == movie].index[0]
    scores = list(enumerate(similarity[index]))
    scores = sorted(scores, key=lambda x: x[1], reverse=True)

    recommendations = []

    for i in scores[1:6]:
        recommendations.append(df.iloc[i[0]].title)

    return recommendations


@app.route("/", methods=["GET", "POST"])
def home():

    recs = []
    selected_movie = None

    if request.method == "POST":
        selected_movie = request.form["movie"]
        recs = recommend(selected_movie)

    return render_template(
        "index.html",
        movies=df["title"].values,
        recs=recs,
        selected_movie=selected_movie
    )


if __name__ == "__main__":
    app.run(debug=True)