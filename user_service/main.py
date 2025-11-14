from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

class User(BaseModel):
    username:str
    email:str
    password:str

db_user = {}

@app.post("/register-user")
def register_user(request:User):
    if request.username in db_user:
        raise HTTPException(status_code=403, detail="username already exist")
    db_user[request.username] = request 
    print(type(db_user))
    for db in db_user:
        print(db)
    return {"message":"user created succesfully"}

@app.post('/user-login')
def user_login(request:User):
    print( db_user[request.username].password)
    if not request.username in db_user or db_user[request.username].password != request.password:
        raise HTTPException(status_code=400, detail="invalid credential")
    return {"message":"login sucessfull"}
