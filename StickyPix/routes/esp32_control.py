from fastapi import APIRouter, File, UploadFile, Form, HTTPException
from fastapi.responses import JSONResponse
import aiofiles

router = APIRouter()

@router.post("/upload-image/")
async def upload_image(file: UploadFile = File(...)):
    async with aiofiles.open(f'tmp/{file.filename}', 'wb') as out_file:
        content = await file.read()
        await out_file.write(content)

    return {"filename": file.filename}

@router.post("/display-text/")
async def display_text(text: str = Form(...)):
    return {"text": text}
