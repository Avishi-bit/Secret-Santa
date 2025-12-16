import random
import csv


#NAME OF THE PERSON USING THE PROGRAMME
def enter_name():
    name = input("Enter your name: ").capitalize()
    return name

#removing that person from list so they can't pick themselves
def same_check(name_given,names):
    while name_given not in names:
        print("Sorry, the name you entered is invalid")
        name_given = enter_name()

    names.remove(name_given)
    return names,name_given

#Checking if that person has already been assigned a person
def check_file(name):
    with open("secret_santa_history.csv", "r") as file:
        lines = csv.reader(file)
        for line in lines:
            if line[0] == name:
                print("You've already been assigned a person")
                print(f"Your name: {name}\nYour picked person: {line[1]}")
                return False
        return True


#If a person is getting a gift from someone else, pick another person
def new_person(name_assigned):
    with open("secret_santa_history.csv", "r") as file:
        reader = csv.reader(file)
        for row in reader:
            if row[1] == name_assigned:
                return False
    return True

#Add the data to the file
def add_to_file(name,picked_person):
    with open("secret_santa_history.csv", "a") as file:
        writer = csv.writer(file)
        writer.writerow([name, picked_person])
        print("You've been assigned a person.")
        print(f"Your name: {name}\nYour picked person: {picked_person}")

#-----------MAIN-----------------
def main():
    name = enter_name()
    names = ["Avishi", "Vansh", "Sid", "Kriet", "Divisha", "Agamya"]
    new_names,actual_name = same_check(name,names)
    if check_file(actual_name):
        picked = random.choice(new_names)
        while not new_person(picked):
            picked = random.choice(new_names)
        add_to_file(actual_name,picked)
    else:
        print("Goodbye")


#--------LETS RUN IT--------
if __name__ == "__main__":
    main()