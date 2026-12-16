# Take a score as input and print the grade based on the following:
# 90+ : “A”
# 80–89 : “B”
# 70–79 : “C”
# 60–69 : “D”
# Below 60 : “F”

import sys

# Catching if there is no argument passed or if the argument is not a float value
try:
    if len(sys.argv) == 2:
        score = float(sys.argv[1])
    else:
        score = float(input("Enter your total:" ))
except ValueError:
    print("Please enter a valid float score.")
    sys.exit(1)
else:
    if score > 0 and score <= 100:
        if score >= 90:
            print(f"Your scored {score} and your grade is A.")
        elif score >= 80:
            print(f"Your scored {score} and your grade is B.")
        elif score >= 70:
            print(f"Your scored {score} and your grade is C.")
        elif score >= 60:
            print(f"Your scored {score} and your grade is D.")
        else:
            print(f"Your scored {score} and your grade is F.")
    else:
        print("Please enter a score between 0 and 100.")