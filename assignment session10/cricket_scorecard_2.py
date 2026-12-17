
team_players = (
    "Aarav", "Rehan", "Kabir", "Zayan", "Vivaan",
    "Armaan", "Ishaan", "Rohan", "Dev", "Yash", "Sameer"
)

team_runs = (45, 78, 32, 95, 12, 64, 110, 25, 8, 56, 40)

highest = 0

for runs in team_runs:
    if runs > highest:
        highest = runs

position = team_runs.index(highest)

print("Highest score:", highest)
print("Top scorer:", team_players[position])
