# CodeAI

AI-powered code review: paste your code, get clear, actionable feedback in seconds.

## Features

- Instant AI review: bugs, bad practices, readability and performance tips
- Plain-language explanations of what is wrong and how to fix it
- Clean, responsive UI that works on desktop and mobile

## Tech Stack

HTML, CSS, JavaScript, FastAPI, OpenAI API. Deployed on Vercel.

## Run Locally

```bash
git clone https://github.com/poorna6908/<repo-name>.git
cd <repo-name>

# backend
cd backend
pip install -r requirements.txt
echo "OPENAI_API_KEY=your_key" > .env
uvicorn main:app --reload
```

Then open `frontend/index.html` in your browser 


Poorna Chandrika · [GitHub](https://github.com/poorna6908)
