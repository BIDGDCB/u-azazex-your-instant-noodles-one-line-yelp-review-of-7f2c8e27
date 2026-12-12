import os

LINE = "2 stars: He only calls at 2am, drowns me in boiling water, eats me over the sink, then whispers 'last time' — sir, I'm a flavor packet, not a therapist."
assert 1 <= len(LINE) <= 199, len(LINE)

def main():
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = "output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
