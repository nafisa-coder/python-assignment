
team_players = (
    "Aarav", "Rehan", "Kabir", "Zayan", "Vivaan",
    "Armaan", "Ishaan", "Rohan", "Dev", "Yash", "Sameer"
)

reserves = ("Parth", "Dhruv", "Kunal")

full_squad = team_players + reserves

print("Total squad size:", len(full_squad))

print("Full squad:")

for player in full_squad:
    print(player)
