import csv

people = [
    ["name", "age", "city", "hobby"],
    ["Alexey", 16, "Russia", "Football"],
    ["Maksat", 17, "Kazakhstan", "MMA"],
    ["Maksatbek", 15, "Moscva", "Video games"],
    ["Rysbay", 19, "Kyrgyzstan", "Volleyball"],
    ["Sezim", 18, "Japan", "Volleyball"],
    ["Ayim", 22, "Egypt", "Reading books"],
    ["Dastan", 25, "India", "Running"],
    ["Egor", 16, "Mongolia", "Walking"],
    ["Bainazar", 29, "USA", "Wrestling"],
    ["Ainazik", 13, "France", "Listening to music"],
    ["Amina", 24, "Italy", "Cooking"],
    ["Timur", 20, "Germany", "Basketball"],
    ["Sofia", 14, "Spain", "Painting"],
    ["Ivan", 28, "Canada", "Swimming"],
    ["Lina", 12, "China", "Dancing"],
    ["Omar", 18, "Brazil", "Surfing"],
    ["Karina", 21, "Turkey", "Photography"],
    ["Adilet", 17, "Uzbekistan", "Cycling"],
    ["Nurlan", 26, "Australia", "Fishing"]
]



with open("people.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerows(people)

with open("people.txt", "w", encoding="utf-8") as file:
    for person in people:
        file.write(", ".join(map(str, person)) + "\n")

    input = int(input("Сколько вам лет? "))

if input >= 18:
    print("\n Старше 18 лет или есть 18 лет и их города:")
    for name, age, city, hobby in people[1:]:
        if age >= 18:
            print(f"{name},  {city}")
else:
    print("\n приходите когда будет  18 лет:")
    for name, age, city, hobby in people[1:]:
        if age < 18:
            print(name)