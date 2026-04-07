import random
import time

# Quiz questions
questions = [
    {
        "question": "What is python?",
        "options": ["A)A text editor", "B)A type of snake", "C)A programming language", "D)An operating system"],
        "answer": "C"
    },
    {
        "question": "What is 3 * 3?",
        "options": ["A) 6", "B) 9", "C) 3", "D) 12"],
        "answer": "B"
    },
    {
        "question": "Which language is used for web apps?",
        "options": ["A) Python", "B) JavaScript", "C) HTML", "D) All of the above"],
        "answer": "D"
    }
]

random.shuffle(questions)
score = 0
wrong = []

# Start timer
start_time = time.time()

# Main quiz loop
for i, q in enumerate(questions):
    print(f"Question {i+1}: {q['question']}")
    for opt in q["options"]:
        print(opt)

    ans = input("Your answer (A/B/C/D): ").strip().upper()
    while ans not in ["A", "B", "C", "D"]:
        ans = input("Please enter A,B,C,D: ").strip().upper()

    if ans == q["answer"]:
        print("Correct!")
        score += 1
    else:
        print(f"Wrong! Correct answer: {q['answer']}")
        wrong.append(q)

# End timer
end_time = time.time()
total_time = round(end_time - start_time, 2)

# Show the score and time taken to complete the quiz
print(f"Your score: {score}/{len(questions)}")
print(f"Time taken: {total_time} seconds")

# Giving a possibility to retry wrong answers
if wrong:
    try_again = input("Would you like to retry the questions that you got wrong? (yes/no): ").strip().lower()
    if try_again == "yes":
        retry_score = 0
        for q in wrong:
            print(f"Retry: {q['question']}")
            for opt in q["options"]:
                print(opt)

            ans = input("Your answer (A/B/C/D): ").strip().upper()
            while ans not in ["A", "B", "C", "D"]:
                ans = input("Please enter A, B, C, or D: ").strip().upper()

            if ans == q["answer"]:
                print("Correct this time!")
                retry_score += 1
            else:
                print(f"Still wrong. Correct answer: {q['answer']}")

        print(f"You have scored {retry_score} out of {len(wrong)} correct in the retry.")
