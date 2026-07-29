import random
def add_list(p_list):
    total = int(input("How many people are participating? "))
    name = ""
    for i in range(1,total+1):
        named = input("Participant name : ")
        if name==named:
            continue
        else:
            name = named
            p_list.append(name)
    return p_list
print("Welcome to the Bill Roulette, where the appointed person will pay the bill!")
print("Rules :\n1. names must be unique\n2. If identical, use complete names\n3. Names that are identical will be counted as one!")
names = []
add_list(names)
print(names)
chosen = random.choice(names)
print(f"{chosen} is going to pay for the meal today!")
