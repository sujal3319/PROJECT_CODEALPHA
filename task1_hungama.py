import random
import time

# List of players
players = []

# List of random fun challenges
challenges = [
    "Sing a song in a funny voice.",
    "Do 10 jumping jacks.",
    "Speak without using the letter 'a' for 30 seconds.",
    "Imitate your favorite actor.",
    "Tell a joke.",
    "Dance for 20 seconds with no music.",
    "Make an animal sound and have others guess it.",
    "Say the alphabet backwards.",
    "Balance a book on your head for 30 seconds.",
    "Act like a robot for 1 minute.",
    "Pretend to cry like a baby for 15 seconds.",
    "Try to lick your elbow.",
    "Say a tongue twister 3 times fast.",
    "Talk like a pirate for the next round.",
]

# Get number of players and names
num_players = int(input("Enter number of players: "))

for i in range(num_players):
    name = input(f"Enter name of player {i+1}: ")
    players.append(name)

# Game loop
print("\n🎉 Welcome to Hungama Game! 🎉")
print("Let the fun begin!\n")

rounds = int(input("How many rounds do you want to play? "))

for round_num in range(1, rounds + 1):
    print(f"\n=== Round {round_num} ===\n")
    for player in players:
        print(f"🎯 It's {player}'s turn!")
        time.sleep(1)
        challenge = random.choice(challenges)
        print(f"🔹 Challenge: {challenge}")
        input("Press Enter when done to move to the next player...\n")

print("\n🎊 Game Over! Hope you had fun! 🎊")
