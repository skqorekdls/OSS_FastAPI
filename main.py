from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from pathlib import Path
import json

app = FastAPI()

DATA_FILE = Path("courses.json")


class Course(BaseModel):
    course_name: str
    year: str
    semester: str
    grade: str


def load_courses():
    """courses.json 파일에서 수강기록 리스트를 읽어온다."""
    if not DATA_FILE.exists():
        DATA_FILE.write_text("[]", encoding="utf-8")

    try:
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            data = json.load(f)
    except json.JSONDecodeError:
        raise HTTPException(status_code=500, detail="courses.json 파일 형식이 올바르지 않습니다.")

    if not isinstance(data, list):
        raise HTTPException(status_code=500, detail="courses.json은 list 형태여야 합니다.")

    return data


def save_courses(data):
    """수강기록 리스트를 courses.json 파일에 저장한다."""
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)


@app.get("/")
def root():
    return {"message": "Course Records API Server"}


@app.get("/courses")
def get_courses():
    """전체 수강기록을 반환한다."""
    return load_courses()


@app.post("/courses")
def add_course(course: Course):
    """새로운 수강기록을 JSON 파일에 추가한다."""
    # 아주 기본적인 오류 처리: 빈 값이 들어오면 서버 종료 대신 에러 응답 반환
    if not course.course_name.strip():
        raise HTTPException(status_code=400, detail="course_name은 비어 있을 수 없습니다.")
    if not course.year.strip():
        raise HTTPException(status_code=400, detail="year는 비어 있을 수 없습니다.")
    if not course.semester.strip():
        raise HTTPException(status_code=400, detail="semester는 비어 있을 수 없습니다.")
    if not course.grade.strip():
        raise HTTPException(status_code=400, detail="grade는 비어 있을 수 없습니다.")

    courses = load_courses()

    # Pydantic 버전 차이를 피하기 위한 호환 처리
    try:
        new_course = course.model_dump()
    except AttributeError:
        new_course = course.dict()

    courses.append(new_course)
    save_courses(courses)

    return {
        "message": "새로운 수강기록이 추가되었습니다.",
        "added_course": new_course,
        "total_count": len(courses)
    }
