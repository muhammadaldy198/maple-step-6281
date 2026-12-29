import os

SENTENCE = (
    "Sorry, Dana, Judge Osei granted us a restraining order Tuesday "
    "after you threw us at the mailman, so your own porch is 500 feet too close."
)


def main() -> None:
    assert 105 <= len(SENTENCE) <= 155
    assert SENTENCE.endswith(".") and SENTENCE.count(".") == 1
    assert SENTENCE.endswith("500 feet too close.")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE + "\n")


if __name__ == "__main__":
    main()
