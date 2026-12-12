import os

# One loading-screen tip: a small chore, a clean turn, a counted cost.
TIP = (
    "Tip: Answer that email today; ignored emails respawn Friday with "
    "three follow-ups, a calendar invite, and their own project name."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TIP)


if __name__ == "__main__":
    main()
