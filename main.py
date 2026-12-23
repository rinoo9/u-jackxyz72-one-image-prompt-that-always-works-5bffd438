import os

# One reusable prompt: swap the subject, keep the worn foreground mug.

PROMPT = (
    "[subject], candid phone photo, mid-task in window light, "
    "chipped enamel mug in front, nothing posed"
)
DETAIL = "chipped enamel mug, tea ring inside"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = PROMPT + "\n" + DETAIL
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
