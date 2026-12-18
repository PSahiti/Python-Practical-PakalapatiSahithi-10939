# Name: Pakalapati Sahithi
# Roll No: 10939
# Unit: 1
# Question: 1.3 - Immutable Student Gradebook Analytics

"""
Stores students as a nested tuple: (roll_no, name, (m1, m2, m3, m4)).
Uses tuple unpacking and loops to compute totals, percentages and grades.
"""

PASS_MARK = 40          # minimum marks needed in every subject
NUM_SUBJECTS = 4


def get_int(prompt, low, high):
    """Ask for a whole number between low and high."""
    while True:
        try:
            value = int(input(prompt))
            if low <= value <= high:
                return value
            print(f"  Please enter a value between {low} and {high}.")
        except ValueError:
            print("  Invalid input. Enter a whole number.")


def letter_grade(percentage):
    if percentage >= 90:
        return "A"
    elif percentage >= 75:
        return "B"
    elif percentage >= 60:
        return "C"
    elif percentage >= PASS_MARK:
        return "D"
    return "F"


def main():
    n = get_int("How many students? ", 1, 100)

    students = ()                                   # nested tuple of tuples
    for i in range(1, n + 1):
        print(f"\nStudent {i}")
        roll_no = input("  Roll no : ").strip()
        name = input("  Name    : ").strip()
        marks = ()
        for s in range(1, NUM_SUBJECTS + 1):
            marks += (get_int(f"  Marks in subject {s} (0-100): ", 0, 100),)
        students += ((roll_no, name, marks),)       # tuples are immutable, so we rebuild

    # ---- Compute results using tuple unpacking ----
    results = ()
    for roll_no, name, marks in students:           # unpacking each student tuple
        total = sum(marks)
        percentage = total / NUM_SUBJECTS
        grade = letter_grade(percentage)
        passed_all = all(m >= PASS_MARK for m in marks)
        results += ((roll_no, name, marks, total, percentage, grade, passed_all),)

    # ---- Result table ----
    print("\n" + "=" * 70)
    print(f"{'Roll':<8}{'Name':<15}{'Total':>7}{'Percent':>10}{'Grade':>7}{'Pass all':>10}")
    print("-" * 70)
    for roll_no, name, marks, total, percentage, grade, passed_all in results:
        print(f"{roll_no:<8}{name:<15}{total:>7}{percentage:>9.2f}%{grade:>7}{'Yes' if passed_all else 'No':>10}")
    print("=" * 70)

    # ---- Analytics ----
    topper = max(results, key=lambda r: r[4])
    lowest = min(results, key=lambda r: r[4])
    print(f"\nClass topper  : {topper[1]} ({topper[4]:.2f}%)")
    print(f"Lowest scorer : {lowest[1]} ({lowest[4]:.2f}%)")

    print("\nSubject-wise averages:")
    for s in range(NUM_SUBJECTS):
        subject_total = sum(student[2][s] for student in students)
        print(f"  Subject {s + 1}: {subject_total / n:.2f}")

    passing_all = sum(1 for r in results if r[6])
    print(f"\nStudents passing all subjects: {passing_all} of {n}")

    # Ranked tuple of names sorted by percentage (highest first)
    ranked = tuple(r[1] for r in sorted(results, key=lambda r: r[4], reverse=True))
    print("\nRank list (by percentage):")
    for rank, name in enumerate(ranked, start=1):
        print(f"  {rank}. {name}")
    print("\nRanked tuple:", ranked)


main()
