from pydantic import BaseModel

class Student(BaseModel):
    name: str
    age: int
    grade: str

new_student = Student(name="John Doe", age=20, grade="A")

student = Student(**new_student)

print(student.name) 


