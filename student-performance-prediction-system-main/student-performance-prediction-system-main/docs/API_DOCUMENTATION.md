# 📡 API DOCUMENTATION
## Student Performance Prediction System

**Base URL:** `http://localhost:8000`  
**Framework:** Flask 2.3  
**Authentication:** None (local development)

---

## 📚 Table of Contents

1. [Overview](#overview)
2. [Data Routes](#data-routes)
3. [Model Routes](#model-routes)
4. [Prediction Routes](#prediction-routes)
5. [Feedback Routes](#feedback-routes)
6. [Error Handling](#error-handling)
7. [Response Formats](#response-formats)

---

## 1. Overview

### Base URL
```
http://localhost:8000
```

### Content Types
- **Request:** `application/json`, `multipart/form-data`, `application/x-www-form-urlencoded`
- **Response:** `application/json`, `text/html`

### HTTP Methods
- `GET` - Retrieve data
- `POST` - Create/submit data
- `PUT` - Update data (not currently used)
- `DELETE` - Delete data (not currently used)

---

## 2. Data Routes

### 2.1 Upload Data

**Endpoint:** `/upload`  
**Method:** `GET`, `POST`  
**Description:** Upload student data CSV or Excel file

#### GET Request
```http
GET /upload HTTP/1.1
Host: localhost:8000
```

**Response:** HTML page with upload form

#### POST Request
```http
POST /upload HTTP/1.1
Host: localhost:8000
Content-Type: multipart/form-data

file: <CSV or Excel file>
```

**Parameters:**
| Name | Type | Required | Description |
|------|------|----------|-------------|
| file | File | Yes | CSV or Excel file (.csv, .xlsx, .xls) |

**Success Response:**
```http
HTTP/1.1 302 Found
Location: /data-preview/<filename>
```

**Error Response:**
```json
{
  "error": "Invalid file type. Allowed: csv, xlsx, xls",
  "status": 400
}
```

---

### 2.2 Preview Data

**Endpoint:** `/data-preview/<filename>`  
**Method:** `GET`  
**Description:** Preview uploaded data with statistics and validation

#### Request
```http
GET /data-preview/student_data.csv HTTP/1.1
Host: localhost:8000
```

**URL Parameters:**
| Name | Type | Description |
|------|------|-------------|
| filename | string | Name of uploaded file |

**Response:** HTML page with:
- Statistics cards (rows, columns, missing values, duplicates)
- Validation results
- Data table (first 10 rows)
- Column list

---

### 2.3 Process Data

**Endpoint:** `/process-data/<filename>`  
**Method:** `POST`  
**Description:** Clean and process uploaded data

#### Request
```http
POST /process-data/student_data.csv HTTP/1.1
Host: localhost:8000
```

**Processing Steps:**
1. Load raw data
2. Clean data (remove duplicates, handle missing values)
3. Create engineered features
4. Save to `data/processed/`

**Success Response:**
```http
HTTP/1.1 302 Found
Location: /train-model/processed_student_data.csv
```

---

## 3. Model Routes

### 3.1 Train Model Page

**Endpoint:** `/train-model/<filename>`  
**Method:** `GET`  
**Description:** Display model training interface

#### Request
```http
GET /train-model/processed_student_data.csv HTTP/1.1
Host: localhost:8000
```

**Response:** HTML page with training interface

---

### 3.2 Train Model API

**Endpoint:** `/train-model-api/<filename>`  
**Method:** `POST`  
**Description:** Train Random Forest model on processed data

#### Request
```http
POST /train-model-api/processed_student_data.csv HTTP/1.1
Host: localhost:8000
Content-Type: application/json
```

**Response:**
```json
{
  "success": true,
  "metrics": {
    "accuracy": 0.8523,
    "precision": 0.8456,
    "recall": 0.8412,
    "f1_score": 0.8434
  },
  "model_path": "models/student_performance_model.pkl",
  "features": [
    "age",
    "attendance_rate",
    "study_hours_per_week",
    "previous_grade",
    "assignment_score",
    "test_score"
  ]
}
```

**Error Response:**
```json
{
  "error": "Target column not found",
  "status": 400
}
```

---

## 4. Prediction Routes

### 4.1 Prediction Form

**Endpoint:** `/predict`  
**Method:** `GET`  
**Description:** Display prediction form

#### Request
```http
GET /predict HTTP/1.1
Host: localhost:8000
```

**Response:** HTML form for student data input

---

### 4.2 Make Prediction

**Endpoint:** `/predict`  
**Method:** `POST`  
**Description:** Predict student performance

#### Request
```http
POST /predict HTTP/1.1
Host: localhost:8000
Content-Type: application/x-www-form-urlencoded

student_id=S001&age=16&attendance_rate=85.5&study_hours_per_week=10&previous_grade=75&assignment_score=80&test_score=78
```

**Form Parameters:**
| Name | Type | Required | Range | Description |
|------|------|----------|-------|-------------|
| student_id | string | Yes | - | Unique student identifier |
| age | integer | Yes | 10-25 | Student age |
| attendance_rate | float | Yes | 0-100 | Attendance percentage |
| study_hours_per_week | float | Yes | 0-168 | Weekly study hours |
| previous_grade | float | Yes | 0-100 | Previous semester grade |
| assignment_score | float | Yes | 0-100 | Assignment average |
| test_score | float | Yes | 0-100 | Test average |

**Success Response:** HTML results page with:
```json
{
  "student_id": "S001",
  "predicted_category": "Excellent",
  "confidence": 87.5,
  "predicted_grade": 85.3
}
```

**Prediction Categories:**
- **Excellent**: 75-100%
- **Average**: 50-75%
- **At Risk**: 0-50%

---

## 5. Feedback Routes

### 5.1 Submit Feedback

**Endpoint:** `/api/feedback`  
**Method:** `POST`  
**Description:** Submit educator feedback on prediction

#### Request
```http
POST /api/feedback HTTP/1.1
Host: localhost:8000
Content-Type: application/json

{
  "student_id": "S001",
  "predicted_category": "Excellent",
  "confidence": 87.5,
  "accuracy": "accurate",
  "actual_category": "Excellent",
  "actual_grade": 90.0,
  "comments": "Student performed as expected"
}
```

**Request Body:**
| Field | Type | Required | Values | Description |
|-------|------|----------|--------|-------------|
| student_id | string | Yes | - | Student identifier |
| predicted_category | string | Yes | At Risk/Average/Excellent | Model's prediction |
| confidence | float | Yes | 0-100 | Prediction confidence |
| accuracy | string | Yes | accurate/inaccurate/partial | Feedback rating |
| actual_category | string | No | At Risk/Average/Excellent | Actual performance |
| actual_grade | float | No | 0-100 | Actual grade achieved |
| comments | string | No | - | Additional notes |

**Success Response:**
```json
{
  "success": true,
  "message": "Feedback recorded successfully"
}
```

**Error Response:**
```json
{
  "success": false,
  "error": "Invalid data format",
  "status": 400
}
```

---

### 5.2 Feedback History

**Endpoint:** `/feedback-history`  
**Method:** `GET`  
**Description:** View all feedback entries with statistics

#### Request
```http
GET /feedback-history HTTP/1.1
Host: localhost:8000
```

**Response:** HTML page with:
- Statistics dashboard (total, accurate, inaccurate, partial)
- Feedback table (all entries)
- Retraining button

---

### 5.3 Retrain Model

**Endpoint:** `/retrain-model`  
**Method:** `POST`  
**Description:** Retrain model using feedback data

#### Request
```http
POST /retrain-model HTTP/1.1
Host: localhost:8000
Content-Type: application/json
```

**Requirements:**
- Minimum 10 feedback entries with actual values

**Success Response:**
```json
{
  "success": true,
  "message": "Model retrained with 15 feedback entries",
  "entries_used": 15
}
```

**Error Response:**
```json
{
  "error": "Need at least 10 feedback entries with actual values. Currently have 5",
  "status": 400
}
```

---

## 6. Error Handling

### Standard Error Response
```json
{
  "error": "Error message here",
  "status": 400
}
```

### HTTP Status Codes

| Code | Meaning | When Used |
|------|---------|-----------|
| 200 | OK | Successful GET request |
| 201 | Created | Successful POST creation |
| 302 | Found | Redirect after successful action |
| 400 | Bad Request | Invalid input data |
| 404 | Not Found | Resource not found |
| 500 | Internal Server Error | Server-side error |

### Common Errors

**File Upload Errors:**
```json
{
  "error": "No file uploaded",
  "status": 400
}
```

**Model Not Found:**
```json
{
  "error": "No trained model found. Please train a model first.",
  "status": 400
}
```

**Invalid Data:**
```json
{
  "error": "Missing required field: age",
  "status": 400
}
```

---

## 7. Response Formats

### JSON Response Format
```json
{
  "success": true|false,
  "data": {...},
  "error": "error message",
  "message": "success message"
}
```

### HTML Response
All GET requests return HTML pages with Bootstrap 5 styling.

---

## 8. Rate Limiting

**Currently:** No rate limiting implemented  
**Recommended:** 100 requests/minute per IP for production

---

## 9. Testing the API

### Using cURL

**Upload File:**
```bash
curl -X POST \
  -F "file=@student_data.csv" \
  http://localhost:8000/upload
```

**Make Prediction:**
```bash
curl -X POST \
  -d "student_id=S001&age=16&attendance_rate=85&study_hours_per_week=10&previous_grade=75&assignment_score=80&test_score=78" \
  http://localhost:8000/predict
```

**Submit Feedback:**
```bash
curl -X POST \
  -H "Content-Type: application/json" \
  -d '{
    "student_id": "S001",
    "predicted_category": "Excellent",
    "confidence": 87.5,
    "accuracy": "accurate",
    "actual_category": "Excellent",
    "actual_grade": 90.0,
    "comments": "Good prediction"
  }' \
  http://localhost:8000/api/feedback
```

### Using Python Requests
```python
import requests

# Upload file
files = {'file': open('student_data.csv', 'rb')}
response = requests.post('http://localhost:8000/upload', files=files)

# Make prediction
data = {
    'student_id': 'S001',
    'age': 16,
    'attendance_rate': 85.5,
    'study_hours_per_week': 10,
    'previous_grade': 75,
    'assignment_score': 80,
    'test_score': 78
}
response = requests.post('http://localhost:8000/predict', data=data)

# Submit feedback
feedback = {
    'student_id': 'S001',
    'predicted_category': 'Excellent',
    'confidence': 87.5,
    'accuracy': 'accurate',
    'actual_category': 'Excellent',
    'actual_grade': 90.0
}
response = requests.post(
    'http://localhost:8000/api/feedback',
    json=feedback
)
```

---

## 10. Complete Route List

| Route | Method | Purpose |
|-------|--------|---------|
| `/` | GET | Home page |
| `/upload` | GET, POST | Upload data |
| `/data-preview/<filename>` | GET | Preview data |
| `/process-data/<filename>` | POST | Process data |
| `/train-model/<filename>` | GET | Training interface |
| `/train-model-api/<filename>` | POST | Train model |
| `/predict` | GET, POST | Make prediction |
| `/api/feedback` | POST | Submit feedback |
| `/feedback-history` | GET | View feedback |
| `/retrain-model` | POST | Retrain model |
| `/dashboard` | GET | Analytics dashboard |




