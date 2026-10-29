def calculate_total(quiz1, quiz2, quiz3):
    total = quiz1 + quiz2 + quiz3
    return total
def calculate_average(total):
    average = total/3
    return average

def calculate_percentage(total, perfect_score):
    percentage = (total/perfect_score) * 100
    return percentage

print ("===== PSHS SCHOLAR GRADE CALCULATOR =====")

name = input ("Enter student name: ")

for i in range(1):
        quiz1 = int(input("Enter quiz 1: "))
        quiz2 = int(input("Enter quiz 2: "))
        quiz3 = int(input("Enter quiz 3: "))

perfect_score = 60
total = calculate_total(quiz1, quiz2, quiz3)
average = calculate_average(total)
percentage = calculate_percentage(total, perfect_score)

print ("========== STUDENT REPORT ==========")
print (f"Student name: {name}")
print (f"Total Score: {total} out of 60")
print (f"Average Score: {average:.2f}")
print (f"Percentage Score: {percentage:.2f}%")

answer = input ("Do you want to continue? (Y/N): ")

while answer == "Y":
    name = input ("Enter student name: ")

    for i in range(1):
        quiz1 = int(input("Enter quiz 1: "))
        quiz2 = int(input("Enter quiz 2: "))
        quiz3 = int(input("Enter quiz 3: "))

    perfect_score = 60
    total = calculate_total(quiz1, quiz2, quiz3)
    average = calculate_average(total)
    percentage = calculate_percentage(total, perfect_score)

    print ("========== STUDENT REPORT ==========")
    print (f"Student name: {name}")
    print (f"Total Score: {total} out of 60")
    print (f"Average Score: {average:.2f}")
    print (f"Percentage Score: {percentage:.2f}%")

    answer = input ("Do you want to continue? (Y/N): ")


