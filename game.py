import random
import pandas as pd

df = pd.read_csv("data/netflix_titles.csv")
df = df.dropna(subset=["title", "description", "release_year", "listed_in"])

def make_question():
    answer = df.sample(1).iloc[0]
    wrong = df[df.title != answer.title].sample(3).title.tolist()
    options = wrong + [answer.title]
    random.shuffle(options)
    return answer, options

def play(rounds=5):
    score = 0
    for i in range(1, rounds + 1):
        answer, options = make_question()
        print(f"\nRound {i}/{rounds}")
        print(f"Type: {answer.type} | Year: {answer.release_year} | Genre: {answer.listed_in}")
        print(f"Plot: {answer.description}\n")
        for n, opt in enumerate(options, 1):
            print(f"  {n}. {opt}")

        choice = input("Your answer (1-4): ").strip()
        if choice in {"1", "2", "3", "4"} and options[int(choice) - 1] == answer.title:
            print("Correct!")
            score += 1
        else:
            print(f"Wrong. It was: {answer.title}")

    print(f"\nFinal score: {score}/{rounds}")

if __name__ == "__main__":
    play()