from fastapi import FastAPI

app = FastAPI()

# / endpoint
# /students - endpoint
# /books -. endpoints

@app.get('/')
def greet():
    return {
        "message": "Welcome to my first FastAPI application!"
    }


@app.get('/about')
def about():
    return {
        "student_name": "Manisha",
        "Course": "Python FastAPI",
        "topic": "FastAPI",
        "status": "In Progress"
    }

@app.get('/trainer')
def trainer():
    return {
        "trainer_name": "Sanjay",
        "Course": "Python FastAPI",
        "topic": "FastAPI",
        "status": "In Progress"    
    }    

@app.get('/course') 
def course():
    return [
        {
            "id":1,
            "name:":"python basics",
            "duration":"1 week"
        },
        {
            "id":2,
            "name:":"python advanced",
            "duration":"2 week"
        },
        {
            "id":3,
            "name:":"python expert",
            "duration":"3 week"
        }
    ]   



@app.get('/students')
def students():
    return [
        {
            "id":1,
            "name":"Manisha",
            "age":22,
            "course":"Python FastAPI"
        },
        {
            "id":2,
            "name":"Sanjay",
            "age":25,
            "course":"Python FastAPI"
        },
        {
            "id":3,
            "name":"Ramesh",
            "age":24,
            "course":"Python FastAPI"
        }
    ]



@app.get('/students/{student_id}')
def get_student_by_id(student_id:int):
    return {
        "student_id": student_id,
        "message": "Learning Dynamic URLs"
    }




@app.get('/course/{course_id}') 
def get_course_by_id(course_id:str):
    return {
        "course_id": course_id,
        "message": "Learning Dynamic URLs"
    }
    
@app.get("/book/{book_id}/author/{author_id}")
def get_book_author(book_id: int, author_id: int):
    return {
        "book_id": book_id,
        "author_id": author_id
    }



@app.get('/students/{student_id}/courses/{course_name}')
def get_student_course(student_id:int,course_name:str):
    return {
        "student_id": student_id,
        "course_name": course_name
    }
   