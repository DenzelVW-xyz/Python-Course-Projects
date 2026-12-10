marks = {
    subject: int(input(f"What is your mark for {subject}: "))
    for subject in ("Maths", "English", "Maltese")
}
average_mark = int(sum(mark for mark in marks.values()) / len(marks))

if average_mark >= 0 and average_mark <= 50:
    print("You need to study more")
elif average_mark >= 50 and average_mark <= 65:
    print("Good work but you need to work harder")
elif average_mark >= 66 and average_mark <= 79:
    print("Good work")
elif average_mark >= 80 and average_mark <= 100:
    print("Excellent")
else:
    print("Invalid mark, make sure you correctly input the marks from 0-100")
