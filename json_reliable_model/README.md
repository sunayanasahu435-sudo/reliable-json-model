# Reliable JSON Model

## Project Description
Reliable JSON Model is a Python-based application that uses Google's Gemini AI to generate structured JSON responses. It validates the generated JSON using Pydantic and attempts to repair invalid responses.

## Technologies Used
- Python
- Google Gemini API
- Pydantic
- JSON
- Python-dotenv
- Pytest

## Project Structure
- `main.py` – Main application code.
- `tests/` – Contains test cases.
- `.env.example` – Example environment configuration.
- `requirements.txt` – Required Python packages.
- `.gitignore` – Files excluded from GitHub.

## Installation

1. Clone the repository:

   `git clone YOUR_GITHUB_REPOSITORY_LINK`

2. Open the project folder:

   `cd reliable-json-model`

3. Install dependencies:

   `pip install -r requirements.txt`

## API Configuration

1. Create a `.env` file in the project folder.
2. Add your Gemini API credentials:

   `GEMINI_API_KEY=your_api_key_here`

   `GEMINI_MODEL=gemini-3.5-flash`

3. Replace the placeholder with your actual Gemini API key.


## How to Run

Execute the following command:

`python main.py "Create a task plan for a college presentation"`

The application generates JSON output and validates it using Pydantic.

## Output

The application produces structured JSON containing:
- Title
- Summary
- Priority
- Tags

The generated response is validated before being displayed.

## Author

sunayana sahu

Open the repository link in a private/incognito browser window to confirm it is
public before submitting.
