
names = []
marks = []

for i in range(10):
    name = input("Enter student name: ")
    mark = float(input("Enter student marks: "))

    names.append(name)
    marks.append(mark)

average = sum(marks) / len(marks)

top_index = marks.index(max(marks))
low_index = marks.index(min(marks))

above_average = 0

for mark in marks:
    if mark > average:
        above_average += 1

print("\n----- STUDENT RESULTS -----")
print("Topper:", names[top_index], "-", marks[top_index])
print("Lowest Scorer:", names[low_index], "-", marks[low_index])
print("Class Average:", average)
print("Students Above Average:", above_average)
