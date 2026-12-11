import statistics
import csv
import sys

def main():
    print("This program reads a csv fiie and outputs the mean,median,top and bottom scores ")

    names = []
    score = []
    try:
        with open ("exercises/scores/scores.csv", 'r') as file:
            read = csv.DictReader(file)
            for row in read:
                names.append(row["name"])
                score.append(int(row["score"]))


    except FileNotFoundError:
        sys.exit("File not found")

    mean = statistics.mean(score)
    median = statistics.median(score)
    top_score = max(score)
    bottom_score = min(score)

    top_student = names[score.index(top_score)]
    bottom_student = names[score.index(bottom_score)]

    print(f"The mean score is {mean}")
    print(f"The median score is {median}")
    print(f"The top student is {top_student}:{top_score}")
    print(f"The bottom student is {bottom_student}: {bottom_score}")


if __name__ == "__main__":
    main()



