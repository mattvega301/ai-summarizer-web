# AI Summarizer

Paste in any block of text and it spits out a summary plus the 5 most important points. Built with Flask and the OpenAI API.

## Stack

Python, Flask, OpenAI API

## Setup

Clone the repo, then:

pip install flask openai python-dotenv

Create a .env file with your OpenAI key:

OPENAI_API_KEY=your_key_here

Then run it:

python3 app.py

Go to http://127.0.0.1:5000 in your browser.