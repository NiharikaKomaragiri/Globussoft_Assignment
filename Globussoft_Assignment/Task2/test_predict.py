from predict import verify_faces

result = verify_faces(
    "sample_images/face1.jpg",
    "sample_images/face2.jpg"
)

print(result)