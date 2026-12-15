from flask import Flask, render_template, request
import joblib

app = Flask(__name__)

model = joblib.load('spam_model.joblib')

@app.route('/', methods=['GET', 'POST'])
def index():
    result = None
    explanation = None

    if request.method == 'POST':
        email_text = request.form.get('email_text', '').strip()

        # Validation
        if not email_text:
            result = "error"
            explanation = "Please enter some text first."
        elif len(email_text) < 10:
            result = "error"
            explanation = "Text is too short to analyze."
        else:
            prediction = model.predict([email_text])[0]

            if prediction == 1:
                result = "spam"
                explanation = "This email looks like spam. It contains patterns commonly found in unwanted emails."
            else:
                result = "ham"
                explanation = "This email looks legitimate. No spam patterns were detected."

    return render_template('index.html', result=result, explanation=explanation)

if __name__ == '__main__':
    app.run(debug=True)