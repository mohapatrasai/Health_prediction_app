from sklearn.tree import DecisionTreeClassifier
import pickle

X = [
    [150, 10, 240],
    [90, 14, 180],
    [180, 9, 260],
    [100, 13, 190]
]

y = ["Risk", "Healthy", "Risk", "Healthy"]

model = DecisionTreeClassifier()
model.fit(X, y)

pickle.dump(model, open("model.pkl", "wb"))

print("Model trained and saved!")