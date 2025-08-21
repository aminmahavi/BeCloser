from fastapi import FastAPI
from pydantic import BaseModel


app = FastAPI()

#مدل داده های ثبت نام
class UserSignUp(BaseModel):
    name: str
    email: str

#دیتابیس موقت (لیست حافظه ای)
users_db = []

@app.get("/")
def read_root():
    return {"message": "Hello BeCloser"}

# API ثبت کاربر
@app.post("/signup")
def signup(user: UserSignUp):
    #ذخیره کاربر در دیتابیس موقت
    users_db.append(user.dict())
    return {"message": "User registered successfully", "user": user}
