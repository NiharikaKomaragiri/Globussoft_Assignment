from fastapi import FastAPI, UploadFile, File
from deepface import DeepFace
from predict import verify_faces
import shutil
import os
import cv2

app = FastAPI(title="Face Authentication API")

def detect_faces(image_path):
    img = cv2.imread(image_path)

    face_cascade = cv2.CascadeClassifier(
        cv2.data.haarcascades +
        "haarcascade_frontalface_default.xml"
    )

    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    faces = face_cascade.detectMultiScale(
        gray,
        scaleFactor=1.1,
        minNeighbors=5
    )

    boxes = []

    for (x, y, w, h) in faces:
        boxes.append({
            "x": int(x),
            "y": int(y),
            "w": int(w),
            "h": int(h)
        })

    return boxes


@app.post("/verify")
async def verify_api(
    image1: UploadFile = File(...),
    image2: UploadFile = File(...)
):

    os.makedirs("temp", exist_ok=True)

    path1 = f"temp/{image1.filename}"
    path2 = f"temp/{image2.filename}"

    with open(path1, "wb") as buffer:
        shutil.copyfileobj(image1.file, buffer)

    with open(path2, "wb") as buffer:
        shutil.copyfileobj(image2.file, buffer)
    result = verify_faces(path1, path2)

    return {
        "verification_result":
            "same person"
            if result["verified"]
            else "different person",

        "similarity_score": float(result["distance"]),

        "bounding_boxes_image1":
            detect_faces(path1),

        "bounding_boxes_image2":
            detect_faces(path2)
    }