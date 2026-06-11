from deepface import DeepFace

def verify_faces(img1_path, img2_path):

    result = DeepFace.verify(
        img1_path=img1_path,
        img2_path=img2_path,
        model_name="Facenet",
        enforce_detection=False
    )

    return {
        "verified": result["verified"],
        "distance": float(result["distance"])
    }