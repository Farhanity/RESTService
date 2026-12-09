from fastapi import FastAPI

app = FastAPI()

@app.get('/hello')
def hello():
    return {'message': 'hello world!'}

@app.get('/user/{user_id}')
def get_user(user_id: int):
    return {'message': f'hello, {user_id}'}