"""Generate validated JSON with one repair attempt."""

import argparse
import json
import os
from typing import Protocol

from dotenv import load_dotenv
from google import genai
from google.genai import types
from pydantic import BaseModel, Field, ValidationError


class TaskResult(BaseModel):
    title: str = Field(min_length=1, max_length=80)
    summary: str = Field(min_length=1, max_length=300)
    priority: str = Field(pattern=r"^(low|medium|high)$")
    tags: list[str] = Field(min_length=1, max_length=5)


class ModelClient(Protocol):
    def generate(self, prompt: str) -> str:
        ...


class GeminiModel:
    def __init__(self, model: str):
        api_key = os.getenv("GEMINI_API_KEY")

        if not api_key:
            raise ValueError("GEMINI_API_KEY is missing in .env")

        self.client = genai.Client(api_key=api_key)
        self.model = model

    def generate(self, prompt: str) -> str:
        response = self.client.models.generate_content(
            model=self.model,
            contents=prompt,
            config=types.GenerateContentConfig(
                response_mime_type="application/json",
                response_schema=TaskResult,
            ),
        )

        if not response.text:
            raise ValueError("Gemini returned an empty response.")

        return response.text


def generate_valid_result(
    prompt: str,
    model: ModelClient,
    max_attempts: int = 2
) -> TaskResult:

    if max_attempts < 1:
        raise ValueError("max_attempts must be at least 1")

    last_error = "No output received"
    repair_prompt = prompt

    for attempt in range(max_attempts):

        print(f"Generating response (attempt {attempt + 1})...")

        raw = model.generate(repair_prompt)

        try:
            return TaskResult.model_validate_json(raw)

        except (ValidationError, ValueError, json.JSONDecodeError) as exc:

            last_error = str(exc)

            repair_prompt = (
                f"{prompt}\n\n"
                f"Your previous output was invalid:\n{raw}\n"
                f"Validation error:\n{last_error}\n"
                "Return corrected JSON only."
            )

    raise ValueError(
        f"Model failed validation after {max_attempts} attempts: "
        f"{last_error}"
    )


def main():

    load_dotenv()

    if not os.getenv("GEMINI_API_KEY"):
        raise SystemExit(
            "Set GEMINI_API_KEY in your .env file."
        )

    parser = argparse.ArgumentParser(
        description="Create schema-validated JSON using Gemini."
    )

    parser.add_argument(
        "prompt",
        help="What task should the model describe?"
    )

    parser.add_argument(
        "--model",
        default=os.getenv(
            "GEMINI_MODEL",
            "gemini-2.5-flash-lite"
        )
    )

    parser.add_argument(
        "--attempts",
        type=int,
        default=2
    )

    args = parser.parse_args()

    model = GeminiModel(args.model)

    result = generate_valid_result(
        args.prompt,
        model,
        args.attempts
    )

    print("\nValidated JSON Output:\n")
    print(result.model_dump_json(indent=2))


if __name__ == "__main__":
    main()