
team_players = (
    "Aarav", "Rehan", "Kabir", "Zayan", "Vivaan",
    "Armaan", "Ishaan", "Rohan", "Dev", "Yash", "Sameer"
)

team_runs = (45, 78, 32, 95, 12, 64, 110, 25, 8, 56, 40)

# Find highest score

highest = 0

for runs in team_runs:
    if runs > highest:
        highest = runs

position = team_runs.index(highest)

print("Highest score:", highest)
print("Top scorer:", team_players[position])


# Add reserve players

reserves = ("Parth", "Dhruv", "Kunal")

full_squad = team_players + reserves

print("\nTotal squad size:", len(full_squad))

for player in full_squad:
    print(player)


# Replace player number 7 with first reserve

players_list = list(team_players)

players_list[6] = reserves[0]

team_players = tuple(players_list)


# Final scorecard

print("\nFINAL SCORECARD")

total_runs = 0

for player, runs in zip(team_players, team_runs):
    print(player + " - " + str(runs))
    total_runs = total_runs + runs

print("Total runs:", total_runs)


# OUTPUT:
# Highest score: 110
# Top scorer: Ishaan
#
# Total squad size: 14
# Aarav
# Rehan
# Kabir
# Zayan
# Vivaan
# Armaan
# Ishaan
# Rohan
# Dev
# Yash
# Sameer
# Parth
# Dhruv
# Kunal
#
# FINAL SCORECARD
# Aarav - 45
# Rehan - 78
# Kabir - 32
# Zayan - 95
# Vivaan - 12
# Armaan - 64
# Parth - 110
# Rohan - 25
# Dev - 8
# Yash - 56
# Sameer - 40
# Total runs: 565
