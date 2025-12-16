def main():
    print("Welcome to the MBTI Personality Test!")

if __name__ == "__main__":
    main()
    
    import csv

def load_dataset(filepath):
    with open(filepath, newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        return list(reader)

def main():
    print("Welcome to the MBTI Personality Test!")

    data = load_dataset("../data/mbti_1.csv")
    print("Dataset loaded!")
    print("Number of records:", len(data))
    print("Sample entry:", data[0])

if __name__ == "__main__":
    main()