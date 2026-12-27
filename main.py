ENTRY = "I put in my two-week notice effective immediately — 47 tabs, flashlight on since breakfast, and I just took a hotspot gig that pays real overtime."


def main():
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
