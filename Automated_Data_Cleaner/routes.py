from fastapi import FastAPI, UploadFile, HTTPException, File, APIRouter
from pydantic import BaseModel
from typing import List
from service import Service
router = APIRouter();

service = Service();
@router.post('/upload-file')
async def upload_file(file: UploadFile = File(...)):

    result = await service.upload_file(file)

    return {
        "message": "File uploaded successfully",
        "filename": result
    }