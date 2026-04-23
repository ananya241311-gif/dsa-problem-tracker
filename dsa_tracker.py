# dsa_tracker.py

problems = []

def add_problem():
    name = input("Enter problem name: ")
    topic = input("Enter topic (DP/Array/Graph/etc): ")
    difficulty = input("Enter difficulty (Easy/Medium/Hard): ")

    problem = {
        "name": name,
        "topic": topic,
        "difficulty": difficulty
    }

    problems.append(problem)
    print("Problem added successfully!\n")


def show_all_problems():
    if not problems:
        print("No problems added yet.\n")
        return

    for i, p in enumerate(problems, 1):
        print(f"{i}. {p['name']} | {p['topic']} | {p['difficulty']}")
    print()


def show_stats():
    topic_count = {}

    for p in problems:
        topic = p["topic"]
        topic_count[topic] = topic_count.get(topic, 0) + 1

    print("Problem Count by Topic:")
    for topic, count in topic_count.items():
        print(f"{topic}: {count}")
    print()


def main():
    while True:
        print("1. Add Problem")
        print("2. Show All Problems")
        print("3. Show Stats")
        print("4. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            add_problem()
        elif choice == "2":
            show_all_problems()
        elif choice == "3":
            show_stats()
        elif choice == "4":
            break
        else:
            print("Invalid choice\n")


if __name__ == "__main__":
    main()