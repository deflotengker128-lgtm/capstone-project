
from models.domain import Student, Lecturer, Course, CourseEnrollment
from exceptions.custom_exceptions import (
    InvalidDataError,
    StudentNotFoundError,
    EnrollmentError
)


class AcademicService:
    def __init__(self):
        self.students = []
        self.lecturers = []
        self.courses = []
        self.enrollments = []

    def add_student(self, student: Student):
        if not Student.validate_nim(student.nim):
            raise InvalidDataError("NIM mahasiswa tidak valid.")

        for existing in self.students:
            if existing.nim == student.nim:
                raise InvalidDataError("NIM sudah terdaftar.")

        self.students.append(student)

    def add_lecturer(self, lecturer: Lecturer):
        self.lecturers.append(lecturer)

    def add_course(self, course: Course):
        self.courses.append(course)

    def enroll_student(self, student, course, lecturer):
        if student not in self.students:
            raise StudentNotFoundError("Mahasiswa tidak ditemukan.")

        if course not in self.courses:
            raise EnrollmentError("Mata kuliah tidak ditemukan.")

        if lecturer not in self.lecturers:
            raise EnrollmentError("Dosen tidak ditemukan.")

        for enrollment in self.enrollments:
            if (
                enrollment.student == student
                and enrollment.course == course
            ):
                raise EnrollmentError("Mahasiswa sudah terdaftar pada mata kuliah ini.")

        enrollment = CourseEnrollment(student, course, lecturer)
        self.enrollments.append(enrollment)
        return enrollment

    def display_students(self):
        if not self.students:
            print("Belum ada data mahasiswa.")
            return

        print("\n=== DAFTAR MAHASISWA ===")
        for student in self.students:
            print(
                f"NIM: {student.nim} | "
                f"Nama: {student.name} | "
                f"GPA: {student.gpa:.2f}"
            )

    def display_courses(self):
        if not self.courses:
            print("Belum ada data mata kuliah.")
            return

        print("\n=== DAFTAR MATA KULIAH ===")
        for course in self.courses:
            print(
                f"Kode: {course.course_id} | "
                f"Nama: {course.name} | "
                f"SKS: {course.credits}"
            )

    def display_enrollments(self):
        if not self.enrollments:
            print("Belum ada data pendaftaran.")
            return

        print("\n=== DAFTAR PENDAFTARAN ===")
        for enrollment in self.enrollments:
            print(
                f"Mahasiswa: {enrollment.student.name} | "
                f"Mata Kuliah: {enrollment.course.name} | "
                f"Dosen: {enrollment.lecturer.name} | "
                f"Nilai: {enrollment.score:.2f}"
            )
