import sys
import csv
import statistics

def main():
    print("This program reads a csv file and outputs the mean, median, top and bottom scores.")

    filename = get_file()
    students = access_students(filename)
    if not students:
        sys.exit("No valid student data found.")
    print_summary(students)
    write_report(students)


def get_file():
    if len (sys.argv) < 2:
        sys.exit("Too few arguments")
    elif len (sys.argv) > 2:
        sys.exit("Too many argument")
    elif not sys.argv[1].lower().endswith(".csv"):
        sys.exit("Wrong file extention")
    else:
        return sys.argv[1]


def letter(score):
    if score >= 90:
        return "A"
    elif score >= 80:
        return "B"
    elif score >= 70:
        return "C"
    elif score >= 60:
        return "D"
    else:
        return "F"


def access_students(filename):
    students = []
    try:
        with open(filename) as file:
            reader = csv.DictReader(file)
            for row in reader:
                try:
                    score =float(row["score"])
                    score = int(score) if score.is_integer() else score


                except (ValueError, KeyError, TypeError):
                    print(f"Skipping {row.get('name')}: score \"{row.get('score')}\" is not a number")
                    continue
                row["score"] = score
                row["grade"] = letter(score)
                students.append(row)

    except FileNotFoundError:
        sys.exit("File does not exist")

    return students

def print_summary(students):
    num = [s["score"] for s in students]
    mean = statistics.mean(num)
    median = statistics.median(num)
    highest = max(students,key=lambda s: s["score"])
    lowest = min(students,key=lambda s: s["score"])

    print(f"Students: {len(students)}")
    print(f"Mean: {mean}")
    print(f"Median: {median}")
    print(f"Highest: {highest['name']} : ({highest['score']})")
    print(f"Lowest: {lowest['name']} : ({lowest['score']})")

def write_report(students, filename = "report.txt"):
    sorted_students = sorted(students, key=lambda s: s["score"], reverse=True)
    with open(filename, "w") as file:
        for student in sorted_students:
            file.write(f"{student['name']},{student['course']},{student['score']},{student['grade']}\n")
    print(f"Report saved to {filename}")        




if __name__ == "__main__":
    main()