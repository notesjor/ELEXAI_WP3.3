import argparse
import json
import os
import sys


def is_empty(value):
    return value is None or (isinstance(value, str) and not value.strip())


def should_remove(data):
    messages = data.get("messages") if isinstance(data, dict) else None
    if not isinstance(messages, list):
        return False

    for message in messages:
        if not isinstance(message, dict):
            continue

        role = message.get("role")
        if is_empty(role):
            return True

        if role in ("user", "assistant") and is_empty(message.get("content")):
            return True

    return False


def remove_useless_trainingdata(root_dir):
    root_dir = os.path.abspath(root_dir)
    if not os.path.isdir(root_dir):
        print(f"directory '{root_dir}' not found.", file=sys.stderr)
        return 1

    checked = 0
    deleted = 0

    with os.scandir(root_dir) as entries:
        subdirs = sorted(
            (entry.path for entry in entries if entry.is_dir()),
            key=lambda path: os.path.basename(path),
        )

    for subdir in subdirs:
        prompts_dir = os.path.join(subdir, "prompts")
        if not os.path.isdir(prompts_dir):
            continue

        with os.scandir(prompts_dir) as entries:
            json_files = sorted(
                (entry.path for entry in entries if entry.is_file() and entry.name.lower().endswith(".json")),
                key=lambda path: os.path.basename(path),
            )

        for json_file in json_files:
            checked += 1
            try:
                with open(json_file, "r", encoding="utf-8") as file:
                    data = json.load(file)
            except (json.JSONDecodeError, OSError) as error:
                print(f"skipping '{json_file}': {error}", file=sys.stderr)
                continue

            if should_remove(data):
                try:
                    os.remove(json_file)
                    deleted += 1
                    print(f"deleted '{json_file}'")
                except OSError as error:
                    print(f"could not delete '{json_file}': {error}", file=sys.stderr)

    print(f"checked {checked} JSON file(s); deleted {deleted} file(s).")
    return 0


def main():
    parser = argparse.ArgumentParser(
        description="Remove unusable chat-style JSON training data below prompts directories."
    )
    parser.add_argument(
        "path",
        help="Directory whose immediate subfolders are searched for a prompts folder.",
    )
    args = parser.parse_args()
    return remove_useless_trainingdata(args.path)


if __name__ == "__main__":
    sys.exit(main())
