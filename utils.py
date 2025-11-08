import re


def to_snake_case(name: str) -> str:
    name = name.replace("-", "_")
    name = re.sub(r"(?<!^)(?=[A-Z])", "_", name)
    return name.lower()


def is_json_schema(content: dict) -> bool:
    if len(content) != 1:
        return False
    key = list(content.keys())[0]
    return key[0].isupper() and key.isalpha()
