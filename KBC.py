import random

Name = input("Enter your Name: ")

questions = [
    {
        "question": "Name the cricket Stadium located in Khyber Agency inaugurated in 2016?",
        "options": [
            "Younas Khan cricket stadium",
            "Shahid Afridi cricket stadium",
            "Gaddafi Stadium",
            "Arbab Niaz Stadium"
        ],
        "correct_answer": 1,
    },
    {
        "question": "What is the capital of Pakistan?",
        "options": ["Karachi", "Lahore", "Islamabad", "Sindh"],
        "correct_answer": 3,
    },
    {
        "question": "Which language is used for front-end development?",
        "options": ["HTML", "CSS", "Python", "Both HTML and CSS"],
        "correct_answer": 4,
    },
    {
        "question": "What is the largest mammal in the world?",
        "options": ["Blue Whale", "African Elephant", "Giraffe", "Great White Shark"],
        "correct_answer": 1,
    },
    {
        "question": "Which planet is known as the Red Planet?",
        "options": ["Venus", "Mars", "Jupiter", "Saturn"],
        "correct_answer": 2,
    },
    {
        "question": "What year did the Titanic sink?",
        "options": ["1915", "1912", "1905", "1920"],
        "correct_answer": 2,
    },
    {
        "question": "What is the smallest prime number?",
        "options": ["1", "0", "3", "2"],
        "correct_answer": 4,
    },
    {
        "question": "Who is known as the Father of Modern Physics?",
        "options": ["Albert Einstein", "Niels Bohr", "Stephen Hawking", "Isaac Newton"],
        "correct_answer": 4,
    },
    {
        "question": "Which ocean is the largest?",
        "options": ["Indian Ocean", "Arctic Ocean", "Pacific Ocean", "Atlantic Ocean"],
        "correct_answer": 3,
    },
    {
        "question": "What is the hardest natural substance on Earth?",
        "options": ["Gold", "Diamond", "Quartz", "Iron"],
        "correct_answer": 2,
    },
    {
        "question": "Which country is called the Land of the Rising Sun?",
        "options": ["Thailand", "South Korea", "Japan", "China"],
        "correct_answer": 3,
    },
    {
        "question": "In which year did World War II end?",
        "options": ["1945", "1950", "1934", "1935"],
        "correct_answer": 1,
    },
    {
        "question": "What is the capital city of Australia?",
        "options": ["Canberra", "Brisbane", "Sydney", "Melbourne"],
        "correct_answer": 1,
    },
    {
        "question": "Which is the largest planet in our solar system?",
        "options": ["Saturn", "Neptune", "Jupiter", "Earth"],
        "correct_answer": 3,
    },
    {
        "question": "What is the main language spoken in Brazil?",
        "options": ["English", "Portuguese", "French", "Spanish"],
        "correct_answer": 2,
    },
]

levels = [100, 200, 500, 900, 1500, 2000, 5000, 15000, 20000, 30000, 50000, 100000, 250000, 300000, 500000]

while True:

    print(f"\n🎯 Welcome {Name} to the Quiz Game!\n")

    random.shuffle(questions)
    rs = 0

    for i in range(len(questions)):

        print(f"\nQuestion {i+1} for Rs {levels[i]}")
        print(questions[i]["question"])
        print()

        for index, option in enumerate(questions[i]["options"], start=1):
            print(f"{index}) {option}")

        try:
            reply = int(input("Enter your answer (1-4): "))
        except:
            print("Invalid input! Game Over ❌")
            break

        correct_index = questions[i]["correct_answer"]
        correct_option = questions[i]["options"][correct_index - 1]

        if reply == correct_index:
            print("✅ Correct Answer!")
            print(f"✔ Correct Answer was: {correct_option}")
            rs = levels[i]
        else:
            print("❌ Wrong Answer!")
            print(f"✔ Correct Answer was: {correct_option}")

            # Safe Levels
            if i >= 4:
                rs = 1500
            if i >= 7:
                rs = 15000
            if i >= 10:
                rs = 50000
            if i >= 13:
                rs = 300000

            print(f"\n{Name}, You won Rs {rs}")
            print("Game Over!")
            break

    else:
        print(f"\n🏆 Congratulations {Name}! You won Rs {rs}")

    play_again = input("\nDo you want to play again? (yes/no): ").lower()
    if play_again != "yes":
        print("\nThank you for playing ❤️")
        break
