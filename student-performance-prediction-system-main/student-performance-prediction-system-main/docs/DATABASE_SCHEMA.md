# 🗄️ DATABASE SCHEMA
## Student Performance Prediction System

**Database:** MySQL 8.0+ / SQLite 3  

---

## 📚 Table of Contents

1. [Overview](#overview)
2. [Database Configuration](#database-configuration)
3. [Tables](#tables)
4. [Relationships](#relationships)
5. [Indexes](#indexes)
6. [Sample Queries](#sample-queries)

---

## 1. Overview

### Database Options

The system supports two database options:

1. **MySQL** (Recommended for production)
   - Multi-user support
   - Better performance for large datasets
   - Concurrent access

2. **SQLite** (Development/Testing)
   - File-based, no server needed
   - Easy setup
   - Single-user

### Entity Relationship

```
students (1) ──── (N) predictions
    │
    └──── (N) feedback
```

---

## 2. Database Configuration

### MySQL Configuration

**File:** `config/database_config.py`

```python
DATABASE_CONFIG = {
    'host': 'localhost',
    'port': 3306,
    'user': 'student_pred_user',
    'password': 'your_secure_password',
    'database': 'student_performance_db',
    'charset': 'utf8mb4'
}
```

### Connection String
```
mysql://student_pred_user:password@localhost:3306/student_performance_db
```

---

## 3. Tables

### 3.1 Students Table

**Purpose:** Store student demographic and academic information

#### Schema

```sql
CREATE TABLE students (
    id INT AUTO_INCREMENT PRIMARY KEY,
    student_id VARCHAR(50) UNIQUE NOT NULL,
    
    -- Demographics
    age INT,
    gender VARCHAR(10),
    
    -- Academic Performance
    attendance_rate DECIMAL(5,2),
    study_hours_per_week DECIMAL(5,2),
    previous_grade DECIMAL(5,2),
    assignment_score DECIMAL(5,2),
    test_score DECIMAL(5,2),
    final_grade DECIMAL(5,2),
    
    -- Parental Information
    parental_education VARCHAR(50),
    parental_support VARCHAR(20),
    
    -- Additional Factors
    extracurricular_activities VARCHAR(10),
    internet_access VARCHAR(10),
    
    -- Metadata
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    
    -- Constraints
    CHECK (age BETWEEN 10 AND 25),
    CHECK (attendance_rate BETWEEN 0 AND 100),
    CHECK (study_hours_per_week BETWEEN 0 AND 168),
    CHECK (previous_grade BETWEEN 0 AND 100),
    CHECK (assignment_score BETWEEN 0 AND 100),
    CHECK (test_score BETWEEN 0 AND 100),
    CHECK (final_grade BETWEEN 0 AND 100),
    CHECK (gender IN ('Male', 'Female', 'Other')),
    CHECK (parental_education IN ('None', 'Primary', 'Secondary', 'Higher')),
    CHECK (parental_support IN ('Low', 'Medium', 'High')),
    CHECK (extracurricular_activities IN ('Yes', 'No')),
    CHECK (internet_access IN ('Yes', 'No'))
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;
```

#### Columns

| Column | Type | Nullable | Default | Description |
|--------|------|----------|---------|-------------|
| id | INT | NO | AUTO_INCREMENT | Primary key |
| student_id | VARCHAR(50) | NO | - | Unique student identifier |
| age | INT | YES | NULL | Student age (10-25) |
| gender | VARCHAR(10) | YES | NULL | Male/Female/Other |
| attendance_rate | DECIMAL(5,2) | YES | NULL | Attendance % (0-100) |
| study_hours_per_week | DECIMAL(5,2) | YES | NULL | Weekly study hours (0-168) |
| previous_grade | DECIMAL(5,2) | YES | NULL | Previous semester grade (0-100) |
| assignment_score | DECIMAL(5,2) | YES | NULL | Assignment average (0-100) |
| test_score | DECIMAL(5,2) | YES | NULL | Test average (0-100) |
| final_grade | DECIMAL(5,2) | YES | NULL | Final grade (0-100) |
| parental_education | VARCHAR(50) | YES | NULL | Parent education level |
| parental_support | VARCHAR(20) | YES | NULL | Low/Medium/High |
| extracurricular_activities | VARCHAR(10) | YES | NULL | Yes/No |
| internet_access | VARCHAR(10) | YES | NULL | Yes/No |
| created_at | TIMESTAMP | NO | CURRENT_TIMESTAMP | Record creation time |
| updated_at | TIMESTAMP | NO | CURRENT_TIMESTAMP | Last update time |

#### Sample Data

```sql
INSERT INTO students VALUES
(1, 'S001', 16, 'Male', 85.50, 10.00, 75.00, 80.00, 78.00, 82.00, 
 'Higher', 'High', 'Yes', 'Yes', NOW(), NOW()),
(2, 'S002', 17, 'Female', 92.00, 15.00, 88.00, 90.00, 85.00, 90.00,
 'Higher', 'High', 'Yes', 'Yes', NOW(), NOW()),
(3, 'S003', 15, 'Male', 78.00, 8.00, 65.00, 70.00, 68.00, 70.00,
 'Secondary', 'Medium', 'No', 'Yes', NOW(), NOW());
```

---

### 3.2 Predictions Table

**Purpose:** Store all predictions made by the model

#### Schema

```sql
CREATE TABLE predictions (
    id INT AUTO_INCREMENT PRIMARY KEY,
    student_id VARCHAR(50) NOT NULL,
    
    -- Prediction Results
    predicted_category VARCHAR(20) NOT NULL,
    predicted_grade DECIMAL(5,2),
    confidence DECIMAL(5,2),
    
    -- Model Information
    model_version VARCHAR(20),
    model_type VARCHAR(50) DEFAULT 'RandomForest',
    features_used JSON,
    
    -- Metadata
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    prediction_date DATE DEFAULT (CURRENT_DATE),
    
    -- Foreign Key
    FOREIGN KEY (student_id) REFERENCES students(student_id)
        ON DELETE CASCADE
        ON UPDATE CASCADE,
    
    -- Constraints
    CHECK (predicted_category IN ('At Risk', 'Average', 'Excellent')),
    CHECK (predicted_grade BETWEEN 0 AND 100),
    CHECK (confidence BETWEEN 0 AND 100)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;
```

#### Columns

| Column | Type | Nullable | Description |
|--------|------|----------|-------------|
| id | INT | NO | Primary key |
| student_id | VARCHAR(50) | NO | Foreign key to students |
| predicted_category | VARCHAR(20) | NO | At Risk/Average/Excellent |
| predicted_grade | DECIMAL(5,2) | YES | Predicted grade (0-100) |
| confidence | DECIMAL(5,2) | YES | Confidence level (0-100) |
| model_version | VARCHAR(20) | YES | Model version used |
| model_type | VARCHAR(50) | YES | Algorithm type |
| features_used | JSON | YES | Features used in prediction |
| created_at | TIMESTAMP | NO | Prediction timestamp |
| prediction_date | DATE | NO | Prediction date |

#### Sample Data

```sql
INSERT INTO predictions VALUES
(1, 'S001', 'Excellent', 85.30, 87.50, 'v1.0.0', 'RandomForest',
 '["age", "attendance_rate", "study_hours_per_week"]', NOW(), CURDATE()),
(2, 'S002', 'Excellent', 92.10, 95.20, 'v1.0.0', 'RandomForest',
 '["age", "attendance_rate", "study_hours_per_week"]', NOW(), CURDATE());
```

---

### 3.3 Feedback Table

**Purpose:** Store educator feedback on predictions

#### Schema

```sql
CREATE TABLE feedback (
    id INT AUTO_INCREMENT PRIMARY KEY,
    student_id VARCHAR(50) NOT NULL,
    
    -- Prediction Information
    predicted_category VARCHAR(20) NOT NULL,
    predicted_grade DECIMAL(5,2),
    confidence DECIMAL(5,2),
    
    -- Feedback Information
    accuracy VARCHAR(20) NOT NULL,
    actual_category VARCHAR(20),
    actual_grade DECIMAL(5,2),
    comments TEXT,
    
    -- Educator Information
    educator_id VARCHAR(50),
    
    -- Metadata
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    feedback_date DATE DEFAULT (CURRENT_DATE),
    
    -- Foreign Key
    FOREIGN KEY (student_id) REFERENCES students(student_id)
        ON DELETE CASCADE
        ON UPDATE CASCADE,
    
    -- Constraints
    CHECK (predicted_category IN ('At Risk', 'Average', 'Excellent')),
    CHECK (actual_category IN ('At Risk', 'Average', 'Excellent', NULL)),
    CHECK (accuracy IN ('accurate', 'inaccurate', 'partial')),
    CHECK (predicted_grade BETWEEN 0 AND 100),
    CHECK (actual_grade BETWEEN 0 AND 100 OR actual_grade IS NULL),
    CHECK (confidence BETWEEN 0 AND 100)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;
```

#### Columns

| Column | Type | Nullable | Description |
|--------|------|----------|-------------|
| id | INT | NO | Primary key |
| student_id | VARCHAR(50) | NO | Foreign key to students |
| predicted_category | VARCHAR(20) | NO | Model's prediction |
| predicted_grade | DECIMAL(5,2) | YES | Predicted grade |
| confidence | DECIMAL(5,2) | YES | Prediction confidence |
| accuracy | VARCHAR(20) | NO | accurate/inaccurate/partial |
| actual_category | VARCHAR(20) | YES | Actual performance |
| actual_grade | DECIMAL(5,2) | YES | Actual grade achieved |
| comments | TEXT | YES | Educator notes |
| educator_id | VARCHAR(50) | YES | Educator identifier |
| created_at | TIMESTAMP | NO | Feedback timestamp |
| feedback_date | DATE | NO | Feedback date |

#### Sample Data

```sql
INSERT INTO feedback VALUES
(1, 'S001', 'Excellent', 85.30, 87.50, 'accurate', 'Excellent', 
 90.00, 'Student performed as expected', 'TEACHER001', NOW(), CURDATE()),
(2, 'S003', 'At Risk', 45.20, 78.30, 'inaccurate', 'Average', 
 65.00, 'Student improved significantly', 'TEACHER001', NOW(), CURDATE());
```

---

### 3.4 Models Table

**Purpose:** Track model versions and metadata

#### Schema

```sql
CREATE TABLE models (
    id INT AUTO_INCREMENT PRIMARY KEY,
    
    -- Model Information
    model_version VARCHAR(20) UNIQUE NOT NULL,
    model_type VARCHAR(50) NOT NULL,
    model_path VARCHAR(255) NOT NULL,
    
    -- Performance Metrics
    accuracy DECIMAL(5,4),
    precision_score DECIMAL(5,4),
    recall_score DECIMAL(5,4),
    f1_score DECIMAL(5,4),
    
    -- Training Information
    training_samples INT,
    features JSON,
    hyperparameters JSON,
    
    -- Status
    is_active BOOLEAN DEFAULT FALSE,
    
    -- Metadata
    trained_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    trained_by VARCHAR(50),
    
    -- Constraints
    CHECK (accuracy BETWEEN 0 AND 1),
    CHECK (precision_score BETWEEN 0 AND 1),
    CHECK (recall_score BETWEEN 0 AND 1),
    CHECK (f1_score BETWEEN 0 AND 1)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;
```

#### Sample Data

```sql
INSERT INTO models VALUES
(1, 'v1.0.0', 'RandomForest', 'models/student_performance_model.pkl',
 0.8523, 0.8456, 0.8412, 0.8434, 500,
 '["age", "attendance_rate", "study_hours_per_week"]',
 '{"n_estimators": 100, "random_state": 42}',
 TRUE, NOW(), 'system');
```

---

## 4. Relationships

### Entity Relationship Diagram (Text)

```
┌─────────────┐
│  students   │
│  (PK: id)   │
└──────┬──────┘
       │
       │ 1:N
       │
       ├──────────┐
       │          │
       ▼          ▼
┌─────────────┐  ┌─────────────┐
│ predictions │  │  feedback   │
│  (FK: s_id) │  │  (FK: s_id) │
└─────────────┘  └─────────────┘
```

### Relationship Definitions

1. **Students → Predictions** (One-to-Many)
   - One student can have multiple predictions over time
   - FK: `predictions.student_id` → `students.student_id`
   - ON DELETE CASCADE (delete predictions when student deleted)

2. **Students → Feedback** (One-to-Many)
   - One student can have multiple feedback entries
   - FK: `feedback.student_id` → `students.student_id`
   - ON DELETE CASCADE

3. **Models** (Standalone)
   - No direct relationships
   - Tracked via `model_version` in predictions

---

## 5. Indexes

### Primary Indexes

```sql
-- Already created with PRIMARY KEY constraint
-- students.id
-- predictions.id
-- feedback.id
-- models.id
```

### Unique Indexes

```sql
-- Students
CREATE UNIQUE INDEX idx_student_id ON students(student_id);

-- Models
CREATE UNIQUE INDEX idx_model_version ON models(model_version);
```

### Foreign Key Indexes

```sql
-- Predictions
CREATE INDEX idx_predictions_student ON predictions(student_id);
CREATE INDEX idx_predictions_date ON predictions(prediction_date);

-- Feedback
CREATE INDEX idx_feedback_student ON feedback(student_id);
CREATE INDEX idx_feedback_date ON feedback(feedback_date);
```

### Composite Indexes

```sql
-- For queries filtering by student and date range
CREATE INDEX idx_predictions_student_date 
    ON predictions(student_id, prediction_date);

CREATE INDEX idx_feedback_student_date 
    ON feedback(student_id, feedback_date);
```

---

## 6. Sample Queries

### 6.1 Student Queries

**Get student with all predictions:**
```sql
SELECT s.*, p.predicted_category, p.confidence, p.created_at
FROM students s
LEFT JOIN predictions p ON s.student_id = p.student_id
WHERE s.student_id = 'S001'
ORDER BY p.created_at DESC;
```

**Find at-risk students:**
```sql
SELECT DISTINCT s.student_id, s.age, s.attendance_rate, 
       p.predicted_category, p.confidence
FROM students s
INNER JOIN predictions p ON s.student_id = p.student_id
WHERE p.predicted_category = 'At Risk'
  AND p.confidence > 80
ORDER BY p.confidence DESC;
```

---

### 6.2 Prediction Queries

**Latest predictions:**
```sql
SELECT p.student_id, p.predicted_category, p.predicted_grade, 
       p.confidence, p.created_at
FROM predictions p
INNER JOIN (
    SELECT student_id, MAX(created_at) as latest
    FROM predictions
    GROUP BY student_id
) latest_pred
ON p.student_id = latest_pred.student_id 
   AND p.created_at = latest_pred.latest
ORDER BY p.created_at DESC
LIMIT 10;
```

**Prediction accuracy over time:**
```sql
SELECT DATE_FORMAT(p.prediction_date, '%Y-%m') as month,
       COUNT(*) as total_predictions,
       SUM(CASE WHEN f.accuracy = 'accurate' THEN 1 ELSE 0 END) as accurate,
       ROUND(SUM(CASE WHEN f.accuracy = 'accurate' THEN 1 ELSE 0 END) * 100.0 / COUNT(*), 2) as accuracy_rate
FROM predictions p
LEFT JOIN feedback f ON p.student_id = f.student_id 
    AND p.created_at = f.created_at
WHERE p.prediction_date >= DATE_SUB(CURDATE(), INTERVAL 6 MONTH)
GROUP BY DATE_FORMAT(p.prediction_date, '%Y-%m')
ORDER BY month DESC;
```

---

### 6.3 Feedback Queries

**Feedback with actual vs predicted:**
```sql
SELECT f.student_id, 
       f.predicted_category, 
       f.actual_category,
       f.predicted_grade,
       f.actual_grade,
       f.accuracy,
       f.comments
FROM feedback f
WHERE f.actual_category IS NOT NULL
ORDER BY f.created_at DESC
LIMIT 20;
```

**Model accuracy statistics:**
```sql
SELECT 
    COUNT(*) as total_feedback,
    SUM(CASE WHEN accuracy = 'accurate' THEN 1 ELSE 0 END) as accurate_count,
    SUM(CASE WHEN accuracy = 'inaccurate' THEN 1 ELSE 0 END) as inaccurate_count,
    SUM(CASE WHEN accuracy = 'partial' THEN 1 ELSE 0 END) as partial_count,
    ROUND(SUM(CASE WHEN accuracy = 'accurate' THEN 1 ELSE 0 END) * 100.0 / COUNT(*), 2) as accuracy_percentage
FROM feedback
WHERE created_at >= DATE_SUB(NOW(), INTERVAL 30 DAY);
```

---

### 6.4 Analytics Queries

**Performance distribution:**
```sql
SELECT predicted_category, COUNT(*) as count
FROM predictions
WHERE prediction_date = CURDATE()
GROUP BY predicted_category;
```

**Student performance trends:**
```sql
SELECT s.student_id,
       AVG(s.attendance_rate) as avg_attendance,
       AVG(s.assignment_score) as avg_assignment,
       AVG(s.test_score) as avg_test,
       s.final_grade,
       p.predicted_category
FROM students s
LEFT JOIN predictions p ON s.student_id = p.student_id
GROUP BY s.student_id, s.final_grade, p.predicted_category
ORDER BY s.final_grade DESC;
```

---

## 7. Database Setup Script

**File:** `scripts/setup_database.py`

```bash
python scripts/setup_database.py
```

This will:
1. Create database
2. Create all tables
3. Create indexes
4. Insert sample data (optional)

---

## 8. Backup & Restore

### Backup

```bash
# MySQL Backup
mysqldump -u student_pred_user -p student_performance_db > backup.sql

# SQLite Backup
sqlite3 student_performance.db ".backup backup.db"
```

### Restore

```bash
# MySQL Restore
mysql -u student_pred_user -p student_performance_db < backup.sql

# SQLite Restore
cp backup.db student_performance.db
```

---

## 9. Data Migration

For schema updates, use migration scripts in `scripts/migrations/`.

Example migration:
```sql
-- Add new column to students table
ALTER TABLE students 
ADD COLUMN semester VARCHAR(20) DEFAULT '2025-Fall';

-- Create index
CREATE INDEX idx_semester ON students(semester);
```

---


**Compatible With:** MySQL 8.0+, SQLite 3.x
