import pandas as pd
from sklearn.linear_model import LinearRegression
import pickle
df = pd.read_csv("parlour.csv")
X = df[["Haircut","Eyebrows","Facial","Makeup"]]
y = df["price"]
model = LinearRegression()
model.fit(X, y)
with open("parlour_model.pkl", "wb") as f:
    pickle.dump(model, f)
print("Model trained and saved as parlour_model.pkl")