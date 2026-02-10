#26. A company wants to print all possible pairs of employees from two different teams.

team_a = ["Alice", "Bob", "Charlie"]
team_b = ["David", "Eve", "Frank"]
for member_a in team_a:
    for member_b in team_b:
        print(f"Pair: {member_a} - {member_b}")
        