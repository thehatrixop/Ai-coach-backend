from fastapi import APIRouter, UploadFile, File
import os
from app.rag.dynamic_ingest import create_index
from app.db.database import SessionLocal
from app.db.models import File as FileModel

router = APIRouter()

UPLOAD_DIR = "app/data/uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)

@router.post("/upload")
async def upload_file(file: UploadFile = File(...), user_id: int = 1):
    db = SessionLocal()

    try:
        # Save file
        file_path = os.path.join(UPLOAD_DIR, file.filename)

        with open(file_path, "wb") as f:
            f.write(await file.read())

        # Create FAISS index
        index_path = create_index(file_path, str(user_id))

        # Save metadata in DB
        new_file = FileModel(
            user_id=user_id,
            file_name=file.filename,
            file_path=file_path,
            index_path=index_path
        )

        db.add(new_file)
        db.commit()

        return {
            "message": "File uploaded and linked to user",
            "file_name": file.filename
        }

    except Exception as e:
        return {"error": str(e)}