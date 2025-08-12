import random

# Car quiz questions and answers
questions = [
{"question": "What year was the first car invented?", "answer": "1886"},
{"question": "What company makes the Mustang?", "answer": "Ford"},
{"question": "Are electric cars older than gas-powered cars? (yes/no)", "answer": "yes"},
{"question": "What is the world’s best-selling car?", "answer": "Toyota Corolla"}
]

score = 0

print("Welcome to the Car Quiz!")

# Ask each question
for q in questions:
    user = input(q["question"] + " ")
    if user.strip().lower() == q["answer"].lower():
        print("Correct!")
        score += 1
    else:
        print("Wrong. The answer was:", q["answer"])

print(f"\nYour score: {score}/{len(questions)}")

# Bonus: Let user add favorite model to their "garage"
garage = []
add_cars = input("Do you want to add favorite car models to your garage? (yes/no) ")
while add_cars.strip().lower() == "yes":
    car = input("Enter a car model to add: ")
    garage.append(car)
    add_cars = input("Add another? (yes/no) ")

print("\nYour Garage:", garage)

# Surprise car fact
car_facts = [
"Some cars today have over 30,000 parts.",
"The fastest street-legal car can go over 300mph.",
"License plates were first used in France in 1893."
]
print("Fun Car Fact:", random.choice(car_facts))
