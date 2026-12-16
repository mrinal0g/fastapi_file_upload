from fastapi import FastAPI, Form, UploadFile, File
from fastapi.responses import HTMLResponse, JSONResponse, PlainTextResponse, FileResponse
from fastapi.templating import Jinja2Templates
from fastapi.requests import Request
from starlette.staticfiles import StaticFiles
from typing import Annotated
from pydantic import BaseModel

class RegisterForm(BaseModel):
    username:str
    age:int
    profile:Annotated[UploadFile, File()]
    

# Annotated takes 2 inputs - Type, Object
# Annotated is a validation class where it takes
# 2 inputs


static_files = StaticFiles(directory="static")

app = FastAPI()

app.mount(
    "/static",
    static_files,
    name="static")

templates = Jinja2Templates(directory="html_files")

products = [
    {
        "id":1,
        "name":"iphone 17",
        "price":"100000",
        "specs":"12GB RAM, 256GB Storage"
    },
    {
        "id":2,
        "name":"Samsung S26",
        "price":"80000",
        "specs":"12GB RAM, 256GB Storage"
    }
]

@app.get("/")
def home(req:Request):
    reponse = templates.TemplateResponse(
        request=req,
        name="home.html"
    )
    return reponse

@app.get("/about")
def about(req:Request):
    return templates.TemplateResponse(
        request=req,
        name="about.html"
    )

@app.get("/register")
def register(req:Request):
    return templates.TemplateResponse(
        request=req,
        name="register.html"
    )

@app.post("/register")
async def handle_register(form_data:Annotated[RegisterForm,Form()]):
    print(form_data)
    print(form_data.profile.filename)
    profile = form_data.profile
    binary = await profile.read()
    print(binary)
    with open("copy.jpg",'wb+') as copy:
        copy.write(binary)
    # print("Username",form_data.username)
    print(type(form_data))
    # print(form_data.profile)
    # print()
    return "Form submitted"