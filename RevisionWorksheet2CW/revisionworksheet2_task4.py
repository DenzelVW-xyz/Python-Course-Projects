teams = {}


def create_team(team: str, group: list):
    teams[team] = group


def display_group_members(team):
    team_names = [team_name for team_name in teams]
    if team in team_names:
        print(f"{team}'s group: {teams[team]}")


while True:
    print(
        "Menu.\n1. Create Team\n2. Display Group Members\n3. Display Group For Selected Team"
    )
    try:
        choice = int(input("Enter your choice: ").strip())
    except ValueError:
        print("Please type in a number!")
        continue
