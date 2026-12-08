class Student:
    def __init__(self, name: str, grades: list[int]) -> None:
        """
        Initialize the student with a name and a list of grades
        :param name: name of the student
        :param grades: the grades of the student
        """
        self.__name = name
        self.__grades = grades

    def get_name(self) -> str:
        """
        Return the name of the student
        :return:name of the student
        """
        return self.__name

    def get_grades(self) -> list[int]:
        """
        Return the grades of the student
        :return: list of grades
        """
        return self.__grades

    def calculate_average(self) -> float:
        """
        Calculate the average grade of the student
        :return: average grade
        """
        return sum(self.__grades) / len(self.__grades)



