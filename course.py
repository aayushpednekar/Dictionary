class Course_info:
    collegeName = "Sarswati"

    def __init__(self, course_name: str, duration: str) -> None:
        self.course_name = course_name
        self.duration = duration

    def showInfo(self) -> None:
        print(
            f"My course is {self.course_name} of duration {self.duration} at {self.collegeName}"
        )


course_name = input("Enter course name: ")
duration = input("Enter duration: ")

info = Course_info(course_name, duration)
info.showInfo()