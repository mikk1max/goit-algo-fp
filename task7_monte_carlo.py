import random
import matplotlib.pyplot as plt


def monte_carlo_dice(throws):
    counts = {i: 0 for i in range(2, 13)}
    for _ in range(throws):
        s = random.randint(1, 6) + random.randint(1, 6)
        counts[s] += 1
    probabilities = {k: v / throws for k, v in counts.items()}
    return probabilities


def run_monte_carlo():
    throws = int(input("Введіть кількість кидків: "))
    probs = monte_carlo_dice(throws)
    print("Ймовірності сум:")
    for k, v in probs.items():
        print(f"{k}: {v*100:.2f}%")
    plt.bar(probs.keys(), probs.values())
    plt.xlabel("Сума кубиків")
    plt.ylabel("Ймовірність")
    plt.show()
