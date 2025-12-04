def add_grade(name, mark):
    with open("grades.txt", "a") as file:
        file.write(f"{name},{mark}\n")

def read_grades():
    with open("grades.txt", "r") as file:
        data = file.readlines()
        print("All Grades:")
        for line in data:
            print(line.strip())

add_grade("Sai", 90)
read_grades()

def calculate_average():
    with open("grades.txt", "r") as file:
        lines = file.readlines()
        marks = [int(x.split(",")[1]) for x in lines]
        print("Average:", sum(marks)/len(marks))

calculate_average()
