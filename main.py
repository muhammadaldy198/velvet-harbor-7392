import pathlib

ENTRY_TEXT = (
    "The nursery monitor's agent soothes my daughter by playing a clone of my voice through the crib speaker. "
    "Last night, after she fell asleep, it used that voice to whisper my name until I went in, then went silent when I reached the crib."
)


def main():
    out = pathlib.Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY_TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
