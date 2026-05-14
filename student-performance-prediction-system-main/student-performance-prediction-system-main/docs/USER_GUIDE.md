# Student Performance Prediction System
## USER GUIDE

**For:** End Users, Educators, Administrators

---

## Table of Contents

1. [Introduction](#1-introduction)
2. [Getting Started](#2-getting-started)
3. [System Requirements](#3-system-requirements)
4. [Installation Guide](#4-installation-guide)
5. [First-Time Setup](#5-first-time-setup)
6. [Using the System](#6-using-the-system)
7. [Features Overview](#7-features-overview)
8. [Step-by-Step Tutorials](#8-step-by-step-tutorials)
9. [Troubleshooting](#9-troubleshooting)
10. [FAQs](#10-faqs)
11. [Support](#11-support)

---

## 1. Introduction

### 1.1 What is the Student Performance Prediction System?

The Student Performance Prediction System is a data science application that helps educators predict student academic performance using machine learning. It analyzes various factors such as attendance, study hours, assignment scores, and parental support to forecast whether a student will perform at an Excellent, Average, or At Risk level.

### 1.2 Who Should Use This System?

- **Teachers**: To identify struggling students early
- **School Administrators**: To make data-driven decisions
- **Counselors**: To provide targeted support
- **Education Researchers**: To analyze academic trends

### 1.3 Key Benefits

✓ **Early Intervention**: Identify at-risk students before it's too late  
✓ **Data-Driven Decisions**: Base interventions on solid predictions  
✓ **Visual Insights**: Easy-to-understand charts and graphs  
✓ **Time-Saving**: Automated analysis of student data  
✓ **Scalable**: Works with small classes or entire institutions

---

## 2. Getting Started

### 2.1 What You Need

Before starting, ensure you have:

- [ ] A computer with Windows, macOS, or Linux
- [ ] Internet connection (for initial setup)
- [ ] Student data in CSV or Excel format
- [ ] Basic computer skills

### 2.2 Quick Start (5 Minutes)

1. Install the software (see Section 4)
2. Start the application
3. Upload your student data
4. View predictions and visualizations

That's it! You're ready to start predicting student performance.

---

## 3. System Requirements

### 3.1 Hardware Requirements

| Component | Minimum | Recommended |
|-----------|---------|-------------|
| Processor | Intel i3 | Intel i5 or higher |
| RAM | 4 GB | 8 GB or higher |
| Hard Disk | 256 GB | 512 GB or higher |
| Display | 1024x768 | 1920x1080 |

### 3.2 Software Requirements

- **Operating System**: Windows 10/11, macOS 10.14+, or Linux (Ubuntu 20.04+)
- **Python**: Version 3.8 or higher
- **MySQL**: Version 5.7 or higher (optional, for advanced users)
- **Web Browser**: Chrome, Firefox, Safari, or Edge (latest version)

---

## 4. Installation Guide

### 4.1 Step-by-Step Installation (Windows)

#### Step 1: Install Python

1. Go to [python.org](https://www.python.org/downloads/)
2. Download Python 3.8 or higher
3. Run the installer
4. **Important**: Check "Add Python to PATH"
5. Click "Install Now"
6. Wait for installation to complete

#### Step 2: Install MySQL (Optional)

1. Go to [mysql.com](https://dev.mysql.com/downloads/installer/)
2. Download MySQL Installer
3. Run the installer
4. Choose "Developer Default"
5. Set a root password (remember this!)
6. Complete the installation

#### Step 3: Download the Application

1. Download the project ZIP file
2. Extract to a folder (e.g., `C:\StudentPredictor`)
3. Remember this location!

#### Step 4: Install Dependencies

1. Open Command Prompt (Press Win + R, type `cmd`, press Enter)
2. Navigate to the project folder:
   ```
   cd C:\StudentPredictor
   ```
3. Run the installation command:
   ```
   pip install -r requirements.txt
   ```
4. Wait for all packages to install (this may take 5-10 minutes)

### 4.2 Installation (macOS)

#### Step 1: Install Python

1. Open Terminal (Cmd + Space, type "Terminal")
2. Install Homebrew (if not installed):
   ```bash
   /bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
   ```
3. Install Python:
   ```bash
   brew install python@3.8
   ```

#### Step 2: Install MySQL (Optional)

```bash
brew install mysql
brew services start mysql
mysql_secure_installation
```

#### Step 3: Install the Application

1. Download and extract the project
2. Open Terminal in the project folder
3. Run:
   ```bash
   pip3 install -r requirements.txt
   ```

### 4.3 Installation (Linux/Ubuntu)

```bash
# Update system
sudo apt update

# Install Python and pip
sudo apt install python3.8 python3-pip

# Install MySQL (optional)
sudo apt install mysql-server

# Navigate to project folder
cd /path/to/project

# Install dependencies
pip3 install -r requirements.txt
```

---

## 5. First-Time Setup

### 5.1 Configuration

#### Step 1: Create Configuration File

1. Locate the file `.env.example` in the project folder
2. Make a copy and rename it to `.env`
3. Open `.env` with a text editor (Notepad, TextEdit, etc.)

#### Step 2: Configure Database (Optional)

If you're using MySQL, update these lines:

```
DB_HOST=localhost
DB_PORT=3306
DB_USER=root
DB_PASSWORD=your-mysql-password
DB_NAME=student_performance_db
```

#### Step 3: Initialize Database (If Using MySQL)

1. Open Command Prompt/Terminal in the project folder
2. Run:
   ```
   python scripts/setup_database.py
   ```
3. You should see: "✓ Database initialized successfully"

### 5.2 Verify Installation

1. Run the application:
   ```
   python web_app/app.py
   ```
2. Open your web browser
3. Go to: `http://localhost:5000`
4. You should see the application homepage

**Congratulations!** Your system is ready to use.

---

## 6. Using the System

### 6.1 Starting the Application

**Windows:**
1. Open Command Prompt
2. Navigate to project folder
3. Run: `python web_app/app.py`

**macOS/Linux:**
1. Open Terminal
2. Navigate to project folder
3. Run: `python3 web_app/app.py`

The application will start, and you'll see:
```
 * Running on http://0.0.0.0:5000
```

### 6.2 Accessing the Web Interface

1. Open your web browser
2. Go to: `http://localhost:5000`
3. You'll see the home page

### 6.3 Stopping the Application

To stop the application:
- Press `Ctrl + C` in the Command Prompt/Terminal

---

## 7. Features Overview

### 7.1 Main Features

#### 📊 Data Upload
- Upload CSV or Excel files with student data
- Automatic data validation
- Support for large datasets

#### 🔮 Performance Prediction
- Predict individual student performance
- Batch predictions for entire classes
- Three categories: Excellent, Average, At Risk

#### 📈 Visual Dashboard
- Interactive charts and graphs
- Performance trends analysis
- Factor correlation visualizations

#### 💾 Data Management
- Store student records
- Track prediction history
- Export results to CSV

### 7.2 Dashboard Navigation

```
Home Page
├── Upload Data → Upload student data files
├── Make Prediction → Predict performance for students
├── View Dashboard → See visualizations and insights
└── History → View past predictions
```

---

## 8. Step-by-Step Tutorials

### Tutorial 1: Uploading Student Data

**Time Required:** 5 minutes

#### Step 1: Prepare Your Data

Your CSV file should have these columns:

| Column Name | Description | Example |
|-------------|-------------|---------|
| student_id | Unique ID | STU001 |
| gender | Male/Female | Male |
| age | Student age | 16 |
| attendance_rate | Percentage | 85.5 |
| study_hours_per_week | Hours | 10 |
| previous_grade | Previous score | 75 |
| assignment_score | Score | 80 |
| test_score | Score | 78 |
| parental_education | Level | Secondary |
| parental_support | Low/Medium/High | High |
| extracurricular_activities | Yes/No | Yes |
| internet_access | Yes/No | Yes |
| final_grade | Final score | 82 |

**Example CSV:**
```csv
student_id,gender,age,attendance_rate,study_hours_per_week,previous_grade,assignment_score,test_score,parental_education,parental_support,extracurricular_activities,internet_access,final_grade
STU001,Male,16,85.5,10,75,80,78,Secondary,High,Yes,Yes,82
STU002,Female,15,92.0,15,88,90,85,Higher,High,Yes,Yes,90
```

#### Step 2: Upload the File

1. Click "Upload Data" on the homepage
2. Click "Choose File" button
3. Select your CSV file
4. Click "Upload" button
5. Wait for processing (you'll see a progress indicator)
6. You'll see: "✓ Data uploaded successfully!"

#### Step 3: Verify Upload

1. Click "View Data" to see uploaded records
2. Check that all data appears correctly

### Tutorial 2: Making a Prediction

**Time Required:** 2 minutes

#### Method 1: Single Student Prediction

1. Click "Make Prediction" on homepage
2. Select "Single Student" option
3. Fill in the form:
   - Enter Student ID
   - Select Gender
   - Enter Age
   - Enter Attendance Rate (0-100)
   - Enter Study Hours per Week
   - Fill in other fields
4. Click "Predict Performance" button
5. View the prediction result:
   - Predicted Category (Excellent/Average/At Risk)
   - Confidence Score
   - Recommendations

#### Method 2: Batch Prediction

1. Click "Make Prediction"
2. Select "Batch Prediction" option
3. Upload a CSV file with student data (without final_grade column)
4. Click "Predict All" button
5. Download results as CSV file

### Tutorial 3: Viewing the Dashboard

**Time Required:** 5 minutes

#### Step 1: Access Dashboard

1. Click "View Dashboard" on homepage
2. The dashboard will load (may take a few seconds)

#### Step 2: Understanding Visualizations

**Performance Distribution Chart**
- Shows how many students fall into each category
- Pie chart format
- Colors: Green (Excellent), Yellow (Average), Red (At Risk)

**Feature Importance Chart**
- Shows which factors most affect performance
- Bar chart format
- Higher bars = more important factors

**Correlation Matrix**
- Shows relationships between different factors
- Heatmap format
- Red = strong positive correlation
- Blue = strong negative correlation

**Attendance vs. Performance**
- Scatter plot showing attendance impact
- Each dot is a student
- Trend line shows overall pattern

#### Step 3: Filtering Data

1. Use the date range selector at the top
2. Select specific classes or semesters
3. Filter by performance category
4. Click "Apply Filters" to update visuals

### Tutorial 4: Downloading Kaggle Data

**Time Required:** 10 minutes

If you don't have your own data, you can download sample datasets from Kaggle.

#### Step 1: Get Kaggle API Credentials

1. Go to [kaggle.com](https://www.kaggle.com)
2. Sign up or log in
3. Click your profile picture (top right)
4. Select "Account"
5. Scroll to "API" section
6. Click "Create New API Token"
7. Save the downloaded `kaggle.json` file

#### Step 2: Configure Kaggle Credentials

1. Open your `.env` file
2. Add your credentials:
   ```
   KAGGLE_USERNAME=your-username
   KAGGLE_KEY=your-api-key
   ```

#### Step 3: Download Data

1. Open Command Prompt/Terminal
2. Navigate to project folder
3. Run:
   ```
   python scripts/download_kaggle_data.py
   ```
4. Wait for download to complete
5. Data will be saved in `data/external/` folder

---

## 9. Troubleshooting

### Common Issues and Solutions

#### Issue 1: "Module not found" Error

**Problem:** You see an error like `ModuleNotFoundError: No module named 'pandas'`

**Solution:**
```bash
pip install -r requirements.txt
```

#### Issue 2: Cannot Connect to Database

**Problem:** Error message about database connection

**Solutions:**
1. Check if MySQL is running:
   - Windows: Open Services, find MySQL, click Start
   - macOS: `brew services start mysql`
   - Linux: `sudo systemctl start mysql`

2. Verify credentials in `.env` file
3. Try resetting MySQL password

#### Issue 3: Upload Fails

**Problem:** File upload shows error

**Solutions:**
1. Check file format (must be CSV or Excel)
2. Verify all required columns are present
3. Check for special characters in data
4. Try with a smaller file first

#### Issue 4: Application Won't Start

**Problem:** Can't run `python web_app/app.py`

**Solutions:**
1. Check Python is installed: `python --version`
2. Make sure you're in the correct folder
3. Try: `python3 web_app/app.py` (macOS/Linux)
4. Check if port 5000 is already in use

#### Issue 5: Predictions Look Wrong

**Problem:** Predictions don't seem accurate

**Solutions:**
1. Ensure you have enough training data (at least 100 records)
2. Check data quality (no missing values)
3. Retrain the model with more data
4. Verify input data is in correct format

### Getting Error Logs

If you encounter an error:

1. Check the `logs/` folder
2. Open `application.log` or `errors.log`
3. Look at the last few lines
4. Copy the error message for support

---

## 10. FAQs

### General Questions

**Q: Do I need internet to use the system?**  
A: No, once installed, the system works offline. Internet is only needed for:
- Initial installation
- Downloading Kaggle datasets
- Software updates

**Q: How much data do I need?**  
A: Minimum 50 records, but 100+ is recommended for better predictions.

**Q: Can I use this for multiple schools?**  
A: Yes! The system can handle data from multiple schools/classes.

**Q: Is my data safe?**  
A: Yes. All data is stored locally on your computer. No data is sent to external servers.

### Technical Questions

**Q: Can I use Excel files?**  
A: Yes, both `.xlsx` and `.xls` formats are supported.

**Q: What if I don't have MySQL?**  
A: The system can work without MySQL using file storage.

**Q: Can I customize the predictions?**  
A: Yes, advanced users can modify model parameters (see Developer Guide).

**Q: How often should I retrain the model?**  
A: Retrain when you have new data (recommended: every semester).

### Data Questions

**Q: What if I'm missing some columns?**  
A: The system will notify you of required columns. Contact support for custom configurations.

**Q: Can I add custom features?**  
A: Yes, see the Developer Guide for adding custom features.

**Q: What about privacy regulations?**  
A: The system includes data anonymization features. Consult your institution's privacy policies.

---

## 11. Support

### Getting Help

#### Option 1: Documentation
- User Guide (this document)
- Developer Guide (for technical issues)
- API Documentation (for integrations)

#### Option 2: Check Logs
- Look in the `logs/` folder
- `errors.log` contains error details

#### Option 3: Community
- GitHub Issues (if using GitHub)
- Project forum
- Email support

### Contact Information

**Technical Support:**  
Email: support@example.com

**Documentation:**  
Visit: [Project Documentation](https://docs.example.com)

**Report Bugs:**  
GitHub: [github.com/project/issues](https://github.com)

### Best Practices

1. **Keep Data Backed Up**: Regularly backup your `data/` folder
2. **Update Regularly**: Check for software updates monthly
3. **Review Predictions**: Always verify predictions before taking action
4. **Monitor Performance**: Track prediction accuracy over time
5. **Train with Quality Data**: Better data = better predictions

---

## Appendix A: Data Format Reference

### Required Columns

```
student_id         : Unique identifier (text)
gender            : Male/Female/Other (text)
age               : 10-25 (number)
attendance_rate   : 0-100 (decimal)
study_hours_per_week : 0-168 (decimal)
previous_grade    : 0-100 (decimal)
assignment_score  : 0-100 (decimal)
test_score        : 0-100 (decimal)
parental_education : None/Primary/Secondary/Higher (text)
parental_support  : Low/Medium/High (text)
extracurricular_activities : Yes/No (text)
internet_access   : Yes/No (text)
final_grade       : 0-100 (decimal) [Optional for predictions]
```

### Example Data Template

Download template: [student_data_template.csv](templates/student_data_template.csv)

---

## Appendix B: Performance Categories

| Category | Grade Range | Description |
|----------|-------------|-------------|
| **Excellent** | 75-100 | High achieving students |
| **Average** | 50-74 | Satisfactory performance |
| **At Risk** | 0-49 | Needs intervention |

---

## Appendix C: Glossary

- **Machine Learning**: Computer algorithms that learn from data
- **Prediction**: Forecasting future outcomes based on past data
- **Feature**: An input variable used for prediction (e.g., attendance)
- **Model**: The trained algorithm that makes predictions
- **Training**: Teaching the model using historical data
- **Accuracy**: How often the model predicts correctly
- **CSV**: Comma-Separated Values file format

---

**End of User Guide**

*For developer information, see the [Developer Guide](DEVELOPER_GUIDE.md)*


