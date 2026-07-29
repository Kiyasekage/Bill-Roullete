import random
print("Welcome to the Bill Roulette, where the appointed person will pay the bill!")
names = []
total = int(input("How many people are participating?"))
for i in range(1,total+1):
    names.append(input("Participant name : "))
chosen = random.choice(names)
print(f"{chosen} is going to pay for the meal today!")
