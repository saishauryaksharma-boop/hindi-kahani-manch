# Hindi Kahani Manch - Part 3: Menu App

while True:
    print("\n📚 HINDI KAHANI MANCH 📚")
    print("1. Nayi kahani likho")
    print("2. Sabhi kahaniyan padho")
    print("3. Exit")

    choice = input("Apna option chuniye (1/2/3): ")

    if choice == "1":
        title = input("Kahani ka naam: ")
        author = input("Lekhak ka naam: ")
        story = input("Apni kahani likhiye: ")
        word_count = len(story.split())

        with open("kahaniyan.txt", "a", encoding="utf-8") as file:
            file.write("Naam: " + title + "\n")
            file.write("Lekhak: " + author + "\n")
            file.write("Shabd: " + str(word_count) + "\n")
            file.write("Kahani: " + story + "\n")
            file.write("--------------------\n")

        print("✅ Kahani save ho gayi!")

    elif choice == "2":
        print("\n📖 Sabhi Kahaniyan:\n")
        with open("kahaniyan.txt", "r", encoding="utf-8") as file:
            print(file.read())

    elif choice == "3":
        print("Dhanyavaad! Phir milenge 🙏")
        break

    else:
        print("❌ Galat option! 1, 2 ya 3 chuniye.")