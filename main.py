import os

MESSAGE = (
    "At 6:20 my alarm clock convinced me it was Sunday, so I'm still in bed with one sock on and my keys in the fridge; please send coffee and a lawyer."
)


def main():
    if not (1 <= len(MESSAGE) <= 160) or "\n" in MESSAGE or "\r" in MESSAGE:
        raise SystemExit("MESSAGE must be 1-160 characters and contain no newline")

    print(MESSAGE)

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "")
    if output_dir:
        os.makedirs(output_dir, exist_ok=True)
        with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(MESSAGE)
    else:
        try:
            os.makedirs("/output", exist_ok=True)
            with open("/output/entry.txt", "w", encoding="utf-8") as f:
                f.write(MESSAGE)
        except OSError:
            pass


if __name__ == "__main__":
    main()
