print("==========  Jackstones Tournament Score Management System ==============")
scores = []
i = 1
while i <= 5:
    score = (int(input(f"Enter score {i}: ")))
    if 0 <= score <= 10:
        scores.append(score)
        i += 1
    else:
        print("Please enter a valid score.")

print(f"Original Population Count: {scores}")


copy1 = scores.copy()
print(" Backup Successfully Created")
print("")



while True:
    print("1. Display Score")
    print("2. Add Score")
    print("3. Insert Score")
    print("4. Remove Score")
    print("5. Remove Last Score")
    print("6. Search Score")
    print("7. Generate Statistics")
    print("8. Sort Score")
    print("9. Reverse Score")
    print("10. Clear Score")
    print("11. Restore Score")
    print("12. Exit")
    print("")

    choice = int(input("Enter your choice: "))
    print("")

    if choice == 1:
        print(f"Current Score: {scores}")
        print("")

    elif choice == 2:
        while True:
            add_score = int(input("Enter new score: "))
            if 0 <= add_score <= 10:
                scores.append(add_score)
                print(f"Updated Score: {scores}")
                print("")
                break
            else:
                print("Please enter a valid score.")
                print("")

    elif choice == 3:
        while True:
            insert = int(input("Enter score: "))
            if 0 <= insert <= 10:
                break
            else:
                print("Please enter a valid score.")

        index = int(input(f"Enter index (0 to {len(scores)}): "))
        if 0 <= index <= len(scores):
            scores.insert(index, insert)
            print(f"Updated Score: {scores}")
            print("")
        else:
            print("Please enter a valid index.")

    elif choice == 4:
        remove = int(input("Enter what you want to remove: "))
        if remove in scores:
            scores.remove(remove)
            print(f"Updated Score: {scores}")
            print("")
        else:
            print("Score not found! Please enter a valid score.")

    elif choice == 5:
        removed = scores.pop()
        print(f"Removed Score: {removed}")
        print(f"Updated Score: {scores}")

    elif choice == 6:
        search = int(input("Search for an order : "))
        if search in scores:
            print(f"Number of Occurrences: {scores.count(search)}")
            print(f"First Index: {scores.index(search)}")
        else:
            print("Score not found")

    elif choice == 7:
        length = len(scores)
        total = sum(scores)
        average = total / length
        max1 = max(scores)
        min1 = min(scores)
        print(f"Number Of Scores : {length}")
        print(f"Total Score : {total}")
        print(f"Average Score : {average:.2f}")
        print(f"Highest Score : {max1}")
        print(f"Lowest Score : {min1}")

    elif choice == 8:
        print("[A] Ascending ")
        print("[D] Descending ")
        order = input("Enter sorting order: ")
        if order == "A":
            scores.sort()
            print(f"Sorted Records: {scores}")
        elif order == "D":
            scores.sort(reverse=True)
            print(f"Sorted Records: {scores}")

    elif choice == 9:
        scores.reverse()
        print(f"Reversed records: {scores}")

    elif choice == 10:
        scores.clear()
        print("All population records have been cleared.")
        print(f"Current Records: {scores}")

    elif choice == 11:
        scores = copy1.copy()
        print("Original Records Successfully Restored!")
        print(f"Original Population Count: {scores}")

    elif choice == 12:
        break

    else:
        print("Please enter a valid choice.")

print("Thank you for using the system!")


