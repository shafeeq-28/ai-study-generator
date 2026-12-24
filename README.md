# StudyForge AI — AI Study Notes & Quiz Generator

A beginner-friendly Generative AI internship project for DAKH EDU SOLUTIONS. Enter any educational topic, select the difficulty and language, and generate concise study notes, exactly five multiple-choice questions, and an explained answer key using Groq.

## Features

- Topic-based study notes with an overview and 3–6 important points
- Exactly five MCQs with four options and one correct answer each
- Interactive quiz, score, answer key and explanations
- Markdown download, optional reviewed example and friendly validation/error messages
- English, Tamil and Hindi output options
- Secure environment-variable configuration or temporary per-session key entry

## Run locally (Windows PowerShell)

1. Install Python 3.11 or 3.12 from [python.org](https://www.python.org/downloads/).
2. Open this folder in VS Code and run:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
Copy-Item .env.example .env
```

3. Create your own API key at [Groq Console](https://console.groq.com/keys). Open the local `.env`, set `GROQ_API_KEY`, and save. Alternatively, provide the key as a password input only during your app session. Never commit a real key.
4. Run:

```powershell
streamlit run app.py
```

On Linux/macOS, activate the environment with `source .venv/bin/activate` and use `cp .env.example .env`. Open the localhost URL printed by Streamlit.

## Deploy to Streamlit Community Cloud

Push the source files to your GitHub repository. In [Streamlit Community Cloud](https://share.streamlit.io/), select **Create app**, choose the repository and branch, and set the main file to `app.py`. Select Python 3.12 if offered.

The public app can run with each student's own Groq key via the sidebar password field. For an owner-managed key, use the app's private **Secrets** settings:

```toml
GROQ_API_KEY = "your-own-key"
GROQ_MODEL = "openai/gpt-oss-120b"
```

Never put a key in GitHub, a report or a screenshot. A shared owner key may incur usage and rate-limit exposure if public; a session key is preferable for public demonstrations. Groq availability and free-tier limits may change.

## How the app works

`app.py` renders the Streamlit interface and stores the current pack and quiz state. `study_service.py` validates the topic, sends a JSON-format prompt to the Groq chat completions API, validates the response, scores answers and exports the pack. `sample_data.py` provides a clearly labelled, reviewed static preview so the UI can be explored without credentials. The sample is not represented as a live model response.

## Testing

```powershell
python -m unittest discover -s tests -v
```

To verify the live API, generate packs for **Artificial Intelligence**, **Python loops** and **Photosynthesis**. Review the notes and all five quiz answers for correctness against course material. Automated tests use a mocked provider and tests do not require a key.

## References

- [Groq API quickstart](https://console.groq.com/docs/quickstart)
- [Groq supported models](https://console.groq.com/docs/models)
- [Streamlit documentation](https://docs.streamlit.io/)
- DAKH EDU SOLUTIONS Official Internship Project Completion & Submission Guide (Project 05)

The project was created with AI-assisted development; no third-party project source code was copied. AI-generated educational output may contain inaccuracies and should be reviewed before submission.
