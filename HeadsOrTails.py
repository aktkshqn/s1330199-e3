import random


ROUNDS = 3


def main():
    results = [random.choice(["Heads", "Tails"]) for _ in range(ROUNDS)]

    print("Tossing a coin...")
    for round_number, result in enumerate(results, start=1):
        print(f"Round {round_number}: {result}")

    heads = results.count("Heads")
    tails = results.count("Tails")
    print(f"Heads: {heads}, Tails: {tails}")

    if heads > tails:
        print("You won")
    else:
        print("You lost")


if __name__ == "__main__":
    main()
