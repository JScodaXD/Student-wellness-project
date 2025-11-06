# 🎓 Student Wellness Prediction System

A machine learning system that predicts student wellness scores using Multiple Linear Regression with MySQL database integration.

[![Python](https://img.shields.io/badge/Python-3.9+-blue.svg)](https://www.python.org/)
[![scikit-learn](https://img.shields.io/badge/scikit--learn-1.0+-orange.svg)](https://scikit-learn.org/)
[![MySQL](https://img.shields.io/badge/MySQL-9.5+-blue.svg)](https://www.mysql.com/)

## 📊 Overview

This project implements a comprehensive student wellness prediction system that:
- Predicts wellness scores based on 12 health and lifestyle features
- Achieves **90.93% prediction accuracy** (R² score)
- Features full **MySQL database integration** for persistent storage
- Provides an interactive command-line interface for real-time predictions

## 🎯 Key Features

- ✅ **High Accuracy**: 90.93% R² score with ±2.04 points average error
- ✅ **Multiple Linear Regression**: Trained on 1000+ student health records
- ✅ **MySQL Integration**: Persistent storage with automatic database setup
- ✅ **Interactive Predictions**: User-friendly CLI for new student predictions
- ✅ **Comprehensive Analysis**: Error analysis and model performance metrics

## 📈 Model Performance

| Metric | Training Set | Testing Set |
|--------|--------------|-------------|
| **R² Score** | 93.22% | 90.93% |
| **MAE** | 1.86 | 2.04 |
| **RMSE** | 2.14 | 2.33 |

## 🚀 Quick Start

### Installation

```bash
# Clone repository
git clone https://github.com/JScodaXD/student-wellness-prediction.git
cd student-wellness-prediction

# Set up virtual environment
python3 -m venv .venv
source .venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Start MySQL
brew services start mysql  # macOS

# Run the program
python mlr.py
```

## 💡 Usage Example

```bash
Enter Age (18-24): 22
Enter Gender (M/F): F
Enter Heart Rate (50-100): 70
Enter Blood Pressure Systolic (90-165): 115
Enter Blood Pressure Diastolic (60-110): 75
Enter Stress Level Biosensor (0-10): 5
Enter Stress Level Self Report (0-30): 15
Enter Physical Activity (Low/Moderate/High): Moderate
Enter Sleep Quality (Poor/Moderate/Good): Good
Enter Mood (Stressed/Neutral/Happy): Happy
Enter Study Hours (0-60): 30
Enter Project Hours (0-30): 10

Predicted Wellness Score: 65.50
```

## 📊 Features Used

1. Age, Heart Rate, Blood Pressure (Systolic/Diastolic)
2. Stress Levels (Biosensor & Self-Report)
3. Study Hours, Project Hours
4. Gender, Physical Activity, Sleep Quality, Mood

## 📁 Project Files

- `mlr.py` - Main prediction system
- `test_mysql_integration.py` - Test suite
- `MYSQL_SETUP.md` - Database setup guide
- `QUICK_START.md` - Quick reference guide

## 👤 Author

**JScodaXD**

---

⭐ If you find this helpful, please star the repository!
