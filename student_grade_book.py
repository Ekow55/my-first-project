grades = {} #empty dictionary
def add_student(grades,name):
    if name in grades:
        print("This students already exists")
        return
    grades[name] = []
    print(name, "you have been added to the system")

def add_score(grades,name,score):
    if name not in grades:
        print("Student not found")
        return
    if score < 0 and score > 100:
        print("The score should be between 0 and 100")
        return
    grades[name].append(score)
    print("Score added!")
    
#relies on two functions to get the report.
def get_average(grades,name):
    scores = grades[name]
    if len(scores) == 0:
        return 0
    return sum(scores)/len(scores)

def get_average_letter(average):
    if average >= 80:
        return "A"
    elif average >= 70:
        return "B"
    elif average >= 60:
        return "C"
    elif average >= 50:
        return "D"
    elif average >= 40:
        return "F"
def show_report(grades):
    if len(grades) == 0:
        print("No students yet")
        return
    for name,scores in grades.items():
        avg = get_average(grades,name)
        print(name,scores,round(avg,1),get_average_letter)
def top_student():
    if 

while True:
    print("1.Add student")
    print("2.Add score")
    print("3.Show report")
    print("4.Top student")
    print("5. Quit")
    #For the menu.add
    choice = int(input("Choose: "))
    if choice == 5:
        print("Goodbye then")
        break
    elif choice == 1:
        name = input("Enter student name: ").strip().title()
        add_student(grades,name)
    elif choice == 2:
        name = input("Enter student name: ").strip().title()
        score_text = int(input("Enter the score: \n Note: Must be a whole number"))
        add_score(grades,name,score_text)
    elif choice == 3:
        show_report(grades)