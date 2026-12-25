
from studybuddy.chains import make_quiz


def run_quiz(topic):

    quiz = make_quiz(topic)
    score = 0

    print("\n==============================")
    print("       STUDYBUDDY QUIZ")
    print("==============================")
    print("Topic:", quiz.topic)

    for number, question in enumerate(
        quiz.questions, start=1
    ):

        print(f"\nQuestion {number}:")
        print(question.question)

        for index, option in enumerate(
            question.options, start=1
        ):
            print(f"{index}. {option}")

        while True:
            try:
                answer = int(input("Enter your answer (1-4): "))

                if 1 <= answer <= 4:
                    break

                print("Enter a number between 1 and 4.")

            except ValueError:
                print("Please enter a valid number.")

        selected_index = answer - 1

        if selected_index == question.correct_index:
            print("Correct answer!")
            score += 1

        else:
            print("Wrong answer!")
            print(
                "Correct answer:",
                question.options[question.correct_index]
            )

    print("\n==============================")
    print("         QUIZ RESULT")
    print("==============================")

    print(f"Your Score: {score}/3")

    percentage = (score / 3) * 100

    print(f"Percentage: {percentage:.2f}%")

    print("==============================")


if __name__ == "__main__":

    topic = input("Enter your quiz topic: ")

    run_quiz(topic)
