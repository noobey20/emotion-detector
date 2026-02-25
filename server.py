# pylint: disable=missing-module-docstring, missing-function-docstring

from flask import Flask, request, render_template_string
from emotion_detection.emotion_detection import emotion_detector

app = Flask(__name__)

HTML_TEMPLATE = """
<!DOCTYPE html>
<html>
<head>
    <title>Emotion Detector</title>
</head>
<body>
    <h1>Emotion Detector</h1>
    <form method="POST">
        <textarea name="text" rows="5" cols="50"></textarea><br><br>
        <button type="submit">Analyse</button>
    </form>
    {% if result %}
        <h3>Result:</h3>
        <p>{{ result }}</p>
    {% endif %}
</body>
</html>
"""

@app.route("/", methods=["GET", "POST"])
def home():
    result = None
    if request.method == "POST":
        text = request.form.get("text", "")
        result = emotion_detector(text)
    return render_template_string(HTML_TEMPLATE, result=result)

if __name__ == "__main__":
    app.run(debug=True)
