from fastapi import APIRouter
from pydantic import BaseModel

router = APIRouter(tags=['Statistics'])

class Person(BaseModel):
    name: str
    age: int

@router.post('/person')
def print_person(person: Person):
    return {
        'message': f'Hello, {person.name}',
        'age': f'Your age is {person.age}'
    }
