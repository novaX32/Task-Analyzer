from fastapi import FastAPI

app=FastAPI()

@app.get("/")
def read_root():
    return{"message":"Im OptimusPrim"}

@app.get("/message")
def read_message():
    return{"message":"Whats is up"}

@app.post("/post")
def whats_msg(data):
    return{"message":data}

@app.post("/create")
def create_item(item:dict):
    return{"User Created":item}

@app.post("/users/{user_id}")
def read_user(user_id:int):
    return{"user_id":user_id}

@app.post("/users/{id}/{msg}")
def read_user_msg(id:int,msg:str):
    return{"User ID":id, "Message":msg}