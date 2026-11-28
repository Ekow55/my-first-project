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