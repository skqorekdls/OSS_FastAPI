# FastAPI Course Records API

오픈소스소프트웨어실습 실습 4 - FastAPI 과제입니다.

## 실행 방법

```bash
pip install -r requirements.txt
uvicorn main:app --reload
```

서버 실행 후 아래 주소로 접속합니다.

```text
http://127.0.0.1:8000
```

## API

### GET /courses

현재 `courses.json`에 저장된 전체 수강기록을 반환합니다.

```text
GET http://127.0.0.1:8000/courses
```

### POST /courses

새로운 수강기록을 추가합니다.

```text
POST http://127.0.0.1:8000/courses
```

Body 예시:

```json
{
  "course_name": "인간로봇상호작용",
  "year": "2026",
  "semester": "2",
  "grade": "A+"
}
```

## 파일 구성

```text
.
├── main.py
├── courses.json
├── requirements.txt
├── .gitignore
└── README.md
```
