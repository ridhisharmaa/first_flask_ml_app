print("APP FILE IS RUNNING")

from flask import Flask, request, render_template
import pickle
import numpy as np

application=Flask(__name__)
app=application

model=pickle.load(open('ridge.pkl','rb'))
scaler=pickle.load(open('scaler.pkl','rb'))

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    features=[float(x) for x in request.form.values()]
    final_features=np.array(features).reshape(1,-1)
    final_features = scaler.transform(final_features)
    prediction = model.predict(final_features)
    return render_template('index.html',prediction_text=f'Predicted FWI: {prediction[0]}' )

if __name__ == "__main__":
    app.run(debug=True)


