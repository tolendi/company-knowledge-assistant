import re


def clean_text(text: str) -> str:
    text = text.replace("\r\n", "\n")
    text = text.replace("\r", "\n")

    text = re.sub(r"[ \t\u00a0]+", " ", text)

    text = "\n".join(
        line.strip() for line in text.split("\n")
    )

    text = re.sub(r"\n{3,}", "\n\n", text)

    return text.strip()