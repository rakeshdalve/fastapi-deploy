from fastapi import FastAPI

app = FastAPI()

@app.get('/home/')

def home():
    return{'hellow':'welcome to fast api'}

@app.post('/home/')
def home(name:str,age:int,city:str):
    return{"name ":name,"age ":age,"city":city}

@app.put('/student_update/')
def student_update(roll_no:int):
    return {'detail':"student update successfully"}

@app.patch('/student_update/')
def student_update(roll_no:int):
    return {'detail':"partially update successfully"}

@app.options('/')
def student_update():
    return {'detail':"option method called"}

@app.head('/')
def student_update():
    return {"head":'methhos call'}