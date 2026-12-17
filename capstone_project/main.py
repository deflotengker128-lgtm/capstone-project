
from models.domain import Student, Lecturer, Course
from models.services import AcademicService
from storage.persistence import JSONStorage
from exceptions.custom_exceptions import (
    AcademicSystemError,
    InvalidDataError,
    StudentNotFoundError,
    EnrollmentError
)

import json


service = AcademicService()
storage = JSONStorage()


def save_data():
    data = {
        "students": [
            {
                "name": s.name,
                "nim": s.nim,
                "gpa": s.gpa
            }
            for s in service.students
        ],
        "lecturers": [
            {
                "name": l.name,
                "lecturer_id": l.lecturer_id,
                "specialization": l.specialization
            }
            for l in service.lecturers
        ],
        "courses": [
            {
                "course_id": c.course_id,
                "name": c.name,
                "credits": c.credits,
                "modules": [
                    {
                        "module_name": m.module_name,
                        "description": m.description
                    }
                    for m in c.modules
                ]
            }
            for c in service.courses
        ],
        "enrollments": [
            {
                "nim": e.student.nim,
                "course_id": e.course.course_id,
                "lecturer_id": e.lecturer.lecturer_id,
                "score": e.score
            }
            for e in service.enrollments
        ]
    }

    storage.save_data(data)


def load_data():
    data = storage.load_data()

    for item in data.get("students", []):
        student = Student.from_json_string(json.dumps(item))
        service.add_student(student)

    for item in data.get("lecturers", []):
        lecturer = Lecturer(
            item["name"],
            item["lecturer_id"],
            item["specialization"]
        )
        service.add_lecturer(lecturer)

    for item in data.get("courses", []):
        course = Course(
            item["course_id"],
            item["name"],
            item["credits"]
        )

        for module in item.get("modules", []):
            course.add_module(
                module["module_name"],
                module["description"]
            )

        service.add_course(course)

    for item in data.get("enrollments", []):
        student = next(
            (s for s in service.students if s.nim == item["nim"]), None
        )
        course = next(
            (c for c in service.courses if c.course_id == item["course_id"]), None
        )
        lecturer = next(
            (l for l in service.lecturers
             if l.lecturer_id == item["lecturer_id"]), None
        )

        if student and course and lecturer:
            enrollment = service.enroll_student(student, course, lecturer)
            enrollment.score = item["score"]


def menu():
    while True:
        print("\n===================================")
        print("     SISTEM MANAJEMEN AKADEMIK")
        print("===================================")
        print("1. Tambah Mahasiswa")
        print("2. Tampilkan Mahasiswa")
        print("3. Tambah Dosen")
        print("4. Tambah Mata Kuliah")
        print("5. Tampilkan Mata Kuliah")
        print("6. Tambah Modul Mata Kuliah")
        print("7. Daftarkan Mahasiswa")
        print("8. Tampilkan Pendaftaran")
        print("9. Simpan Data")
        print("0. Keluar")

        pilihan = input("Pilih menu: ")

        try:
            if pilihan == "1":
                nama = input("Nama mahasiswa: ")
                nim = input("NIM: ")

                if not Student.validate_nim(nim):
                    raise InvalidDataError("NIM harus angka dan minimal 5 digit.")

                gpa = float(input("GPA (0-4): "))
                student = Student(nama, nim, gpa)
                service.add_student(student)

                print("Mahasiswa berhasil ditambahkan.")

            elif pilihan == "2":
                service.display_students()

            elif pilihan == "3":
                nama = input("Nama dosen: ")
                lecturer_id = input("ID dosen: ")
                specialization = input("Bidang keahlian: ")

                lecturer = Lecturer(nama, lecturer_id, specialization)
                service.add_lecturer(lecturer)

                print("Dosen berhasil ditambahkan.")

            elif pilihan == "4":
                course_id = input("Kode mata kuliah: ")
                nama = input("Nama mata kuliah: ")
                credits = int(input("Jumlah SKS: "))

                course = Course(course_id, nama, credits)
                service.add_course(course)

                print("Mata kuliah berhasil ditambahkan.")

            elif pilihan == "5":
                service.display_courses()

            elif pilihan == "6":
                service.display_courses()
                course_id = input("Kode mata kuliah: ")

                course = next(
                    (c for c in service.courses if c.course_id == course_id),
                    None
                )

                if course is None:
                    raise EnrollmentError("Mata kuliah tidak ditemukan.")

                module_name = input("Nama modul: ")
                description = input("Deskripsi modul: ")

                course.add_module(module_name, description)
                print("Modul berhasil ditambahkan.")

            elif pilihan == "7":
                if not service.students:
                    raise StudentNotFoundError("Belum ada mahasiswa.")

                if not service.courses or not service.lecturers:
                    raise EnrollmentError(
                        "Data mata kuliah dan dosen harus tersedia."
                    )

                service.display_students()
                nim = input("NIM mahasiswa: ")

                student = next(
                    (s for s in service.students if s.nim == nim), None
                )

                if student is None:
                    raise StudentNotFoundError("Mahasiswa tidak ditemukan.")

                service.display_courses()
                course_id = input("Kode mata kuliah: ")

                course = next(
                    (c for c in service.courses
                     if c.course_id == course_id), None
                )

                if course is None:
                    raise EnrollmentError("Mata kuliah tidak ditemukan.")

                print("\nDaftar Dosen:")
                for lecturer in service.lecturers:
                    print(lecturer.lecturer_id, "-", lecturer.name)

                lecturer_id = input("ID dosen: ")

                lecturer = next(
                    (l for l in service.lecturers
                     if l.lecturer_id == lecturer_id), None
                )

                if lecturer is None:
                    raise EnrollmentError("Dosen tidak ditemukan.")

                enrollment = service.enroll_student(
                    student, course, lecturer
                )

                enrollment.score = float(input("Nilai (0-4): "))
                print("Pendaftaran berhasil.")

            elif pilihan == "8":
                service.display_enrollments()

            elif pilihan == "9":
                save_data()

            elif pilihan == "0":
                save_data()
                print("Program selesai.")
                break

            else:
                raise InvalidDataError("Pilihan menu tidak tersedia.")

        except AcademicSystemError as error:
            print(f"Kesalahan sistem akademik: {error}")

        except ValueError as error:
            print(f"Kesalahan input: {error}")

        except Exception as error:
            print(f"Terjadi kesalahan: {error}")

        else:
            print("Proses berhasil dijalankan.")

        finally:
            print("-----------------------------------")


if __name__ == "__main__":
    try:
        load_data()
        menu()
    except (AcademicSystemError, ValueError, OSError) as error:
        print(f"Program tidak dapat dijalankan: {error}")
