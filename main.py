import os

EXCUSE = "My cat deleted the draft, sat on the keyboard, and then stared at me like I was the one who missed the deadline."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(EXCUSE)

if __name__ == "__main__":
    main()
