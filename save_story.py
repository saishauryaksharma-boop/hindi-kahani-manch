# Hindi Kahani Manch - Part 2: Saving stories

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

print("✅ Aapki kahani save ho gayi!")