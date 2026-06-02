import random


class Question:
    def __init__(self, prompt, answers, difficulty, theme):
        self.prompt = prompt
        self.answers = answers
        self.difficulty = difficulty
        self.theme = theme


BRANCHES = {
    "1": "Puzzle branch - solve a fun riddle",
    "2": "Challenge branch - try a more thoughtful question",
    "3": "Bonus branch - answer a ranked wellness question",
    "4": "Nutrition branch - pick a healthy food choice",
    "5": "Fitness branch - choose a strength or recovery habit",
    "6": "Category branch - choose a topic category",
}

BRANCH_CATEGORY_MAP = {
    "1": ["Puzzle"],
    "2": ["Hydration", "Wellness"],
    "3": ["Wellness", "Fitness"],
    "4": ["Nutrition"],
    "5": ["Fitness"],
}

CATEGORIES = {
    "Puzzle": "Fun riddles and wordplay",
    "Hydration": "Drink and hydration questions",
    "Nutrition": "Food, fibre, and protein questions",
    "Fitness": "Strength, recovery, and training questions",
    "Wellness": "Healthy habits and balanced routines",
    "Recovery": "Post-workout recovery and nutrition",
}

QUESTIONS = {
    "easy": [
        Question(
            "What 3-letter word becomes shorter when you add two letters to it?",
            ["short"],
            "Easy",
            "Puzzle",
        ),
        Question(
            "What do you drink more of in summer but never finish?",
            ["water", "water bottle", "glass of water"],
            "Easy",
            "Hydration",
        ),
        Question(
            "What food is high in both fibre and protein, often eaten as a bowl breakfast or snack?",
            ["oats", "quinoa", "chia seeds", "overnight oats"],
            "Easy",
            "Nutrition",
        ),
        Question(
            "Which healthy snack is great to pair with walking for energy and recovery?",
            ["fruit", "banana", "apple", "berries"],
            "Easy",
            "Wellness",
        ),
        Question(
            "What protein-rich snack helps after weight lifting and supports muscle repair?",
            ["Greek yogurt", "nuts", "protein shake", "cottage cheese"],
            "Easy",
            "Fitness",
        ),
    ],
    "medium": [
        Question(
            "Which habit supports both walking and overall recovery when you lift weights?",
            ["hydration", "drinking water", "stretching", "rest"],
            "Medium",
            "Fitness",
        ),
        Question(
            "What food is both high in fibre and protein and makes a satisfying meal bowl?",
            ["quinoa", "lentils", "oats", "bean bowl"],
            "Medium",
            "Nutrition",
        ),
        Question(
            "What drink is best after a long walk to restore hydration?",
            ["water", "electrolyte drink", "sports drink"],
            "Medium",
            "Hydration",
        ),
        Question(
            "Which wellness habit pairs well with weight lifting to improve endurance?",
            ["walking", "cardio", "light jogging", "hiking"],
            "Medium",
            "Wellness",
        ),
        Question(
            "What balanced meal includes protein, fibre, and greens for recovery?",
            ["salad", "lentil salad", "chicken salad", "quinoa salad"],
            "Medium",
            "Nutrition",
        ),
    ],
    "hard": [
        Question(
            "Name a drink that helps hydration and is often recommended before and after weight lifting.",
            ["water", "electrolyte drink", "sports drink"],
            "Hard",
            "Fitness",
        ),
        Question(
            "If you want both fibre and protein from one meal, which bowl is a top choice?",
            ["lentil bowl", "quinoa bowl", "protein bowl", "oat bowl"],
            "Hard",
            "Nutrition",
        ),
        Question(
            "What advanced wellness habit combines nutrition, fitness, and recovery?",
            ["meal planning", "balanced diet", "healthy routine"],
            "Hard",
            "Wellness",
        ),
        Question(
            "What is the top food to eat after a weight lifting session for muscle repair?",
            ["chicken", "salmon", "protein shake", "Greek yogurt"],
            "Hard",
            "Recovery",
        ),
        Question(
            "Which habit boosts both strength and endurance when done regularly?",
            ["weight lifting", "walking", "strength training", "fitness training"],
            "Hard",
            "Fitness",
        ),
    ],
}


def get_rank(score):
    if score >= 95:
        return "S"
    if score >= 90:
        return "A"
    if score >= 80:
        return "B"
    if score >= 70:
        return "C"
    if score >= 60:
        return "D"
    if score >= 50:
        return "E"
    return "F"


def pick_question(branch, level, category=None):
    if branch == "6" and category:
        matches = [q for q in QUESTIONS[level] if q.theme.lower() == category.lower()]
        if matches:
            return random.choice(matches)

    categories = BRANCH_CATEGORY_MAP.get(branch)
    if categories:
        matches = [q for q in QUESTIONS[level] if q.theme in categories]
        if matches:
            return random.choice(matches)

    index = int(branch) - 1
    if 0 <= index < len(QUESTIONS[level]):
        return QUESTIONS[level][index]
    return QUESTIONS[level][0]


def ask_question(question):
    print(f"\nTheme: {question.theme} | Difficulty: {question.difficulty}")
    print(question.prompt)
    answer = input("Your answer: ").strip().lower()
    if any(answer == valid.lower() for valid in question.answers):
        print("Correct! Great job.")
        return 100

    if any(valid.lower() in answer or answer in valid.lower() for valid in question.answers):
        print("Close! You’re on the right track.")
        return 85

    print("Not quite. Try the next one!")
    return 50


def print_history(history):
    if not history:
        return

    print("\nGame history summary:")
    for idx, entry in enumerate(history, start=1):
        print(
            f"{idx}. Level={entry['level']} | Branch={entry['branch']} | Category={entry['category']} | Score={entry['score']} | Rank={entry['rank']}"
        )


def main():
    print("Welcome to the levels and ranking game!")
    print("Default level is Easy, but you can switch if you want.")

    history = []
    while True:
        level = input("Pick a level (easy, medium, hard) [easy]: ").strip().lower() or "easy"
        if level not in QUESTIONS:
            print("Unknown level, using easy.")
            level = "easy"

        print("\nChoose a branch:")
        for key, desc in BRANCHES.items():
            print(f"{key}. {desc}")
        branch = input("Enter 1, 2, 3, 4, 5, or 6 [1]: ").strip() or "1"
        if branch not in BRANCHES:
            print("Invalid branch, using Puzzle branch.")
            branch = "1"

        category = None
        if branch == "6":
            categories = list(CATEGORIES.keys())
            print("\nChoose a category:")
            for i, cat in enumerate(categories, start=1):
                print(f"{i}. {cat} - {CATEGORIES[cat]}")
            choice = input(f"Enter 1-{len(categories)} [1]: ").strip() or "1"
            if choice.isdigit() and 1 <= int(choice) <= len(categories):
                category = categories[int(choice) - 1]
            else:
                print("Invalid category, using Puzzle.")
                category = categories[0]

        question = pick_question(branch, level, category)
        score = ask_question(question)
        rank = get_rank(score)
        history.append(
            {
                "level": level,
                "branch": BRANCHES[branch],
                "category": category or "N/A",
                "score": score,
                "rank": rank,
            }
        )

        print(f"\nScore: {score} | Rank: {rank}")
        again = input("Play again? (y/n) [y]: ").strip().lower() or "y"
        if again not in {"y", "yes"}:
            break

    print_history(history)
    print("Thanks for playing! Keep the healthy habits going.")


if __name__ == "__main__":
    main()
