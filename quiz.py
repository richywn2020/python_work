# My first quiz
questions = [
    'What is the capital of Lebanon?',
    'which data type is 3.14?',
    'What does len() do?',
    'Which is a list?',
    'What is 2 + 3 * 2?'
]

options = [
    'A) Beirut B) Tripoli C) Sidon D) Baalbelk',
    'A)int B) str C) float D) bool',
    'A) Adds B) returns length C) Deletes D) Prints',
    'A) (1,2) B) (1.2) C) [1,2] D) 123',
    'A) 10 B) 8 C) 12 D) 7'
]

answers = ['A', 'C','B','C','B']

score = 0

for i in range(len(questions)):
    print(f"\n{questions[i]}")
    print(options[i])
    answer = input("Your answer A or B or C or D: ").strip().upper()
    if answer == answers[i]:
        print("Answer is correct")
        score += 1
    elif answer == 'A' or 'B' or 'C' or 'D':
        print("Wrong, the correct answer is " + answers[i])
    else:
        print("invalid input - counts as wrong")
print("\nFinal score " + str(score) + "/" + str(len(questions)))

if score == 5:
    print("Perfect! A+")
elif score >= 3:
    print("Good job! B")
elif score >= 1:
    print("Keep practicing! C")
else:
    print("Try again tomorrow")

