print("Saad Bin Riaz")

marks = [25, 60, 87, 90, 11, 98, 75, 69, 99,32]
total = 0
passed = 0
failed = 0

if marks:
    highest = marks[0]
    lowest = marks[0]

    for mark in marks:
        total += mark

        if mark > highest:
            highest = mark
        if mark < lowest:
            lowest = mark

        if mark < 40:
            print(mark, "Fail")
            failed += 1
        else:
            print(mark, "Pass")
            passed += 1

    average = total / len(marks)
    print("Total Marks:", total)
    print("Average Marks:", round(average, 2))
    print("Highest Marks:", highest)
    print("Lowest Marks:", lowest)
    print("Passed Students:", passed)
    print("Failed Students:", failed)
else:
    print("No marks to analyze.")

    




