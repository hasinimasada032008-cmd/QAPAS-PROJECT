import csv
import random

QUESTION_FILE = "questions.csv"
RESULT_FILE = "results.csv"

# -----------------------------
# MODULE 1: QUIZ CREATION
# -----------------------------
def create_quiz():
    print("\n--- Create Quiz ---")
    n = int(input("Enter number of questions: "))

    with open(QUESTION_FILE, "a", newline="") as file:
        writer = csv.writer(file)

        for i in range(n):
            question = input("Enter Question: ")
            option1 = input("Option A: ")
            option2 = input("Option B: ")
            option3 = input("Option C: ")
            option4 = input("Option D: ")
            answer = input("Correct Answer (A/B/C/D): ")

            writer.writerow([question, option1, option2, option3, option4, answer])

    print("Quiz created successfully!")


# -----------------------------
# MODULE 2: QUIZ CONDUCTION
# -----------------------------
def conduct_quiz():
    questions = []

    with open(QUESTION_FILE, "r") as file:
        reader = csv.reader(file)
        questions = list(reader)

    score = 0
    random.shuffle(questions)

    print("\n--- Quiz Started ---")

    for i, q in enumerate(questions):
        print(f"\nQ{i+1}: {q[0]}")
        print("A.", q[1])
        print("B.", q[2])
        print("C.", q[3])
        print("D.", q[4])

        ans = input("Your Answer: ").upper()

        if ans == q[5]:
            score += 1

    print("\nQuiz Completed!")
    print("Your Score:", score)

    save_result(score)


# -----------------------------
# MODULE 3: SAVE RESULT
# -----------------------------
def save_result(score):
    name = input("Enter Student Name: ")

    with open(RESULT_FILE, "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([name, score])

    print("Result saved successfully!")


# -----------------------------
# MODULE 4: VIEW RESULTS
# -----------------------------
def view_results():
    print("\n--- Results ---")

    with open(RESULT_FILE, "r") as file:
        reader = csv.reader(file)

        for row in reader:
            print("Name:", row[0], "| Score:", row[1])


# -----------------------------
# MODULE 5: ANALYTICS
# -----------------------------
def analytics():
    scores = []

    with open(RESULT_FILE, "r") as file:
        reader = csv.reader(file)

        for row in reader:
            scores.append(int(row[1]))

    if len(scores) == 0:
        print("No data available!")
        return

    avg = sum(scores) / len(scores)
    print("\n--- Analytics ---")
    print("Total Students:", len(scores))
    print("Average Score:", avg)
    print("Highest Score:", max(scores))
    print("Lowest Score:", min(scores))


# -----------------------------
# MAIN MENU
# -----------------------------
def main():
    while True:
        print("\n===== QUIZ SYSTEM =====")
        print("1. Create Quiz")
        print("2. Take Quiz")
        print("3. View Results")
        print("4. Analytics")
        print("5. Exit")

        choice = input("Enter choice: ")

        if choice == '1':
            create_quiz()
        elif choice == '2':
            conduct_quiz()
        elif choice == '3':
            view_results()
        elif choice == '4':
            analytics()
        elif choice == '5':
            print("Thank you!")
            break
        else:
            print("Invalid choice!")

# Run Program
main()