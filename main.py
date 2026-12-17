from fastapi import FastAPI, Form, File, UploadFile
from fastapi.requests import Request
from pydantic import BaseModel
from typing import Annotated

app = FastAPI()

class FormRequestSchema(BaseModel):
    username:str
    age:int
    profile:Annotated[UploadFile,File()]
    # video:Annotated[bytes,File()]

@app.post("/register")
async def register_user(form_data:Annotated[FormRequestSchema,Form()]):
    # print(form_data.profile)
    profile = form_data.profile
    upload_file_name = profile.filename
    with open(f"uploads/{upload_file_name}","wb") as copy:
        data = await profile.read()
        copy.write(data)

    return "Reqeust received"