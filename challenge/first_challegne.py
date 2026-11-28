print("Saad Bin Riaz")

marks = [25, 60, 87, 90, 11, 100, 75, 69, 99]
total = 0
Passed = 0
Failed = 0
for mark in marks:


    total += mark

    
    print("Total:", total)
    if mark < 40:
        print("Fail")
        Failed += 1
    else:
        print("Pass")
        Passed += 1

    




