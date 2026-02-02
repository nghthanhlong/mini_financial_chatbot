import csv

categories=[]
questions=[]
answers=[]

with open("financial_data.csv", newline="", encoding="utf-8-sig") as file:
    reader = csv.DictReader(file)
    for row in reader:
        categories.append(row["Category"])
        questions.append(row["Question"])
        answers.append(row["Answer"])

print("Loaded", len(questions))
