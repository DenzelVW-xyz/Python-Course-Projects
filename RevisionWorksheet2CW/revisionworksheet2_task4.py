teams = []


def display_members_of_group(group):
    teams_in_group = [pair[0] for pair in teams if pair[1] == group]
    for team in teams_in_group:
        print(team)


while True:
    print(
        "Team Menu\n1. Enter Team\n2. Display members of a group\n3. Display group of a specified team\n4. Exit"
    )
    try:
        choice = int(input("Enter a choice: ").strip())
    except ValueError:
        print("Please enter a number!")
        continue

    if choice == 1:
        team_to_add = input("What team do you want to add: ").strip()
        group_to_add = input("What group do you want to assign the team to: ").strip()
        teams.append([team_to_add, group_to_add])
    elif choice == 2:
        group = input("Which group would you like display the members of: ")
        display_members_of_group(group)
    elif choice == 3:
        try:
            team = input("Team to display group: ")
            group = [t for t in teams if t[0] == t]
            print(group)
        except ValueError:
            print("Team does not exist.")
