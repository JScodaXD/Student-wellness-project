# MySQL Database Setup for Student Wellness Project

## Prerequisites
1. **Install MySQL** (if not already installed):
   ```bash
   brew install mysql
   ```

2. **Start MySQL service**:
   ```bash
   brew services start mysql
   ```

3. **Set MySQL root password** (if needed):
   ```bash
   mysql -u root
   ALTER USER 'root'@'localhost' IDENTIFIED BY 'your_password';
   FLUSH PRIVILEGES;
   EXIT;
   ```

## Database Configuration

The script will automatically create:
- **Database**: `student_wellness_db`
- **Table**: `student_wellness`

### Table Schema:
```sql
CREATE TABLE student_wellness (
    Student_ID INT PRIMARY KEY,
    Age INT,
    Gender VARCHAR(10),
    Heart_Rate FLOAT,
    Blood_Pressure_Systolic FLOAT,
    Blood_Pressure_Diastolic FLOAT,
    Stress_Level_Biosensor FLOAT,
    Stress_Level_Self_Report FLOAT,
    Physical_Activity VARCHAR(20),
    Sleep_Quality VARCHAR(20),
    Mood VARCHAR(20),
    Study_Hours FLOAT,
    Project_Hours FLOAT,
    Wellness_Score FLOAT,
    Created_At TIMESTAMP DEFAULT CURRENT_TIMESTAMP
)
```

## Configuration in mlr.py

Update these values in the script if needed:
```python
DB_CONFIG = {
    'host': 'localhost',
    'user': 'root',          # Your MySQL username
    'password': '',          # Your MySQL password
    'database': 'student_wellness_db'
}
```

## Features

### 1. **Automatic Dataset Upload**
- The script automatically uploads all 1000 student records to MySQL
- Includes wellness scores calculated by the model

### 2. **Interactive Prediction Mode**
- After viewing test results, you can:
  - Input new student health parameters
  - Get instant wellness predictions
  - Save predictions to the database

### 3. **Database Operations**
- **Create**: Automatically creates database and table
- **Insert**: Loads entire dataset with wellness scores
- **Predict & Save**: Add new student records with predictions

## Usage Example

### Running the Script:
```bash
python mlr.py
```

### Interactive Prediction Input:
```
Enter Age (18-24): 22
Enter Gender (M/F): F
Enter Heart Rate (50-100): 75
Enter Blood Pressure Systolic (90-165): 120
Enter Blood Pressure Diastolic (60-110): 80
Enter Stress Level Biosensor (0-10): 5
Enter Stress Level Self Report (0-30): 12
Enter Physical Activity (Low/Moderate/High): Moderate
Enter Sleep Quality (Poor/Moderate/Good): Good
Enter Mood (Stressed/Neutral/Happy): Happy
Enter Study Hours (0-60): 35
Enter Project Hours (0-30): 15

Predicted Wellness Score: 62.45

Save this record to database? (y/n): y
✓ Record saved with Student_ID: 1001
```

## Querying the Database

### View all records:
```bash
mysql -u root -p
USE student_wellness_db;
SELECT * FROM student_wellness LIMIT 10;
```

### Get statistics:
```sql
SELECT 
    AVG(Wellness_Score) as avg_wellness,
    MIN(Wellness_Score) as min_wellness,
    MAX(Wellness_Score) as max_wellness,
    COUNT(*) as total_students
FROM student_wellness;
```

### Find students by wellness range:
```sql
SELECT Student_ID, Age, Gender, Wellness_Score 
FROM student_wellness 
WHERE Wellness_Score > 65 
ORDER BY Wellness_Score DESC;
```

### Filter by health parameters:
```sql
SELECT Student_ID, Heart_Rate, Stress_Level_Biosensor, Wellness_Score
FROM student_wellness
WHERE Heart_Rate < 70 AND Stress_Level_Biosensor < 5;
```

## Troubleshooting

### Connection Error:
```
Error connecting to MySQL: Access denied for user 'root'@'localhost'
```
**Solution**: Update password in `DB_CONFIG`

### Database Creation Error:
```
Error creating database/table: ...
```
**Solution**: Ensure MySQL is running and user has CREATE permissions

### Import Error:
```
ModuleNotFoundError: No module named 'mysql'
```
**Solution**: Install connector: `pip install mysql-connector-python`

## Data Flow

```
1. Load CSV → Calculate Wellness Scores
2. Train ML Model (R² = 90.93%)
3. Upload Dataset to MySQL (1000 records)
4. Show Test Predictions (200 students)
5. Interactive Mode: Input → Predict → Save
```

## Next Steps

- Create a web interface (Flask/Django)
- Add data visualization dashboard
- Implement user authentication
- Create REST API for predictions
- Add batch prediction feature
