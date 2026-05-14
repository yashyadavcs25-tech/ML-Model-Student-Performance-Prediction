# STUDENT PERFORMANCE PREDICTION SYSTEM
## QUICK START GUIDE

**Get up and running in 10 minutes!**

---

## ⚡ Fast Track Installation

### Prerequisites
- Python 3.8 or higher
- MySQL (optional, but recommended)

### Step 1: Extract Project (30 seconds)
```bash
# Extract the project folder
# Open terminal/command prompt in the project directory
cd student_performance_prediction
```

### Step 2: Install Dependencies (3-5 minutes)
```bash
# Create virtual environment (optional but recommended)
python -m venv venv

# Activate virtual environment
# Windows:
venv\Scripts\activate
# macOS/Linux:
source venv/bin/activate

# Install requirements
pip install -r requirements.txt
```

### Step 3: Configure Environment (1 minute)
```bash
# Copy environment template
cp .env.example .env

# Edit .env file with your settings (optional)
# For testing, you can use default values
```

### Step 4: Setup Database (Optional, 2 minutes)
```bash
# If you have MySQL installed:
python scripts/setup_database.py

# Without MySQL:
# The system can work with file storage only
```

### Step 5: Run Application (30 seconds)
```bash
python web_app/app.py
```

Open your browser and go to: **http://localhost:5000**

🎉 **You're done!** The application is now running.

---

## 📁 Project Contents

```
student_performance_prediction/
├── 📖 README.md                    ← Start here!
├── 📖 PROJECT_SUMMARY.md           ← Complete overview
├── 📚 docs/
│   ├── USER_GUIDE.md              ← For end users
│   └── DEVELOPER_GUIDE.md         ← For developers
├── ⚙️ config/                      ← Configuration
├── 💾 data/                        ← Data storage
├── 🐍 src/                         ← Source code
├── 🌐 web_app/                     ← Web application
├── 📓 notebooks/                   ← Jupyter notebooks
├── 🧪 tests/                       ← Test files
├── 📜 scripts/                     ← Utility scripts
├── 🤖 models/                      ← Saved ML models
├── 📊 logs/                        ← Application logs
└── 📋 requirements.txt            ← Dependencies
```

---

## 🎯 What Can You Do?

### 1. Upload Student Data
- Go to "Upload Data" page
- Select your CSV file
- Click "Upload"

**Data Format:**
Your CSV should have columns like:
- student_id, gender, age, attendance_rate
- study_hours_per_week, previous_grade
- assignment_score, test_score, etc.

**Need sample data?**
Run: `python scripts/download_kaggle_data.py`

### 2. Make Predictions
- Go to "Make Prediction" page
- Fill in student information
- Click "Predict Performance"

**Result:** See if student is predicted to be Excellent, Average, or At Risk

### 3. View Dashboard
- Go to "View Dashboard"
- See charts and visualizations
- Filter by date, class, performance level

### 4. Train Your Own Model
```bash
python scripts/train_model.py --data data/raw/your_data.csv
```

---

## 🆘 Common Issues

### Issue: "Module not found"
**Solution:**
```bash
pip install -r requirements.txt
```

### Issue: "Can't connect to database"
**Solution:** 
Either:
1. Install MySQL and run `python scripts/setup_database.py`
2. Or skip database (system works with files only)

### Issue: "Port 5000 already in use"
**Solution:**
```bash
# Edit .env file:
FLASK_PORT=5001

# Or stop other application using port 5000
```

---

## 📖 Documentation

1. **USER_GUIDE.md** - Complete user manual
2. **DEVELOPER_GUIDE.md** - Technical documentation
3. **PROJECT_SUMMARY.md** - Project overview

---

## 🚀 Quick Commands

```bash
# Start application
python web_app/app.py

# Setup database
python scripts/setup_database.py

# Download sample data
python scripts/download_kaggle_data.py

# Train model
python scripts/train_model.py

# Run tests
pytest

# Check logs
cat logs/application.log
```

---

## 💡 Tips

1. **First Time?** Read the USER_GUIDE.md
2. **Developer?** Read the DEVELOPER_GUIDE.md
3. **Need Help?** Check the logs in `logs/` directory
4. **Want to Extend?** See DEVELOPER_GUIDE.md for architecture

---

## 📞 Support

- 📖 Check documentation in `docs/` folder
- 🐛 Report issues on GitHub
- 📧 Email: support@example.com

---

## ✅ System Requirements

**Minimum:**
- Python 3.8+
- 4GB RAM
- 256GB Storage

**Recommended:**
- Python 3.9+
- 8GB RAM
- 512GB Storage
- MySQL 5.7+

---

## 🎓 For Students

This project demonstrates:
- ✅ Data Science workflow
- ✅ Machine Learning implementation
- ✅ Web application development
- ✅ Database design
- ✅ Production-ready code
- ✅ Professional documentation

---

## 🌟 Features at a Glance

✅ Multiple ML algorithms  
✅ Real-time predictions  
✅ Interactive dashboard  
✅ Data visualization  
✅ MySQL integration  
✅ Kaggle data support  
✅ Batch predictions  
✅ Performance tracking  
✅ Beginner-friendly  
✅ Production-ready  

---

**Ready to start?** Open `docs/USER_GUIDE.md` for detailed instructions!

**Version:** 1.0.0 | **Date:** November 2025
