from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel, Field

app = FastAPI()

courses = [
    {"id": 1, "code": "PY101", "name": "Python Basic", "duration": 30, "fee": 3000000},
    {"id": 2, "code": "API101", "name": "FastAPI Basic", "duration": 24, "fee": 2500000},
    {"id": 3, "code": "JV101", "name": "Java Basic", "duration": 40, "fee": 4000000}
]


class CourseCreate(BaseModel):
    code: str
    name: str = Field(min_length=1)
    duration: int = Field(gt=0)
    fee: int = Field(ge=0)

@app.get("/courses", tags=["Course"])
def get_courses(
        keyword: str = None,
        min_fee: int = None,
        max_fee: int = None):

    result = courses

    if keyword:
        result = [
            course for course in result
            if keyword.lower() in course["name"].lower()
            or keyword.lower() in course["code"].lower()
        ]

    if min_fee is not None:
        result = [
            course for course in result
            if course["fee"] >= min_fee
        ]

    if max_fee is not None:
        result = [
            course for course in result
            if course["fee"] <= max_fee
        ]

    return {
        "status": "success",
        "message": "Lấy danh sách khóa học thành công",
        "data": result
    }

@app.get("/courses/{course_id}", tags=["Course"])
def get_course_by_id(course_id: int):
    for course in courses:
        if course["id"] == course_id:
            return {
                "status": "success",
                "message": "Lấy chi tiết khóa học thành công",
                "data": course
            }

    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail="Course not found"
    )

@app.post("/courses", tags=["Course"], status_code=status.HTTP_201_CREATED)
def create_course(course: CourseCreate):

    for item in courses:
        if item["code"] == course.code:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Code already exists"
            )

    new_course = {
        "id": len(courses) + 1,
        "code": course.code,
        "name": course.name,
        "duration": course.duration,
        "fee": course.fee
    }

    courses.append(new_course)

    return {
        "status": "success",
        "message": "Create course successfully",
        "data": new_course
    }

@app.put("/courses/{course_id}", tags=["Course"])
def update_course(course_id: int, course: CourseCreate):

    for index, item in enumerate(courses):

        if item["id"] == course_id:

            for c in courses:
                if c["code"] == course.code and c["id"] != course_id:
                    raise HTTPException(
                        status_code=status.HTTP_400_BAD_REQUEST,
                        detail="Code already exists"
                    )

            courses[index] = {
                "id": course_id,
                "code": course.code,
                "name": course.name,
                "duration": course.duration,
                "fee": course.fee
            }

            return {
                "status": "success",
                "message": "Update course successfully",
                "data": courses[index]
            }

    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail="Course not found"
    )

@app.delete("/courses/{course_id}", tags=["Course"])
def delete_course(course_id: int):

    for course in courses:
        if course["id"] == course_id:
            courses.remove(course)

            return {
                "status": "success",
                "message": "Delete course successfully"
            }

    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail="Course not found"
    )