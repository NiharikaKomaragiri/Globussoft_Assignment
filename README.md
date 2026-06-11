# Globussoft Assignment

## Candidate Details

**Name:** Komaragiri Niharika

---

# Task 1: Amazon Product Scraper

## Objective

Scrape laptop product information from Amazon India and store the results in a timestamped CSV file.

## Extracted Fields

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

## How to Run

```bash
python amazon_scraper.py
```

## Output

The script generates a CSV file with a timestamp:

```text
amazon_laptops_YYYYMMDD_HHMMSS.csv
```

---

# Task 2: Face Authentication API

## Objective

Build a FastAPI service that verifies whether two uploaded face images belong to the same person.

## Features

* Accepts two face images
* Detects faces in both images
* Extracts face embeddings using FaceNet (DeepFace)
* Computes similarity score
* Returns verification result (same person / different person)
* Returns bounding boxes of detected faces

## Technologies Used

* FastAPI
* DeepFace
* OpenCV
* TensorFlow

## Project Files

### train.py

Loads and initializes the FaceNet model.

### predict.py

Contains the face verification logic.

### app.py

FastAPI application for face authentication.

## Install Dependencies

```bash
pip install -r requirements.txt
```

## Run the API

```bash
uvicorn app:app --reload
```

## API Documentation

Open in browser:

```text
http://127.0.0.1:8000/docs
```

## Sample Response

```json
{
  "verification_result": "same person",
  "similarity_score": 0.32,
  "bounding_boxes_image1": [
    {
      "x": 120,
      "y": 80,
      "w": 150,
      "h": 150
    }
  ],
  "bounding_boxes_image2": [
    {
      "x": 118,
      "y": 79,
      "w": 152,
      "h": 152
    }
  ]
}
```

---

# Repository Structure

```text
Globussoft_Assignment/
│
├── README.md
│
├── Task1/
│   ├── amazon_scraper.py
│   ├── amazon_laptops_timestamp.csv
│   └── requirements.txt
│
└── Task2/
    ├── app.py
    ├── train.py
    ├── predict.py
    ├── test_predict.py
    ├── requirements.txt
    └── sample_images/
```
