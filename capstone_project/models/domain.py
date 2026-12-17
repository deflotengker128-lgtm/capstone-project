
from models.base import User


class Student(User):
    def __init__(self, name: str, nim: str, gpa: float = 0.0):
        super().__init__(name, nim)
        self.nim = nim
        self.__gpa = 0.0
        self.gpa = gpa

    def get_role_permissions(self) -> list[str]:
        return ["Melihat nilai", "Mengikuti mata kuliah"]

    @property
    def gpa(self) -> float:
        return self.__gpa

    @gpa.setter
    def gpa(self, value: float):
        if not isinstance(value, (int, float)) or not 0.0 <= value <= 4.0:
            raise ValueError("GPA harus berada di antara 0.00 sampai 4.00.")
        self.__gpa = float(value)

    @staticmethod
    def validate_nim(nim: str) -> bool:
        return isinstance(nim, str) and nim.isdigit() and len(nim) >= 5

    @classmethod
    def from_json_string(cls, data: str):
        import json
        info = json.loads(data)
        return cls(info["name"], info["nim"], info.get("gpa", 0.0))


class Lecturer(User):
    def __init__(self, name: str, lecturer_id: str, specialization: str):
        super().__init__(name, lecturer_id)
        self.lecturer_id = lecturer_id
        self.specialization = specialization

    def get_role_permissions(self) -> list[str]:
        return ["Mengelola mata kuliah", "Memberikan nilai"]


class SyllabusModule:
    def __init__(self, module_name: str, description: str):
        self.module_name = module_name
        self.description = description


class Course:
    def __init__(self, course_id: str, name: str, credits: int):
        self.course_id = course_id
        self.name = name
        self.credits = credits

        # Composition: Course membuat dan mengelola modulnya sendiri.
        self.modules: list[SyllabusModule] = []

    def add_module(self, module_name: str, description: str):
        module = SyllabusModule(module_name, description)
        self.modules.append(module)


class CourseEnrollment:
    def __init__(self, student: Student, course: Course, lecturer: Lecturer):
        # Aggregation: objek diterima dari luar.
        self.student = student
        self.course = course
        self.lecturer = lecturer

        self.__score = 0.0

    @property
    def score(self) -> float:
        return self.__score

    @score.setter
    def score(self, value: float):
        if not isinstance(value, (int, float)) or not 0.0 <= value <= 4.0:
            raise ValueError("Nilai harus berada di antara 0.00 sampai 4.00.")
        self.__score = float(value)
