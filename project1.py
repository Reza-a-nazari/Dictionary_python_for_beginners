

def show_menu():
    print("╔═══════════════════════╗")
    print("║       MAIN MENU       ║")
    print("╠═══════════════════════╣")
    print("║ 1. Add Student        ║")
    print("║ 2. Remove Student     ║")
    print("║ 3. Search Student     ║")
    print("║ 4. Show All           ║")
    print("║ 5. Average Score      ║")
    print("║ 6. Exit               ║")
    print("╚═══════════════════════╝")
def make_split(data):
    name, age, score = data.split(",")
    return name, int(age), float(score)
student ={}
while True:
    show_menu()
    inp = int(input())

    if inp == 1:
        go_loop = True
        
        while go_loop:
            print("ADD student with format: Name,Age,Score")
            inp_add = input()
            name, age, score = make_split(inp_add)
            student[name] = {
                "age": age,
                "score": score
                }
            print("Do you want Continue? y/n") 
            inp_ask = input() 
            if inp_ask !="y":
                go_loop = False

    elif inp == 2:
        print("Enter the name of Student (REMOVE)")
        input_name = input()
        student.pop(input_name)
    
    elif inp == 3:
        print("Enter the name of Student (SEARCH)")
        input_name = input()
        print(student[input_name])

    elif inp == 4:
        print(student)
    
    elif inp == 5:
        sum = 0
        for person in student :
            sum +=student[person]["score"]
        print(sum/len(student))

    elif inp == 6:
        break
    else :
        print("Choose Between 1-6")
