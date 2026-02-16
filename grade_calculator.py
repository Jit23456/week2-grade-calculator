# Student Grade Calculator
# Week 2 Project - Control Flow & Data Structures
# Name: Your Name Here

import datetime


# ------------------ Grade System ------------------
def calculate_grade(avg):
    if avg >= 90:
        return "A", "Excellent! Keep it up!"
    elif avg >= 80:
        return "B", "Very Good!"
    elif avg >= 70:
        return "C", "Good, improve more."
    elif avg >= 60:
        return "D", "Needs Improvement."
    else:
        return "F", "Failed. Work harder."


# ------------------ Input Validation ------------------
def get_valid_number(msg, min_val=0, max_val=100):
    while True:
        try:
            num = float(input(msg))
            if min_val <= num <= max_val:
                return num
            else:
                print(f"Enter value between {min_val}-{max_val}")
        except ValueError:
            print("Invalid input! Enter number only.")


# ------------------ Save to File ------------------
def save_to_file(results):
    filename = "results_sample.txt"

    with open(filename, "w") as file:
        file.write("STUDENT RESULT REPORT\n")
        file.write("======================\n")
        file.write(f"Date: {datetime.datetime.now()}\n\n")

        for r in results:
            file.write(
                f"{r['name']} | Avg: {r['avg']:.1f} | Grade: {r['grade']} | {r['comment']}\n"
            )

    print("Results saved in", filename)


# ------------------ Search Student ------------------
def search_student(results):
    name = input("Enter student name to search: ").lower()

    found = False

    for r in results:
        if r["name"].lower() == name:
            print("\nStudent Found!")
            print("------------------")
            print("Name:", r["name"])
            print("Average:", round(r["avg"], 2))
            print("Grade:", r["grade"])
            print("Comment:", r["comment"])
            found = True
            break

    if not found:
        print("Student not found.")


# ------------------ Main Program ------------------
def main():

    print("=" * 50)
    print("      STUDENT GRADE CALCULATOR")
    print("=" * 50)

    # Number of students
    while True:
        try:
            n = int(input("Enter number of students: "))
            if n > 0:
                break
            else:
                print("Enter positive number.")
        except ValueError:
            print("Enter whole number only.")

    results = []

    # Collect Data
    for i in range(n):

        print(f"\n--- Student {i+1} ---")

        name = input("Name: ").strip()
        while name == "":
            name = input("Name cannot be empty. Enter again: ")

        print("Enter Marks (0-100)")

        math = get_valid_number("Math: ")
        sci = get_valid_number("Science: ")
        eng = get_valid_number("English: ")

        avg = (math + sci + eng) / 3

        grade, comment = calculate_grade(avg)

        results.append({
            "name": name,
            "avg": avg,
            "grade": grade,
            "comment": comment
        })

    # Display Table
    print("\n" + "=" * 60)
    print("RESULT SUMMARY")
    print("=" * 60)

    print(f"{'Name':<15} {'Avg':>6} {'Grade':>8}   Comment")
    print("-" * 60)

    for r in results:
        print(f"{r['name']:<15} {r['avg']:>6.1f} {r['grade']:>8}   {r['comment']}")

    # Statistics
    avgs = [r["avg"] for r in results]

    print("\n" + "=" * 60)
    print("CLASS STATISTICS")
    print("=" * 60)

    print("Total Students:", n)
    print("Class Average:", round(sum(avgs) / n, 2))
    print("Highest:", round(max(avgs), 2))
    print("Lowest :", round(min(avgs), 2))

    # Menu
    while True:

        print("\n--- MENU ---")
        print("1. Search Student")
        print("2. Save Results")
        print("3. Exit")

        choice = input("Enter choice (1-3): ")

        if choice == "1":
            search_student(results)

        elif choice == "2":
            save_to_file(results)

        elif choice == "3":
            print("Thank You! Program Ended.")
            break

        else:
            print("Invalid Choice!")


# ------------------ Run Program ------------------
if __name__ == "__main__":
    main()
