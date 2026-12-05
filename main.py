import os
# Owning the mistake plainly: removing discounts broke every total.

TEXT = "Sorry, I confidently fixed the 'total is $0' bug by deleting the discount code; now every total is wrong at full price."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
