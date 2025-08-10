import string
from fastapi import FastAPI


app = FastAPI()

#dictionary for DB
user_db = {

    1: {"name" : "mustafa" , "age" : 28},
    2: {"name": "kamaal" , "age": 12},
    3: {"name": "mk", "age": 30}
}



@app.put("/users/user/{user_id}")
def user_update(user_id:int, new_name: str, new_age:int ):
    if user_id in user_db:
        user_db[user_id]["name"] = new_name
        user_db[user_id]["age"] = new_age
        print(user_db)
        return {
            "message": "Updated succesfully"
        }

    else:
        return {"message": "user id not found in database"}


@app.delete("/user_db/data/delete/{user_id}")    
def delete_user(user_id:int):
    if user_id in user_db:
        del user_db[user_id]
        print(user_db)
        return {"message": "User deleted successfully"}
    else:
        return {"message": "User not found"}