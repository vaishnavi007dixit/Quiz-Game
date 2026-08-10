import random
import json
import time

def load_questions(): #function define
    with open('ques.json', 'r') as file:
        return json.load(file)["questions"]

def get_random_question(questions,num_questions):
    if num_questions > len(questions):
        num_questions = len(questions)
    return random.sample(questions, num_questions)

def ask_questions(questions):
    print(questions["question"])
    for i, option in enumerate(questions["options"]): #enumerate(...) walks through that list and gives you both the index and the value at each step, instead of just the value
        print(str(i+1) + ".", option)

    number = int(input("Select the correct number: "))
    if number < 1 or number > len(questions["options"]):
        print("Invalid choice, defaulting to wrong answer.")
        return False

    correct= questions["options"][number-1]== questions["answer"]# question["options"][3] → "Saturn" 
    return correct 




questions = load_questions()#funtion call
total_questions = int(input("Enter the number of questions: "))
random_questions = get_random_question(questions, total_questions) #function call
start_time = time.time()


score = 0   
for q in random_questions:
    if ask_questions(q):
        print("Correct!\n")
        score += 1  
    else:
        print(f"Wrong. The correct answer was: {q['answer']}\n")

completed_time = time.time() - start_time
print("Total Questions:", total_questions)
print(f"You scored {score}/{len(random_questions)}")
print("Time:", round(completed_time, 2), "seconds")