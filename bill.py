import random
def add_list(p_list):
    total = int(input("How many people are participating?"))
    for i in range(1,total+1):
        p_list.append(input("Participant name : "))
    return p_list
print("Welcome to the Bill Roulette, where the appointed person will pay the bill!")
names = []
add_list(names)
chosen = random.choice(names)
print(f"{chosen} is going to pay for the meal today!")
