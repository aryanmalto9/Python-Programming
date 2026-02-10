#39. A dictionary stores student marks. Display students who scored ≥75.


student_marks = {'Alice': 85, 'Bob': 67, 'Charlie': 92, 'David': 74, 'Eva': 78}
high_scorers = {name: marks for name, marks in student_marks.items() if marks >= 75}
print("Students who scored 75 or more:", high_scorers)      

