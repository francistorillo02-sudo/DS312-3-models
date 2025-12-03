from fastapi import FastAPI, HTTPException, status
from sqlmodel import Session, select
from contextlib import asynccontextmanager

from database import create_db_and_tables, engine
from models import Student, Subject, Enrollment


@asynccontextmanager
async def lifespan(app: FastAPI):
    create_db_and_tables()
    yield

app = FastAPI(lifespan=lifespan, title="School API")


# ================= STUDENT ENDPOINTS =================

@app.get("/students")
async def get_students():
    with Session(engine) as session:
        return session.exec(select(Student)).all()


@app.get("/students/{student_id}")
async def get_student(student_id: int):
    with Session(engine) as session:
        student = session.get(Student, student_id)
        if not student:
            raise HTTPException(status_code=404, detail="Student not found")
        return student


@app.post("/students", status_code=status.HTTP_201_CREATED)
async def create_student(student: Student):
    with Session(engine) as session:
        session.add(student)
        session.commit()
        session.refresh(student)
        return {"message": "Student created", "data": student}


@app.put("/students/{student_id}")
async def update_student(student_id: int, student: Student):
    with Session(engine) as session:
        db_student = session.get(Student, student_id)
        if not db_student:
            raise HTTPException(status_code=404, detail="Student not found")

        db_student.name = student.name
        db_student.course = student.course
        session.add(db_student)
        session.commit()
        session.refresh(db_student)

        return {"message": "Student updated", "data": db_student}


@app.delete("/students/{student_id}")
async def delete_student(student_id: int):
    with Session(engine) as session:
        student = session.get(Student, student_id)
        if not student:
            raise HTTPException(status_code=404, detail="Student not found")

        session.delete(student)
        session.commit()
        return {"message": "Student deleted"}


# ================= SUBJECT ENDPOINTS =================

@app.get("/subjects")
async def get_subjects():
    with Session(engine) as session:
        return session.exec(select(Subject)).all()


@app.get("/subjects/{subject_id}")
async def get_subject(subject_id: int):
    with Session(engine) as session:
        subject = session.get(Subject, subject_id)
        if not subject:
            raise HTTPException(status_code=404, detail="Subject not found")
        return subject


@app.post("/subjects", status_code=status.HTTP_201_CREATED)
async def create_subject(subject: Subject):
    with Session(engine) as session:
        session.add(subject)
        session.commit()
        session.refresh(subject)
        return {"message": "Subject created", "data": subject}


@app.put("/subjects/{subject_id}")
async def update_subject(subject_id: int, subject: Subject):
    with Session(engine) as session:
        db_subject = session.get(Subject, subject_id)
        if not db_subject:
            raise HTTPException(status_code=404, detail="Subject not found")

        db_subject.title = subject.title
        db_subject.units = subject.units
        session.add(db_subject)
        session.commit()
        session.refresh(db_subject)

        return {"message": "Subject updated", "data": db_subject}


@app.delete("/subjects/{subject_id}")
async def delete_subject(subject_id: int):
    with Session(engine) as session:
        subject = session.get(Subject, subject_id)
        if not subject:
            raise HTTPException(status_code=404, detail="Subject not found")

        session.delete(subject)
        session.commit()
        return {"message": "Subject deleted"}


# ================= ENROLLMENT ENDPOINTS =================

@app.get("/enrollments")
async def get_enrollments():
    with Session(engine) as session:
        return session.exec(select(Enrollment)).all()


@app.get("/enrollments/{enroll_id}")
async def get_enrollment(enroll_id: int):
    with Session(engine) as session:
        enroll = session.get(Enrollment, enroll_id)
        if not enroll:
            raise HTTPException(status_code=404, detail="Enrollment not found")
        return enroll


@app.post("/enrollments", status_code=status.HTTP_201_CREATED)
async def create_enrollment(enroll: Enrollment):
    with Session(engine) as session:

        # Validate foreign keys
        if not session.get(Student, enroll.student_id):
            raise HTTPException(400, detail="Student does not exist")
        if not session.get(Subject, enroll.subject_id):
            raise HTTPException(400, detail="Subject does not exist")

        session.add(enroll)
        session.commit()
        session.refresh(enroll)
        return {"message": "Enrollment created", "data": enroll}


@app.put("/enrollments/{enroll_id}")
async def update_enrollment(enroll_id: int, enroll: Enrollment):
    with Session(engine) as session:
        db_enroll = session.get(Enrollment, enroll_id)
        if not db_enroll:
            raise HTTPException(status_code=404, detail="Enrollment not found")

        db_enroll.student_id = enroll.student_id
        db_enroll.subject_id = enroll.subject_id
        db_enroll.semester = enroll.semester

        session.add(db_enroll)
        session.commit()
        session.refresh(db_enroll)

        return {"message": "Enrollment updated", "data": db_enroll}


@app.delete("/enrollments/{enroll_id}")
async def delete_enrollment(enroll_id: int):
    with Session(engine) as session:
        enroll = session.get(Enrollment, enroll_id)
        if not enroll:
            raise HTTPException(status_code=404, detail="Enrollment not found")

        session.delete(enroll)
        session.commit()
        return {"message": "Enrollment deleted"}


# ================= TEST ROUTES =================

@app.get("/")
async def root():
    return {"message": "School API Running ✅"}

@app.get("/welcome")
async def welcome():
    return {"message": "Hello Students!"}
