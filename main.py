import numpy as np
import json
import csv
import os


# An Analyzer class to load data from csv and perform operations
class Analyzer:
    def __init__(self, file):

        with open(file, "r") as f:
            reader = csv.reader(f)
            rows = list(reader)
            self.students = rows[0]
            self.subjects = rows[1]
            self.marks = np.array(rows[2:], dtype=int)

    def mean_of_students(self):
        mean = np.mean(self.marks, axis=1)
        return mean

    # to get the mean of each subject
    def mean_per_subject(self):
        mean = np.mean(self.marks, axis=0)
        return mean

    # to get the ranking
    def ranking(self):
        means = self.mean_of_students()
        ranking = [self.students[x] for x in reversed(np.argsort(means))]
        return ranking

    # to get the weakest subjectt
    def weakest_sub(self):
        means = self.mean_per_subject()
        return self.subjects[np.argmin(means)]

    def fails_per_student(self):
        d = {}
        fails = np.sum(self.marks < 40, axis=1)
        for i in range(len(fails)):
            d[self.students[i]] = int(fails[i])
        return d

    # to get the summary of the data
    def summary(self):
        rankings = self.ranking()
        weakest_subject = self.weakest_sub()
        class_avg = np.mean(self.mean_of_students())
        fails_per_stud = self.fails_per_student()
        return {
            "topper": rankings[0],
            "weakest_subject": weakest_subject,
            "class_average": float(class_avg),
            "fails_per_student": fails_per_stud,
        }


# a class which generates report and shows grade distribution per subject, it intherits from the analyzer class to use its functions
class Report(Analyzer):
    result_file = "results.json"

    def __init__(self, file):
        super().__init__(file)

    # to save the data as a file
    def export(self, d):
        with open(Report.result_file, "w") as f:
            json.dump(d, f, indent=3)
        print("Operation Completed✅. Results Are Now Available in results.json")

    # to calculate grade distribution
    def grade_dist(self):
        grades = {}
        for count, sub in enumerate(self.subjects, start=0):
            grades[sub] = {
                "A": int(np.sum(self.marks[:, count] >= 90)),
                "B": int(
                    np.sum((self.marks[:, count] < 90) & (self.marks[:, count] >= 75))
                ),
                "C": int(
                    np.sum((self.marks[:, count] < 75) & (self.marks[:, count] >= 50))
                ),
                "D": int(np.sum(self.marks[:, count] < 50)),
            }
        return grades

    def get_report(self):
        results = {}
        ranking = super().ranking()
        for i in range(len(self.students)):
            student = self.students[i]
            results[student] = {}
            for j in range(len(self.subjects)):
                results[student][self.subjects[j]] = int(self.marks[i][j])
            results[student]["Rank"] = ranking.index(student) + 1
            results[student]["Percentage"] = (
                str(
                    (
                        int(np.mean(self.marks[i]))
                        if float(np.mean(self.marks[i])) % 1 == 0
                        else float(np.mean(self.marks[i]))
                    )
                )
                + "%"
            )

        results = sorted(results.items(), key=lambda item: item[1]["Rank"])
        return dict(results)

    def sub_toppers(self):
        toppers = {}
        for c, sub in enumerate(self.subjects):
            toppers[sub] = self.students[np.argmax(self.marks[:, c])]
        return toppers


# a user interface class to handle user input
class UserInterface:
    def get_ranking(self, report):
        ranking = report.ranking()
        for i, student in enumerate(ranking, start=1):
            print(f"{i}.{student.capitalize()}")

    def get_summary(self, report):
        summary = report.summary()
        print(f"Topper : {summary["topper"].capitalize()}")
        print(f"Weakest Subject : {summary["weakest_subject"]}")
        print(f"Class Average : {summary["class_average"]}")
        print("-----Fails Per Student-----")
        for key, value in summary["fails_per_student"].items():
            print(f"{key.capitalize()} : {value}")

    def grade_dist(self, report):
        grade_dist = report.grade_dist()
        for subject, grades in grade_dist.items():
            print(subject.center(32))
            for grade, val in grades.items():
                print(f"{grade} : {val}")
            print("\n")

    def get_report(self, report):
        results = report.get_report()
        for names, data in results.items():
            print(names.capitalize().center(32))
            for subs, marks in data.items():
                print(f"{subs} : {marks}")
            print("\n")

    def get_sub_toppers(self, report):
        sub_toppers = report.sub_toppers()
        for names, subjects in sub_toppers.items():
            print(f"{names} : {subjects}")

    def main(self):
        file = input("Enter The File Path: ")
        if not os.path.exists(file):
            print("file does not exist")
            return
        try:
            report = Report(file)
            while True:
                try:
                    ch = int(
                        input(
                            "1.Get Ranking\n2.Get Summary\n3.Get Grade Distribution\n4.Get Report Of Each Student\n5.Export Results\n6.Get Subject Toppers\n7.Exit: "
                        )
                    )

                    if ch == 1:
                        self.get_ranking(report)
                    elif ch == 2:
                        self.get_summary(report)
                    elif ch == 3:
                        self.grade_dist(report)

                    elif ch == 4:
                        self.get_report(report)

                    elif ch == 5:
                        report.export(report.get_report())

                    elif ch == 6:
                        self.get_sub_toppers(report)
                    elif ch == 7:
                        break
                    else:
                        print("Invalid choice")
                except ValueError:
                    print("Please Enter A Number")
        except:
            print("Error! Please Enter The Data In correct format")


if __name__ == "__main__":
    system = UserInterface()
    system.main()
