# Create a dictionary where the keys are student names and the values are their grades. Allow the user to:
# Add a new student and grade.
# Update an existing student's grade.
# Print all student grades.
# Use a dictionary and basic operations with if / else.
students = {"Basanti": 91, "Gabbar": 62, "Veeru": 30, "Thakur": 67, "Jai": 72, "Kaalia": 99, "Sambha": 89}

while True:
    print("\n1. Add a new student")
    print("2. Update an existing student's grade")
    print("3. Print all student grades")
    print("4. Exit")

    choice = input("Choose an option (1-4): ")

    if choice == "1":
        name = input("Enter student name: ")
        if name in students:
            print(f"{name} already exists. Use option 2 to update their grade.")
        else:
            grade = int(input("Enter grade: "))
            students[name] = grade
            print(f"Added {name} with grade {grade}.")

    elif choice == "2":
        name = input("Enter student name to update: ")
        if name in students:
            grade = int(input("Enter new grade: "))
            students[name] = grade
            print(f"Updated {name}'s grade to {grade}.")
        else:
            print(f"{name} was not found in the dictionary.")

    elif choice == "3":
        if len(students) == 0:
            print("No student records found.")
        else:
            print("\n--- Student Grades ---")
            for name, grade in students.items():
                print(f"{name}: {grade}")

    elif choice == "4":
        print("Exiting program.")
        print("Final student records:")
        for name, grade in students.items():
            print(f"{name}: {grade}")
        break

    else:
        print("Invalid choice. Please enter 1, 2, 3, or 4.")