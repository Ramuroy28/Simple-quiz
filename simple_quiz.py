

def welcome_message():
    print(" Welcome to the Python Quiz Game!")
    print("You’ll get 1 point for each correct answer.\n")


def get_questions():
   
    return [
        {
            "question": "What is the capital of India?",
            "options": ["A. Mumbai", "B. New Delhi", "C. Kolkata", "D. Chennai"],
            "answer": "B"
        },
        {
            "question": "Which language is used for web development?",
            "options": ["A. Python", "B. HTML", "C. C++", "D. Java"],
            "answer": "B"
        },
        {
            "question": "What is 5 + 7?",
            "options": ["A. 10", "B. 11", "C. 12", "D. 13"],
            "answer": "C"
        },
        {
            "question": "Who developed Python?",
            "options": ["A. Elon Musk", "B. Dennis Ritchie", "C. Guido van Rossum", "D. Mark Zuckerberg"],
            "answer": "C"
        },
        {
            "question": "Which one is a loop in Python?",
            "options": ["A. repeat", "B. for", "C. iterate", "D. loop"],
            "answer": "B"
        }
    ]


def ask_question(q):
    print(f"\n{q['question']}")
    for opt in q["options"]:
        print(opt)
    answer = input("Your answer (A/B/C/D): ").upper()
    if answer == q["answer"]:
        print("✅ Correct!")
        return True
    else:
        print(f"❌ Wrong! Correct answer is {q['answer']}")
        return False


def run_quiz():
    
    questions = get_questions()
    score = 0

    for q in questions:
        if ask_question(q):
            score += 1

    print("\n🎉 Quiz Completed! 🎉")
    print(f"Your final score: {score}/{len(questions)}")

    if score == len(questions):
        print("🏆 Excellent! You’re a quiz master!")
    elif score >= 3:
        print("👍 Good job! Keep learning.")
    else:
        print("💪 Keep practicing to improve.")


def main():
    welcome_message()
    run_quiz()
if __name__=="__main__":
    main()

