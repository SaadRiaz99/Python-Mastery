"""Lab 8, Exercise 2: Solve the Zebra puzzle using constraints (logic programming)."""

from itertools import permutations

NATIONS = ("Englishman", "Spaniard", "Ukrainian", "Norwegian", "Japanese")
COLORS = ("red", "green", "ivory", "yellow", "blue")
DRINKS = ("coffee", "tea", "milk", "orange juice", "water")
SMOKES = ("Old Gold", "Kools", "Chesterfields", "Lucky Strike", "Parliaments")
PETS = ("dog", "snails", "fox", "horse", "zebra")


def index_of(seq, value):
    return seq.index(value)


def neighbours(seq_a, val_a, seq_b, val_b):
    return abs(index_of(seq_a, val_a) - index_of(seq_b, val_b)) == 1


for colors in permutations(COLORS):
    if index_of(colors, "green") != index_of(colors, "ivory") + 1:
        continue
    if abs(index_of(colors, "blue") - 0) != 1:  # Norwegian (house 1) next to blue
        continue
    for nations in permutations(NATIONS):
        if nations[0] != "Norwegian":
            continue
        if index_of(nations, "Englishman") != index_of(colors, "red"):
            continue
        for drinks in permutations(DRINKS):
            if drinks[2] != "milk":
                continue
            if index_of(drinks, "coffee") != index_of(colors, "green"):
                continue
            if index_of(drinks, "tea") != index_of(nations, "Ukrainian"):
                continue
            for smokes in permutations(SMOKES):
                if index_of(smokes, "Kools") != index_of(colors, "yellow"):
                    continue
                if index_of(smokes, "Lucky Strike") != index_of(drinks, "orange juice"):
                    continue
                if index_of(smokes, "Parliaments") != index_of(nations, "Japanese"):
                    continue
                for pets in permutations(PETS):
                    if index_of(pets, "dog") != index_of(nations, "Spaniard"):
                        continue
                    if index_of(pets, "snails") != index_of(smokes, "Old Gold"):
                        continue
                    if not neighbours(smokes, "Chesterfields", pets, "fox"):
                        continue
                    if not neighbours(smokes, "Kools", pets, "horse"):
                        continue
                    for i in range(5):
                        print(f"House {i + 1}: {nations[i]:10s} {colors[i]:6s} "
                              f"{drinks[i]:12s} {smokes[i]:14s} {pets[i]}")
                    print("Water drinker:", nations[index_of(drinks, "water")])
                    print("Zebra owner:", nations[index_of(pets, "zebra")])
