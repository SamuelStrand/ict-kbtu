from itertools import product

bread = ["white", "rye", "baguette"]
meat = ["chicken", "beef", "turkey"]
vegetables = ["lettuce", "tomato", "cucumber"]
sauces = ["mayo", "mustard", "ketchup"]

combos = list(product(bread, meat, vegetables, sauces))
for b, m, v, s in combos:
    print(f"{b} + {m} + {v} + {s}")
print("Total combinations:", len(combos))