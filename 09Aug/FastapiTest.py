from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def add(a,b):
    return int(a)+int(b)    #or while passing paramter in method name do like a:int, b:int
    print(add(3,6))