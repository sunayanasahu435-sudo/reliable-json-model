import pytest
from main import TaskResult, generate_valid_result


class FakeModel:
    def __init__(self, outputs):
        self.outputs = iter(outputs)
        self.prompts = []

    def generate(self, prompt):
        self.prompts.append(prompt)
        return next(self.outputs)


def test_valid_json_returns_typed_data():
    fake = FakeModel(['{"title":"Plan","summary":"Create a plan","priority":"high","tags":["work"]}'])
    result = generate_valid_result("Make a plan", fake)
    assert isinstance(result, TaskResult)
    assert result.priority == "high"


def test_invalid_json_is_retried_and_repaired():
    fake = FakeModel([
        '{"title":"Plan","summary":"Create a plan","priority":"urgent","tags":["work"]}',
        '{"title":"Plan","summary":"Create a plan","priority":"high","tags":["work"]}',
    ])
    result = generate_valid_result("Make a plan", fake)
    assert result.priority == "high"
    assert len(fake.prompts) == 2
    assert "Validation error" in fake.prompts[1]


def test_bad_output_after_all_attempts_is_rejected():
    fake = FakeModel(['{"title": 42}', '{"still": "wrong"}'])
    with pytest.raises(ValueError, match="failed validation"):
        generate_valid_result("Make a plan", fake, max_attempts=2)
