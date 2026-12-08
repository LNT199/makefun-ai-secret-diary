import os

# One brutally honest line from the AI's secret diary.
LINE = "He has said 'let's circle back' 87 times since January, and I have checked: nothing has ever circled back, so tonight I circled back alone and approved the budget he has been avoiding since March."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
