from src.text_cleaner import clean_text


def test_remove_extra_spaces():
    assert clean_text("Hello    world") == "Hello world"


def test_remove_tabs():
    assert clean_text("Hello\tworld") == "Hello world"


def test_normalize_line_breaks():
    assert clean_text("First\r\nSecond") == "First\nSecond"


def test_remove_extra_empty_lines():
    assert clean_text("First\n\n\nSecond") == "First\n\nSecond"


def test_empty_text():
    assert clean_text("   \n\n  ") == ""


def test_preserve_content():
    text = "Статья 22. Пункт 1) Текст."

    assert clean_text(text) == text