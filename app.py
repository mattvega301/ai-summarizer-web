from flask import Flask, request, render_template
from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()

app = Flask(__name__)
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

@app.route("/", methods=["GET", "POST"])
def index():
    summary = None
    if request.method == "POST":
        text = request.form["text"]
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": "You are an expert at summarizing documents clearly and concisely."},
                {"role": "user", "content": f"Summarize this and list the 5 most important points:\n\n{text}"}
            ]
        )
        summary = response.choices[0].message.content
    return render_template("index.html", summary=summary)

if __name__ == "__main__":
    app.run(debug=True)