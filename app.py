from sqlmodel import Session, select 
from database import create_db_and_tables, engine
from models import Student, Subject, Enrollment


# ================= STUDENT CRUD =================

def create_student(name, course):
    with Session(engine) as session:
        student = Student(name=name, course=course)
        session.add(student)
        session.commit()
        session.refresh(student)
        return student


def read_students():
    with Session(engine) as session:
        return session.exec(select(Student)).all()


def update_student(student_id, new_course):
    with Session(engine) as session:
        student = session.get(Student, student_id)
        if student:
            student.course = new_course
            session.add(student)
            session.commit()
        return student


def delete_student(student_id):
    with Session(engine) as session:
        student = session.get(Student, student_id)
        if student:
            session.delete(student)
            session.commit()


# ================= SUBJECT CRUD =================

def create_subject(title, units):
    with Session(engine) as session:
        subject = Subject(title=title, units=units)
        session.add(subject)
        session.commit()
        session.refresh(subject)
        return subject


def read_subjects():
    with Session(engine) as session:
        return session.exec(select(Subject)).all()


def update_subject(subject_id, new_units):
    with Session(engine) as session:
        subject = session.get(Subject, subject_id)
        if subject:
            subject.units = new_units
            session.add(subject)
            session.commit()
        return subject


def delete_subject(subject_id):
    with Session(engine) as session:
        subject = session.get(Subject, subject_id)
        if subject:
            session.delete(subject)
            session.commit()


# ================= ENROLLMENT CRUD =================

def create_enrollment(student_id, subject_id, semester):
    with Session(engine) as session:
        enroll = Enrollment(
            student_id=student_id,
            subject_id=subject_id,
            semester=semester
        )
        session.add(enroll)
        session.commit()
        session.refresh(enroll)
        return enroll


def read_enrollments():
    with Session(engine) as session:
        return session.exec(select(Enrollment)).all()


def update_enrollment(enroll_id, new_semester):
    with Session(engine) as session:
        enroll = session.get(Enrollment, enroll_id)
        if enroll:
            enroll.semester = new_semester
            session.add(enroll)
            session.commit()
        return enroll


def delete_enrollment(enroll_id):
    with Session(engine) as session:
        enroll = session.get(Enrollment, enroll_id)
        if enroll:
            session.delete(enroll)
            session.commit()


# ================= MAIN =================

def main():
    create_db_and_tables()

    s1 = create_student("Juan Dela Cruz", "BSIT")
    subj1 = create_subject("Database Systems", 3)
    e1 = create_enrollment(s1.id, subj1.id, "1st Sem")

    print(read_students())
    print(read_subjects())
    print(read_enrollments())


if __name__ == "__main__":
    main()
