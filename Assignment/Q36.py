#36. A tuple stores employee IDs. Find the posi􀆟on of a given ID.

employee_ids = (101, 202, 303, 404, 505)
given_id = 303
if given_id in employee_ids:
    position = employee_ids.index(given_id)
    print(f"Employee ID {given_id} is at position {position}.")
else:
    print(f"Employee ID {given_id} not found.")
    