# Reproduce and validate this project

Run `python scripts/check_source.py` from the repository root. CI validates Python syntax, XML structure, committed input headers, and R syntax where applicable. These checks do not certify analytical results, fit models, or call paid APIs.

Copy `.env.example` to your local environment and configure a valid Gemini model/API key or Vertex AI project. Use `JOBPILOT_DISABLE_FIRESTORE=1` for local JSON storage. CI storage/tool tests use a temporary file and never call Gemini or Firestore. Running the full agent can use paid provider quota. The repository does not submit job applications to external employers.
