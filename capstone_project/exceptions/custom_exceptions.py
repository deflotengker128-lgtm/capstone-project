
class AcademicSystemError(Exception):
    """Exception dasar untuk sistem akademik."""
    pass


class StudentNotFoundError(AcademicSystemError):
    """Exception ketika mahasiswa tidak ditemukan."""
    pass


class InvalidDataError(AcademicSystemError):
    """Exception ketika data yang dimasukkan tidak valid."""
    pass


class EnrollmentError(AcademicSystemError):
    """Exception ketika proses pendaftaran gagal."""
    pass
