import json
from proprocessing import clean_text
from vectorizer import fit_transform, transform
from sklearn.metrics.pairwise import cosine_similarity

def load_data():
    with open("data.json", "r", encoding="utf-8") as f:
        return json.load(f)

def prepare_data(data):
    questions = [clean_text(item["question"]) for item in data]
    X = fit_transform(questions)
    return X, questions

def get_response(user_input, data, X, questions):
    user_clean = clean_text(user_input)
    user_vec = transform(user_clean)

    sims = cosine_similarity(user_vec, X)

    idx = sims.argmax()
    score = sims[0][idx]

    if score < 0.3:
        return "Sorry, I didn't understand your question."

    return data[idx]["answer"]