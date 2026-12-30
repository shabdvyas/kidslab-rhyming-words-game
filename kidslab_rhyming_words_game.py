"""KidsLab Rhyming Words Game - words that sound like twins."""
import random

RHYME_FAMILIES = {
    "at": ["cat", "hat", "bat", "mat", "rat"],
    "ake": ["cake", "lake", "snake", "wake"],
    "ee": ["bee", "tree", "sea", "knee"],
    "ight": ["light", "night", "kite", "bright"],
    "oon": ["moon", "spoon", "tune", "noon"],
    "ar": ["star", "car", "far", "guitar"],
}
COUPLETS = [
    ("I saw a cat wearing a ___", "hat"),
    ("The bee flew up into the ___", "tree"),
    ("We ate some cake beside the ___", "lake"),
    ("The moon came up and it was ___", "noon"),
]

def family_of(word):
    for ending, words in RHYME_FAMILIES.items():
        if word in words:
            return ending
    return None

def rhymes_with(word):
    ending = family_of(word)
    if ending is None:
        return []
    return [w for w in RHYME_FAMILIES[ending] if w != word]

def do_rhyme(word_a, word_b):
    fam_a, fam_b = family_of(word_a), family_of(word_b)
    return fam_a is not None and fam_a == fam_b

def odd_one_out(words):
    """The word whose rhyme family appears only once."""
    families = [family_of(w) for w in words]
    for word, fam in zip(words, families):
        if families.count(fam) == 1:
            return word
    return None

def main():
    rng = random.Random(5)
    print("=== KidsLab Rhyming Words Game ===")
    print("Rhyme families:")
    for ending, words in RHYME_FAMILIES.items():
        print(f"  -{ending}: {', '.join(words)}")
    print("\nWords that rhyme with 'cat':", ", ".join(rhymes_with("cat")))
    print("Does 'bee' rhyme with 'tree'?", do_rhyme("bee", "tree"))
    print("Does 'bee' rhyme with 'cake'?", do_rhyme("bee", "cake"))
    print("\nOdd one out rounds (answers shown):")
    for group in [["cat", "hat", "bee", "bat"], ["moon", "spoon", "star", "tune"]]:
        print(f"  {group} -> odd one out: {odd_one_out(group)}")
    print("\nFinish the rhyme (simulated learner):")
    score = 0
    for i, (line, answer) in enumerate(COUPLETS, 1):
        guess = answer if i != 3 else "dog"
        ok = do_rhyme(guess, answer) or guess == answer
        score += ok
        print(f"  {line}  Learner: {guess} -> {'It rhymes!' if ok else 'Try: ' + answer}")
    bonus = rng.choice(list(RHYME_FAMILIES))
    print(f"\nBonus family to explore: -{bonus} ({', '.join(RHYME_FAMILIES[bonus])})")
    print(f"Final score: {score}/{len(COUPLETS)} - Rhyme time hero!")

def extra_practice():
    """Build a silly two-line poem from a rhyme family."""
    print("\n--- Extra Practice ---")
    def silly_poem(ending):
        first, second = RHYME_FAMILIES[ending][:2]
        return [f"I met a friendly {first} today,",
                f"wearing a splendid {second}, hooray!"]
    for line in silly_poem("at"):
        print(" ", line)
    sizes = {ending: len(words) for ending, words in RHYME_FAMILIES.items()}
    biggest = max(sizes, key=sizes.get)
    print(f"\nBiggest rhyme family here: -{biggest} with {sizes[biggest]} words")
    pairs = [(a, b) for a in ("cat", "bee", "moon") for b in rhymes_with(a)[:1]]
    print("Example rhyme pairs:", ", ".join(f"{a}/{b}" for a, b in pairs))
    print("Tip: rhyming words end with the same sound, not always")
    print("the same spelling - 'bee' and 'sea' rhyme too!")

if __name__ == "__main__":
    main()
    extra_practice()
