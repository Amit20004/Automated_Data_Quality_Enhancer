from fastapi import FastAPI, UploadFile, File
from db import db_connection
from pydantic import BaseModel
from typing import List

app = FastAPI()

conn = db_connection()
print(conn)

@app.get('/')
async def get_home():
    return {"message": "Hi this is the homepage"}

@app.post('/upload')
async def upload_file(upload_file: UploadFile = File(...)):
    content = await upload_file.read()
    print(content)

    return {
        "filename": upload_file.filename,
        "message": "File uploaded successfully"
    }