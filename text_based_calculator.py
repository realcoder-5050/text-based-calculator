import random
import time

MIN_OPERAND = 2
MAX_OPERAND = 10
OPERANDS = ["+", "-", "*"]
TOTAL_PROBLEMS = 10

def generate_problem():
    left = random.randint(MIN_OPERAND, MAX_OPERAND)
    right = random.randint(MIN_OPERAND, MAX_OPERAND)
    operators = random.choice(OPERANDS)


    expr = str(left) + " " + operators + " " + str(right)
    answer = eval(expr)
    return expr, answer
input("Press enter to start ")
start_time = time.time()

wrong = 0
for i in range(TOTAL_PROBLEMS):
    expr, answer = generate_problem()
    while True:
        guess = input ("Problem #"  + str(i + 1) + ": " + expr + " = ")
        if guess == str(answer):
            break
        wrong += 1
end_time = time.time()
total_time = end_time - start_time

print("You were able to answer in record time,,,,")
print(f"You finished in {total_time:.2f} seconds")
print("Nice work!")





