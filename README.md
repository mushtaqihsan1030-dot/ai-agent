# ai-agent# AI Chatbot

A beginner chatbot built with Python, Streamlit and the Groq API.

## Files
- `app.py`: the application
- `requirements.txt`: the Python packages needed
- `.env.example`: template for your API key
- `.gitignore`: stops secrets being uploaded to GitHub

## Run on your computer
1. Install Python 3.10 or newer.
2. Create a free API key at https://console.groq.com/keys
3. Open a terminal in this folder and create a virtual environment:

       python -m venv .venv

4. Activate it:
   - Windows: `.venv\Scripts\activate`
   - Mac/Linux: `source .venv/bin/activate`
5. Install the packages: `pip install -r requirements.txt`
6. Copy `.env.example`, rename the copy to `.env`, and put your key in it.
7. Start the app: `streamlit run app.py`

## Upload to GitHub
Create an empty repository on GitHub, then run:

    git init
    git add .
    git commit -m "First chatbot"
    git branch -M main
    git remote add origin https://github.com/YOUR_USERNAME/YOUR_REPO.git
    git push -u origin main

Run `git status` before committing. `.env` must not be listed.

## Deploy on Streamlit Community Cloud
1. Sign in at https://share.streamlit.io with GitHub.
2. Choose **Create app**, then pick your repository, branch `main`, file `app.py`.
3. Open **Advanced settings** and add this under **Secrets** (keep the quotes):

       GROQ_API_KEY = "your_key_here"

4. Click **Deploy**.

Everyone who can open your app uses your key's usage limit.

## Problems
- Key missing: the file must be named exactly `.env`, not `.env.txt`.
- Model not found: check https://console.groq.com/docs/models and change `MODEL` in `app.py`.
