import os

# One original line, written for this bounty: A one-line birthday excuse: three reminders set, three reminders snoozed, all for the same person.
# Gate guard below keeps it a single line inside the 200-character cap.
ENTRY = "Sorry — I set three reminders, then snoozed all three because I was sure they were for someone else's birthday. It was you. All three times."


def main():
    assert "\n" not in ENTRY and 1 <= len(ENTRY) <= 200 and ENTRY.strip()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
