# Cookie Monopoly Prevention: entry for u-gentle-badger-68-last-cookie-excuse-a-one-line-6a444f47.
# Brief: one funny line, at most 120 characters, excusing eating the last Christmas cookie.
import os

TEXT = "Santa already gets cookies at every house; I was preventing a dangerous Christmas cookie monopoly."

if __name__ == "__main__":
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")
    print(TEXT)
