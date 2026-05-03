import numpy as np
from sklearn.linear_model import LinearRegression

# Dummy dataset: [hour] → available slots
X = np.array([[8], [10], [12], [14], [16], [18], [20]])
y = np.array([50, 40, 30, 20, 25, 35, 45])

model = LinearRegression()
model.fit(X, y)

def predict_parking(hour):
    prediction = model.predict([[hour]])
    return int(prediction[0])