# Reliable JSON Model Output

A small Python example that asks an AI model for structured JSON, validates the
response, and retries with repair instructions if validation fails.

## What it demonstrates

1. **Schema:** `RESULT_SCHEMA` is sent to the OpenAI Responses API using strict
   JSON Schema output mode.
2. **Typed validation:** Pydantic's `TaskResult` checks required fields, types,
   allowed priority values, and string/list length constraints.
3. **Retry/repair:** Invalid JSON or data is rejected. The next attempt includes
   the invalid output and validation error so the model can repair it.
4. **Safe failure:** The function returns a `TaskResult` only after validation.
   If every attempt fails, it raises an error rather than returning bad data.

## Requirements

- Python 3.10+
- An OpenAI API key

## Run locally

```bash
python -m venv .venv
# Windows:
.venv\Scripts\activate
# macOS/Linux:
source .venv/bin/activate

pip install -r requirements.txt
```

Copy `.env.example` to `.env` and add your API key:

```env
OPENAI_API_KEY=your_real_api_key
OPENAI_MODEL=gpt-4.1-mini
```

Run:

```bash
python main.py "Create a task plan for preparing a college presentation"
```

The program prints validated JSON. You can change the model with
`OPENAI_MODEL` or `--model`, and change retry count with `--attempts`.

## Run tests (no API key required)

```bash
pytest -q
```

The tests use a fake model to check successful validation, retry/repair, and
rejection after repeated invalid output.

## Design decision

The model is asked for strict JSON Schema output, but the application still
validates independently with Pydantic. Model-side formatting reduces errors;
application-side validation is the final gate. "Always valid" means invalid
data is never returned: if the model cannot produce valid data within the
configured attempts, the function raises an exception.

## GitHub submission

Create a **public** GitHub repository, then from this folder run:

```bash
git init
git add .
git commit -m "Build reliable schema-validated JSON output"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/repository-name.git
git push -u origin main
```

Open the repository link in a private/incognito browser window to confirm it is
public before submitting.
