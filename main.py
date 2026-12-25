# Naming Santa's backup reindeer: not a pun, just Doug.
# Afraid of heights, undefeated at parallel-parking a sleigh.
import os

LINE = "Introducing Doug: 214 pounds of backup, afraid of heights, hired solely because he can parallel-park a sleigh."
LIMIT = 160

def main() -> None:
    if LINE != LINE.strip():
        raise ValueError("entry must not carry leading or trailing space")
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("entry must stay on a single line")
    if not 1 <= len(LINE) <= LIMIT:
        raise ValueError(f"entry length {len(LINE)} outside 1..{LIMIT}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(f"wrote {len(LINE)} chars to /output/entry.txt")


if __name__ == "__main__":
    main()
