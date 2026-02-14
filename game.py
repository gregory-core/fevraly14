import random
import time

questions = [
    {
        "question": "Что лучше всего подарить на День святого Валентина?",
        "options": ["1. Букет цветов", "2. Плюшевого медведя", "3. Сертификат в магазин техники", "4. Романтический ужин"],
        "correct": 4,
        "love_points": 20
    },
    {
        "question": "Какое место самое романтичное для свидания?",
        "options": ["1. Крыша небоскреба", "2. Шумный торговый центр", "3. Тихий парк у озера", "4. Кинотеатр"],
        "correct": 3,
        "love_points": 20
    },
    {
        "question": "Какой фильм лучше всего подойдет для просмотра вдвоем 14 февраля?",
        "options": ["1. Ужасы", "2. Романтическая комедия", "3. Боевик", "4. Документальный"],
        "correct": 2,
        "love_points": 20
    },
    {
        "question": "Закончи фразу: 'С любовью и по-русски...'",
        "options": ["1. ...не шутят", "2. ...пропадешь", "3. ...это надолго", "4. ...в космос"],
        "correct": 2,
        "love_points": 30
    }
]

def ask_question(q_data):
    print(f"\n❤️  {q_data['question']}")
    for option in q_data["options"]:
        print(option)

    while True:
        try:
            answer = int(input("Ваш выбор (введите номер): "))
            if 1 <= answer <= 4:
                if answer == q_data["correct"]:
                    print("💖 Прекрасный выбор! Это добавляет романтики.")
                    return q_data["love_points"]
                else:
                    print("💔 Хм... Возможно, стоит быть романтичнее.")
                    return 0
            else:
                print("Пожалуйста, введите число от 1 до 4.")
        except ValueError:
            print("Это не число. Попробуйте снова.")

def main():
    print("=" * 40)
    print("   💘 Добро пожаловать в Love Byte! 💘")
    print("=" * 40)
    name = input("Как зовут твою половинку? ")

    total_love = 0
    max_love = 0
    for q in questions:
        max_love += q["love_points"]

    random.shuffle(questions)

    for i, q in enumerate(questions, 1):
        print(f"\n--- Вопрос {i} из {len(questions)} ---")
        total_love += ask_question(q)
        time.sleep(1)

    print("\n" + "=" * 40)
    print("💌 Подсчет сердечек... 💌")
    time.sleep(2)

    love_percent = (total_love / max_love) * 100

    if love_percent >= 80:
        print(f"\n🌟 {name.upper()} В ПОЛНОМ ВОСТОРГЕ! 🌟")
        print("Вы набрали", total_love, "очков любви. Это судьба!")
    elif love_percent >= 50:
        print(f"\n💕 У вас с {name} все только начинается! 💕")
        print("Вы набрали", total_love, "очков любви. Есть куда расти, но искра уже есть!")
    else:
        print(f"\n💔 {name} говорит, что вы просто друзья... 💔")
        print("Вы набрали всего", total_love, "очков любви. Может, стоит сходить на курсы романтиков?")

    print("\nСпасибо за игру! ❤️")

if __name__ == "__main__":
    main()