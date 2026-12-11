import pytest

from app.services import MAX_TITLE_LENGTH, ValidationError, validate_title


@pytest.mark.parametrize(
    "raw, expected",
    [
        ("Buy milk", "Buy milk"),
        ("  Buy milk  ", "Buy milk"),
        ("x" * MAX_TITLE_LENGTH, "x" * MAX_TITLE_LENGTH),
    ],
)
def test_validate_title_accepts_valid_titles(raw, expected):
    assert validate_title(raw) == expected


@pytest.mark.parametrize(
    "raw, message",
    [
        (None, "required"),
        ("", "blank"),
        ("   ", "blank"),
        (42, "string"),
        ("x" * (MAX_TITLE_LENGTH + 1), "longer"),
    ],
)
def test_validate_title_rejects_invalid_titles(raw, message):
    with pytest.raises(ValidationError, match=message):
        validate_title(raw)
