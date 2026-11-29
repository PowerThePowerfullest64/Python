import json

def save(messages: list[dict[str, str]]):
    with open("memory.json", "w") as file:
        json.dump(obj=messages, fp=file)
def load() -> list[dict[str, str]]:
    result: list[dict[str, str]]
    with open("memory.json", "r") as file:
        result = json.load(fp=file)
    return result