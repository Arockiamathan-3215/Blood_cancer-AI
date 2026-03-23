from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.middleware.cors import CORSMiddleware
import os, shutil, uuid
from ..src.predictor import predict

app = FastAPI(title="Blood Cancer AI API")

# CORS (allow frontend)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # change in production
    allow_methods=["*"],
    allow_headers=["*"],
)

# Temp folder
TEMP_DIR = "temp"
os.makedirs(TEMP_DIR, exist_ok=True)


# Health check endpoint (important for deployment)
@app.get("/")
def home():
    return {"message": "Blood Cancer AI API Running 🚀"}


# Prediction endpoint
@app.post("/predict")
async def predict_api(file: UploadFile = File(...)):
    try:
        # Validate file type
        if not file.content_type.startswith("image/"):
            raise HTTPException(status_code=400, detail="Only image files allowed")

        # Unique filename
        filename = f"{uuid.uuid4()}.jpg"
        path = os.path.join(TEMP_DIR, filename)

        # Save file
        with open(path, "wb") as f:
            shutil.copyfileobj(file.file, f)

        # Prediction
        result = predict(path)

        # Cleanup
        os.remove(path)

        return {
            "status": "success",
            "data": result
        }

    except Exception as e:
        # Cleanup if error
        if os.path.exists(path):
            os.remove(path)

        raise HTTPException(status_code=500, detail=str(e))