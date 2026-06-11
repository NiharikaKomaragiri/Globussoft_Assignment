# Globussoft Assignment

## Candidate

Komaragiri Niharika

---

# Task 1: Amazon Product Scraper

## Objective

Scrape laptop product information from Amazon India and store the results in a timestamped CSV file.

## Extracted Information

* Product Title
* Price
* Rating
* Product Image URL
* Ad / Organic Result

## Technologies Used

* Python
* Requests
* BeautifulSoup
* Pandas

## Run

```bash
python amazon_scraper.py
```

## Output

A CSV file is generated automatically with a timestamp:

```text
amazon_laptops_YYYYMMDD_HHMMSS.csv
```

---

# Task 2: Face Authentication API

## Objective

Build a FastAPI service that verifies whether two uploaded face images belong to the same person.

## Features

* Accepts two face images
* Detects faces
* Extracts face embeddings using FaceNet (DeepFace)
* Computes similarity score
* Returns verification result
* Returns bounding boxes for detected faces

## Technologies Used

* FastAPI
* DeepFace
* OpenCV
* TensorFlow

## Project Files

### train.py

Loads and initializes the FaceNet model.

### predict.py

Contains the face verification function.

### app.py

FastAPI service implementation.

## Run API

```bash
uvicorn app:app --reload
```

## API Documentation

Open:

```text
http://127.0.0.1:8000/docs
```

## Sample Response

```json
{
  "verification_result": "same person",
  "similarity_score": 0.32,
  "bounding_boxes_image1": [],
  "bounding_boxes_image2": []
}
```

---

# Folder Structure

```text
Globussoft_Assignment/
│
├── Task1/
│   ├── amazon_scraper.py
│   ├── amazon_laptops_timestamp.csv
│   └── requirements.txt
│
├── Task2/
│   ├── app.py
│   ├── train.py
│   ├── predict.py
│   ├── requirements.txt
│   └── sample_images/
│
└── README.md
```
