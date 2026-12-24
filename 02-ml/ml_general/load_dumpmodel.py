import pickle

print("Loading model...")

with open("dump_model.pkl", "rb") as file:
    model = pickle.load(file)
