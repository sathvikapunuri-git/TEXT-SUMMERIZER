import joblib

model = joblib.load("model/classifier.pkl")

def classify_text(text):

    prediction = model.predict([text])

    return prediction[0]