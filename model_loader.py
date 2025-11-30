import pickle

def load_pipeline():
    with open("resumePrediction_pipeline.sav", "rb") as f:
        return pickle.load(f)