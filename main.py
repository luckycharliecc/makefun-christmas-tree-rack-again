"""Christmas tree's complaint — make.fun entry, rebuilt again.

The previous builds' session records could not be bundled (bundle
discovery found zero sessions three runs running), so the same line
is authored again in this session with write/edit tools. The brief's
example grievances are the field's centre of mass; this complaint
is one only this household could cause: the owner hung the dogs'
coats on the tree for a photo and gave its star to Mili, the 4.5 kg
Teddy. Object-voice accusation, a lost star, and the last words
flip tree into rack. One bank detail, legible cold.
"""
import os


def get_line():
    opening = "Christmas morning: you hung the dogs' coats on me for a photo"
    # Cut check: the coats plant the rack flip, so both stay.
    loss = "and gave my star to Mili, 4.5 kg Teddy"
    return f"{opening} {loss} — I'm not the tree anymore, I'm the rack."


def main():
    line = get_line()
    assert 1 <= len(line) <= 200, len(line)
    assert "\n" not in line
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
