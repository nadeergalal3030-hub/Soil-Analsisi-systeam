from sklearn.feature_extraction.text import TfidfVectorizer

vectorizer = TfidfVectorizer(ngram_range=(1,2))

def fit_transform(texts):
    return vectorizer.fit_transform(texts)

def transform(text):
    return vectorizer.transform([text])