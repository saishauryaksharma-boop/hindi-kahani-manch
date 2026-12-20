# Story Analyzer - Hindi Kahani Manch (Part 1)

title = input("Kahani ka naam: ")
author = input("Lekhak ka naam: ")
story = input("Apni kahani likhiye: ")

words = story.split()
word_count = len(words)
reading_time = word_count / 200

print("\n----- Kahani Report -----")
print("Naam:", title)
print("Lekhak:", author)
print("Shabd (words):", word_count)
print("Padhne ka samay:", round(reading_time, 2), "minute")

if word_count < 50:
    print("Yeh ek laghu katha hai!")
else:
    print("Yeh ek lambi kahani hai!")