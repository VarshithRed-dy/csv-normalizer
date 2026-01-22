from fastapi import APIRouter, UploadFile, File
import shutil
import os
from app.processor import process_csv
from app.validator import validate_dataframe
from app.logger import logger

router = APIRouter()


@router.post("/upload")
async def upload_csv(file: UploadFile = File(...)):
    os.makedirs("data/raw", exist_ok=True)
    os.makedirs("data/processed", exist_ok=True)

    raw_path = f"data/raw/{file.filename}"

    with open(raw_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    df = process_csv(raw_path)
    errors = validate_dataframe(df)

    processed_path = f"data/processed/processed_{file.filename}"
    df.to_csv(processed_path, index=False)

    logger.info(f"File processed: {file.filename}")

    return {
        "rows": df.shape[0],
        "columns": df.shape[1],
        "errors": errors,
        "output_file": processed_path
    }
