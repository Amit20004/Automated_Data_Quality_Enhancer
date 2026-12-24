from fastapi import UploadFile, HTTPException
from pydantic import BaseModel
from typing import List
from pathlib import Path
import pandas as pd
ALLOWED_TYPE = [
        "application/pdf",
        "application/msword",
        "application/vnd.openxmlformats-officedocument.wordprocessingml.document",
        "text/csv"
    ]
MAX_SIZE = 10 * 1024 * 1024 # 10 mb

UPLOAD_DIR = Path("uploads")
UPLOAD_DIR.mkdir(exist_ok = True)
UPLOAD_CLEAN_DIR = Path("clean_uploads")
UPLOAD_CLEAN_DIR.mkdir(exist_ok = True)

async def validate(
            file:UploadFile,
            allowed_types : List[str] = ALLOWED_TYPE,
            max_size : int = MAX_SIZE
    )-> bytes :

        if file.content_type not in allowed_types:
            raise HTTPException(
                status_code = 400,
                detail= f"file type is not allowed. It must be {','.join(allowed_types)}"
            )
        content = await file.read()

        if len(content) > max_size:
            raise HTTPException(
                status_code=400,
                detail=f"file size exceed the max size {max_size}"
            )

        await file.seek(0)
        return content;

class Service:
    async def upload_file(self, file: UploadFile):

        content = await validate(file)

        file_path = UPLOAD_DIR / file.filename

        with open(file_path, "wb") as f:
            f.write(content)

        # Read CSV
        df = pd.read_csv(file_path)

        # Calculate mode
        mode_value = df.mode().iloc[0]

        # Replace missing values
        df.fillna(mode_value, inplace=True)

        # Save cleaned file
        cleaned_filepath_dataset = (
            UPLOAD_CLEAN_DIR / f"cleaned_{file.filename}"
        )

        df.to_csv(cleaned_filepath_dataset, index=False)

        return {
            "file_name": file.filename,
            "total_rows": len(df),
            "columns": df.columns.tolist(),
            "data": df.head(5).to_dict(orient="records")
        }