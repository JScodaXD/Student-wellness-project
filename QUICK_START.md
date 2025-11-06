# Student Wellness Prediction System - Quick Start Guide 🚀

## Overview
A machine learning system that predicts student wellness scores using Multiple Linear Regression with MySQL database integration.

---

## 🎯 Quick Start

### 1. Run the Program
```bash
cd /Users/apple/Documents/vscodews
.venv/bin/python mlr.py
```

### 2. What Happens Automatically
- ✅ Downloads dataset from Kaggle
- ✅ Creates `student_wellness_db` database
- ✅ Creates `student_wellness` table
- ✅ Inserts 1000 student records
- ✅ Trains ML model (90.93% accuracy)
- ✅ Shows test predictions (200 students)
- ✅ Enters interactive prediction mode

---

## 💡 Interactive Prediction Mode

### Sample Input Session
```
Enter new student details (or 'q' to quit):

Age (18-35): 22
Gender (M/F): F
Heart Rate (60-100): 72
Blood Pressure - Systolic (90-140): 118
Blood Pressure - Diastolic (60-90): 78
Stress Level (Biosensor, 0-10): 4.5
Stress Level (Self-Report, 0-50): 10
Physical Activity (Low/Moderate/High): Moderate
Sleep Quality (Poor/Fair/Good/Excellent): Good
Mood (Sad/Neutral/Happy): Happy
Study Hours per week (0-60): 35
Project Hours per week (0-40): 12
```

### Output
```
Predicted Wellness Score: 65.50

Save to database? (y/n): y
✓ Successfully saved to database with Student_ID: 1001
```

---

## 📊 Database Operations

### View All Records
```bash
mysql -u root student_wellness_db -e "SELECT * FROM student_wellness LIMIT 10"
```

### Count Total Records
```bash
mysql -u root student_wellness_db -e "SELECT COUNT(*) FROM student_wellness"
```

### Find High Wellness Students
```bash
mysql -u root student_wellness_db -e "SELECT Student_ID, Age, Gender, Wellness_Score FROM student_wellness WHERE Wellness_Score > 70 ORDER BY Wellness_Score DESC"
```

### View Latest Predictions
```bash
mysql -u root student_wellness_db -e "SELECT * FROM student_wellness ORDER BY Created_At DESC LIMIT 5"
```

### Get Statistics
```bash
mysql -u root student_wellness_db -e "SELECT 
    COUNT(*) as Total_Students,
    ROUND(AVG(Wellness_Score), 2) as Avg_Wellness,
    ROUND(MIN(Wellness_Score), 2) as Min_Wellness,
    ROUND(MAX(Wellness_Score), 2) as Max_Wellness
FROM student_wellness"
```

### Filter by Gender
```bash
mysql -u root student_wellness_db -e "SELECT Gender, COUNT(*) as Count, ROUND(AVG(Wellness_Score), 2) as Avg_Wellness FROM student_wellness GROUP BY Gender"
```

### Find by Activity Level
```bash
mysql -u root student_wellness_db -e "SELECT Physical_Activity, COUNT(*) as Count, ROUND(AVG(Wellness_Score), 2) as Avg_Wellness FROM student_wellness GROUP BY Physical_Activity ORDER BY Avg_Wellness DESC"
```

---

## 🧪 Testing

### Run Full Integration Test
```bash
.venv/bin/python test_mysql_integration.py
```

This tests:
- Database connection
- Table structure
- Data count
- Sample records
- New record insertion
- Data verification

---

## 📈 Model Performance

| Metric | Training Set | Testing Set |
|--------|--------------|-------------|
| **R² Score** | 93.22% | 90.93% |
| **MAE** | 1.86 | 2.04 |
| **RMSE** | 2.14 | 2.33 |

**Interpretation:** The model is highly accurate, explaining 90.93% of variance in wellness scores with an average error of ±2 points.

---

## 🔧 Troubleshooting

### MySQL Not Running
```bash
# Check status
brew services list | grep mysql

# Start MySQL
brew services start mysql
```

### Database Connection Error
```python
# Update credentials in mlr.py
DB_CONFIG = {
    'host': 'localhost',
    'user': 'root',        # Change if needed
    'password': '',        # Add password if needed
    'database': 'student_wellness_db'
}
```

### Reset Database
```bash
# Drop and recreate
mysql -u root -e "DROP DATABASE IF EXISTS student_wellness_db"
.venv/bin/python mlr.py
```

---

## 📝 Input Ranges & Guidelines

| Field | Valid Range | Notes |
|-------|-------------|-------|
| Age | 18-35 | Typical college student age |
| Gender | M/F | Male or Female |
| Heart Rate | 60-100 bpm | Resting heart rate |
| BP Systolic | 90-140 mmHg | Upper blood pressure number |
| BP Diastolic | 60-90 mmHg | Lower blood pressure number |
| Stress (Bio) | 0-10 | From biosensor reading |
| Stress (Self) | 0-50 | Self-reported stress score |
| Activity | Low/Moderate/High | Physical activity level |
| Sleep Quality | Poor/Fair/Good/Excellent | Sleep quality rating |
| Mood | Sad/Neutral/Happy | Current mood state |
| Study Hours | 0-60 | Hours per week |
| Project Hours | 0-40 | Hours per week |

---

## 🎨 Features

✅ **Machine Learning**
- Multiple Linear Regression model
- 12 features (8 numeric + 4 encoded categorical)
- 90.93% prediction accuracy

✅ **Database Integration**
- Automatic database setup
- Persistent storage of predictions
- Timestamp tracking
- Easy querying and analysis

✅ **Interactive Mode**
- User-friendly input prompts
- Input validation
- Real-time predictions
- Optional database saving

✅ **Error Analysis**
- Actual vs Predicted comparison
- Error statistics (Mean, MAE, Max, Min, Std Dev)
- Model performance metrics

---

## 📦 Files Overview

| File | Purpose |
|------|---------|
| `mlr.py` | Main program (ML model + database) |
| `test_mysql_integration.py` | Automated test suite |
| `MYSQL_SETUP.md` | Detailed setup instructions |
| `MYSQL_TEST_RESULTS.md` | Test results and verification |
| `QUICK_START.md` | This quick reference guide |
| `diabetes.csv` | Original dataset (if using diabetes data) |

---

## 🚀 Common Use Cases

### 1. Predict for New Student
```bash
.venv/bin/python mlr.py
# Enter details when prompted
# Choose 'y' to save to database
```

### 2. Batch Analysis
```bash
mysql -u root student_wellness_db -e "
SELECT 
    CASE 
        WHEN Wellness_Score < 40 THEN 'At Risk'
        WHEN Wellness_Score < 60 THEN 'Needs Attention'
        ELSE 'Healthy'
    END as Status,
    COUNT(*) as Count
FROM student_wellness
GROUP BY Status
"
```

### 3. Export Data
```bash
mysql -u root student_wellness_db -e "SELECT * FROM student_wellness" > wellness_export.csv
```

---

## 💾 Backup Database

```bash
# Backup
mysqldump -u root student_wellness_db > backup_$(date +%Y%m%d).sql

# Restore
mysql -u root student_wellness_db < backup_20250105.sql
```

---

## 📞 Need Help?

1. Check `MYSQL_SETUP.md` for detailed setup
2. Review `MYSQL_TEST_RESULTS.md` for test examples
3. Run `test_mysql_integration.py` to diagnose issues
4. Check MySQL service: `brew services list`

---

**Ready to predict student wellness! 🎓✨**
