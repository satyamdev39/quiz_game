import json

def load_questions():
    with open("questions.json", "r") as file:
        return json.load(file)


def start_quiz(questions):
    score = 0

    for index, q in enumerate(questions, start=1):
        print(f"\n{index}. {q['question']}")

        for key, value in q["options"].items():
            print(f"{key}. {value}")

        user_answer = input("Your answer (a/b/c/d): ").lower()

        if user_answer == q["answer"]:
            print("✅ Correct!")
            score += 1
        else:
            print("❌ Wrong!")
            print("Correct answer:", q["answer"])

    return score


questions = load_questions()

print("🎯 Welcome to Quiz Game")

score = start_quiz(questions)

print("\nQuiz Finished!")
print(f"Your Score: {score}/{len(questions)}")