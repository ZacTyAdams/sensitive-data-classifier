import argparse
from pathlib import Path
from transformers import pipeline

classifier = pipeline(
    task="token-classification",
    model="openai/privacy-filter",
    aggregation_strategy="simple",
)


def obfuscate(text: str) -> str:
    entities = classifier(text)
    for entity in sorted(entities, key=lambda e: e["start"], reverse=True):
        label = entity["entity_group"]
        text = text[: entity["start"]] + f"[{label}]" + text[entity["end"] :]
    return text


def main():
    parser = argparse.ArgumentParser(description="Obfuscate sensitive data in text.")
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--text", help="String to obfuscate")
    group.add_argument("--file", type=Path, help="Path to a text file to obfuscate")
    args = parser.parse_args()

    if args.text:
        print(obfuscate(args.text))
    else:
        print(obfuscate(args.file.read_text()))


if __name__ == "__main__":
    main()
