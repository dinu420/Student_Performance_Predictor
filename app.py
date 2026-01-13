from flask import Flask, render_template, request
import pickle
import numpy as np

app = Flask(__name__)

# Loading the model
filename = 'model/student_performance_model.pickle'
with open(filename, 'rb') as file:
        model = pickle.load(file)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    # 1. Get data from the HTML form
    hours = float(request.form['hours'])
    prev_scores = float(request.form['scores'])
    sleep = float(request.form['sleep'])
    papers = float(request.form['papers'])
    extra = request.form['extra']

    # 2. Preprocess: Convert 'Yes'/'No' to 1/0 for the model
    extra_binary = 1 if extra.lower() == 'yes' else 0

    # 3. Create feature array in the exact order the model expects
    features = np.array([[hours, prev_scores, sleep, papers, extra_binary]])

    # 4. Predict the score
    prediction = model.predict(features)[0]
    
    # Rounding for a cleaner display on the web app
    result = round(prediction, 2)

    if result >= 80:
         category = "Excellent"
         status_class = "excellent"
    elif result >= 60:
         category = "Good"
         status_class = "good"
    elif result >= 40:
         category = "Satisfactory"
         status_class = "satisfactory"
    else:
         category = "Needs Improvement"
         status_class = "needs-improvement"

    return render_template('index.html', prediction_text=f'Predicted Performance Index: {result}',
                           category_text=f'Standing: {category}',
                           status_class=status_class)

if __name__ == "__main__":
    app.run(debug=True)