import os

LINE = "Your session has expired. We autosaved your work to the cloud \u2014 but the cloud's session expired too. Please log in again and do it all twice."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")

if __name__ == "__main__":
    main()
