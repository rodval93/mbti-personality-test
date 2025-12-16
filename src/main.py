import csv

def get_mbti_description(mbti_type):
    descriptions = {
        "INTJ": "Strategic, logical, and independent thinkers.",
        "INTP": "Curious, analytical, and abstract thinkers.",
        "ENTJ": "Confident leaders who value efficiency.",
        "ENTP": "Energetic innovators who love new ideas.",
        "INFJ": "Insightful, idealistic, and principled.",
        "INFP": "Thoughtful, empathetic, and values-driven.",
        "ENFJ": "Charismatic, supportive, and organized.",
        "ENFP": "Enthusiastic, creative, and people-focused.",
    }
    return descriptions.get(mbti_type, "A unique and complex personality type.")



def calculate_mbti(scores):
    mbti = ""
    mbti += "E" if scores["E"] >= scores["I"] else "I"
    mbti += "S" if scores["S"] >= scores["N"] else "N"
    mbti += "T" if scores["T"] >= scores["F"] else "F"
    mbti += "J" if scores["J"] >= scores["P"] else "P"
    return mbti


def get_questions():
    return [
        {
            "question": "At a party, you usually:",
            "a": ("Talk to many people", "E"),
            "b": ("Talk to a few close friends", "I")
        },
        {
            "question": "You prefer information that is:",
            "a": ("Concrete and factual", "S"),
            "b": ("Abstract and imaginative", "N")
        },
        {
            "question": "When making decisions, you rely more on:",
            "a": ("Logic", "T"),
            "b": ("Feelings", "F")
        },
        {
            "question": "Your work style is more:",
            "a": ("Planned and organized", "J"),
            "b": ("Flexible and spontaneous", "P")
        }
    ]


def load_dataset(filepath):
    with open(filepath, newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        return list(reader)


def initialize_scores():
    return {
        "E": 0, "I": 0,
        "S": 0, "N": 0,
        "T": 0, "F": 0,
        "J": 0, "P": 0
    }


def main():
    print("Welcome to the MBTI Personality Test!\n")

    scores = initialize_scores()
    questions = get_questions()

    for q in questions:
        print(q["question"])
        print("A)", q["a"][0])
        print("B)", q["b"][0])

        choice = input("Choose A or B: ").strip().upper()

        if choice == "A":
            scores[q["a"][1]] += 1
        elif choice == "B":
            scores[q["b"][1]] += 1
        else:
            print("Invalid choice, skipping question.")

        print()

    print("Final scores:", scores)
    
    mbti_type = calculate_mbti(scores)
    print("Your MBTI personality type is:", mbti_type)
    description = get_mbti_description(mbti_type)
    print(description)


if __name__ == "__main__":
    main()