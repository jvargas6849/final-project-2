import csv
import os
from student import Student
from PyQt6.QtWidgets import *
from gui import *

class Logic(QMainWindow, Ui_MainWindow):
    def __init__(self):
        super().__init__()
        self.setupUi(self)

        self.score_num_dropdown.currentIndexChanged.connect(self.change_score_count)
        self.submit_button.clicked.connect(self.submit)
        self.change_score_count()
        self.student = Student("", [])


    def change_score_count(self)->None:
        """
        Changes the number of scores shown
        Based on the score dropdown
        """

        score_labels = [self.score1_label, self.score2_label, self.score3_label, self.score4_label]
        score_inputs = [self.score1_input, self.score2_input, self.score3_input, self.score4_input]
        num_scores = int(self.score_num_dropdown.currentText())

        for i in range(len(score_inputs)):
            if i < num_scores:
                score_labels[i].show()
                score_inputs[i].show()
            else:
                score_labels[i].hide()
                score_inputs[i].hide()

        self.sum_label.setText("")
        self.score1_input.clear()
        self.score2_input.clear()
        self.score3_input.clear()
        self.score4_input.clear()

    def submit (self)->None:
        """
        Retrieves the student's name and grade inputs
        Calculates and displays the student's average score
        Saves both the name and grades into csv file
        Checks for error and validates the users inputs
        """
        student_name = self.name_input.text()
        if student_name == "":
            self.clear()
            self.sum_label.setStyleSheet('color: red')
            self.sum_label.setText("Student name cannot be empty!")
            return
        elif not student_name.replace(' ', '').isalpha():
            self.clear()
            self.sum_label.setStyleSheet('color: blue')
            self.sum_label.setText("Student name must only letters and spaces!")
            return

        scores_input = [self.score1_input, self.score2_input, self.score3_input, self.score4_input]
        score_number = int(self.score_num_dropdown.currentText())

        try:
            scores = []
            for i in range(score_number):
                score = int(scores_input[i].text())
                if score < 0 or score > 100:
                    self.sum_label.setStyleSheet('color: green')
                    self.sum_label.setText("Score must be between 0 and 100!")
                    return
                else:
                    scores.append(score)
        except ValueError:
            self.sum_label.setStyleSheet('color: red')
            self.sum_label.setText('Student Score Must Be Integer')
            return

        self.student = Student(student_name, scores)
        average = self.student.calculate_average()

        while len(scores) < 4:
            scores.append(0)

        with open('students.csv', 'a+', newline='') as output:
            writer = csv.writer(output)
            output.seek(0)

            if os.path.getsize('students.csv') == 0:
                writer.writerow(['Student Name', 'Score 1', 'Score 2', 'Score 3', 'Score 4', 'Average Score'])

            output.seek(0)
            reader = csv.reader(output)
            next(reader, None)

            for row in reader:
                if row and row[0].lower() == self.student.get_name().lower():
                    self.clear()
                    self.sum_label.setStyleSheet('color: yellow')
                    self.sum_label.setText("Student Name Already In Database!")
                    return

            writer.writerow([self.student.get_name()] + self.student.get_grades() + [average])

        self.clear()
        self.sum_label.setStyleSheet('color: black')
        self.sum_label.setText(f'Average Score: {average:.2f}')


    def clear(self) -> None:
        """
        Clears the screen of information
        For name and scores
        """
        self.name_input.clear()
        self.score1_input.clear()
        self.score2_input.clear()
        self.score3_input.clear()
        self.score4_input.clear()
        self.score_num_dropdown.setCurrentIndex(0)





