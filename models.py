from sqlmodel import SQLModel, Field

class Student(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    name: str
    course: str


class Subject(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    title: str
    units: int


class Enrollment(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    student_id: int
    subject_id: int
    semester: str
