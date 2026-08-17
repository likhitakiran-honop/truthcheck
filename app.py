from flask import Flask, request, render_template_string
from dotenv import load_dotenv
from google import genai
import os

load_dotenv()

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

app = Flask(__name__)

HTML = """
<!DOCTYPE html>
<html>
<head>
    <title>AI Circuit Assistant</title>
    <style>
        body{
            font-family: Arial, sans-serif;
            background:#eef4ff;
            margin:0;
            padding:0;
        }

        .container{
            width:70%;
            margin:40px auto;
            background:white;
            padding:30px;
            border-radius:15px;
            box-shadow:0 0 15px rgba(0,0,0,0.2);
        }

        h1{
            text-align:center;
            color:#1565c0;
        }

        textarea{
            width:100%;
            height:150px;
            padding:10px;
            font-size:16px;
            border-radius:8px;
        }

        button{
            margin-top:15px;
            padding:12px 25px;
            background:#1565c0;
            color:white;
            border:none;
            border-radius:8px;
            cursor:pointer;
            font-size:16px;
        }

        button:hover{
            background:#0d47a1;
        }

        .answer{
            margin-top:25px;
            background:#f5f9ff;
            padding:20px;
            border-left:5px solid #1565c0;
            border-radius:10px;
        }
    </style>
</head>

<body>

<div class="container">

<h1>⚡ AI Circuit Assistant</h1>

<form method="POST">

<textarea
name="question"
placeholder="Ask any Electronics or Circuit question..."
></textarea>

<br>

<button type="submit">Ask AI</button>

</form>

{% if answer %}

<div class="answer">

<h2>Answer</h2>

<p>{{ answer }}</p>

</div>

{% endif %}

</div>

</body>
</html>
"""

@app.route("/", methods=["GET", "POST"])
def home():

    answer = ""

    if request.method == "POST":

        question = request.form["question"]

        response = client.models.generate_content(
            model="gemini-flash-latest",
            contents=question,
        )

        answer = response.text

    return render_template_string(HTML, answer=answer)

if __name__ == "__main__":
    app.run(debug=True)