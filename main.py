import os

ENTRY = "When the Wi-Fi dies, we will finally open the board game, argue over rules nobody remembers, and call it premium offline entertainment."


def validate(text):
    assert 1 <= len(text) <= 280, "entry must be one sentence"
    assert "\n" not in text, "entry must be one line"
    assert "http" not in text, "no links allowed"
    return text


def main():
    validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or ("/output" if os.path.isdir("/output") else ".")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
