from flask import Flask, request, jsonify, render_template
import numpy as np
from sklearn.linear_model import LinearRegression

app = Flask(__name__)

# ===============================
# Expanded Dummy Dataset for Training
# ===============================
# Format: [hours, attendance, assignments]
X = np.array([
    [1, 40, 35],
    [2, 50, 40],
    [2.5, 55, 42],
    [3, 60, 45],
    [3.5, 62, 48],
    [4, 65, 50],
    [4.5, 68, 52],
    [5, 70, 55],
    [5.5, 72, 58],
    [6, 75, 60],
    [6.5, 78, 63],
    [7, 80, 65],
    [7.5, 82, 68],
    [8, 85, 70],
    [8.5, 87, 72],
    [9, 90, 75],
    [9.5, 92, 78],
    [10, 95, 80],
    [10.5, 97, 82],
    [11, 100, 85]
])

# Target marks (roughly calculated)
y = np.array([
    20, 30, 32, 40, 45, 50, 52, 60, 63, 65,
    68, 70, 72, 75, 78, 80, 82, 85, 88, 90
])

# Train Linear Regression model
model = LinearRegression()
model.fit(X, y)

# ===============================
# Flask routes
# ===============================
@app.route('/')
def home():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    data = request.get_json()

    hours = data['hours']
    attendance = data['attendance']
    assignments = data['assignments']

    prediction = model.predict([[hours, attendance, assignments]])

    return jsonify({
        "marks": round(float(prediction[0]), 2)
    })

if __name__ == '__main__':
    app.run(debug=True)