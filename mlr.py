"""
Student Wellness Prediction using Multiple Linear Regression
==============================================================
This project predicts student wellness scores based on various health parameters
using Multiple Linear Regression with numpy, pandas, and sklearn.

Dataset: Student Health Data from Kaggle
Features: Heart Rate, Blood Pressure, Stress Levels, Physical Activity, 
          Sleep Quality, Mood, Study Hours, Project Hours
Target: Wellness Score (calculated from health parameters)
"""

import kagglehub
import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.preprocessing import LabelEncoder
from sklearn.metrics import r2_score, mean_absolute_error
import mysql.connector
from mysql.connector import Error


print("="*70)
print("STUDENT WELLNESS PREDICTION - MULTIPLE LINEAR REGRESSION")
print("="*70)

# ============================================================================
# STEP 1: DOWNLOAD AND LOAD DATA
# ============================================================================
print("\n[STEP 1] Downloading and loading dataset...")
path = kagglehub.dataset_download("ziya07/student-health-data")
print(f"✓ Dataset downloaded to: {path}")

# Load the dataset
df = pd.read_csv(f"{path}/student_health_data.csv")
print(f"✓ Dataset loaded: {df.shape[0]} rows, {df.shape[1]} columns")

# ============================================================================
# STEP 2: EXPLORE THE DATA
# ============================================================================
print("\n[STEP 2] Exploring the dataset...")
print(f"\nColumns: {df.columns.tolist()}")
print(f"\nFirst 3 rows:")
print(df.head(3))
print(f"\nData types:")
print(df.dtypes)
print(f"\nMissing values:")
print(df.isnull().sum())

# ============================================================================
# STEP 3: CREATE TARGET VARIABLE (WELLNESS SCORE)
# ============================================================================
print("\n[STEP 3] Creating Wellness Score (target variable)...")
print("Wellness Score formula:")
print("  - Good health indicators (lower is better): Heart Rate, Blood Pressure, Stress")
print("  - Good lifestyle indicators: Sleep Quality, Mood, Physical Activity")
print("  - Balanced study hours")


def normalize_to_100(series, inverse=False):
    """Normalize series to 0-100 scale. If inverse=True, higher values = lower wellness"""
    min_val = series.min()
    max_val = series.max()
    normalized = (series - min_val) / (max_val - min_val) * 100
    if inverse:
        normalized = 100 - normalized
    return normalized


heart_rate_wellness = normalize_to_100(df['Heart_Rate'], inverse=True)
systolic_wellness = normalize_to_100(df['Blood_Pressure_Systolic'], inverse=True)
diastolic_wellness = normalize_to_100(df['Blood_Pressure_Diastolic'], inverse=True)
biosensor_stress_wellness = normalize_to_100(df['Stress_Level_Biosensor'], inverse=True)
self_stress_wellness = normalize_to_100(df['Stress_Level_Self_Report'], inverse=True)


sleep_quality_map = {'Poor': 25, 'Moderate': 50, 'Good': 75}
mood_map = {'Stressed': 20, 'Neutral': 50, 'Happy': 80}
activity_map = {'Low': 30, 'Moderate': 60, 'High': 90}

sleep_wellness = df['Sleep_Quality'].map(sleep_quality_map)
mood_wellness = df['Mood'].map(mood_map)
activity_wellness = df['Physical_Activity'].map(activity_map)


# Calculate final wellness score (weighted average)
# Note: Study hours are NOT included in wellness calculation
# The model will learn their relationship from the raw Study_Hours feature
df['Wellness_Score'] = (
    heart_rate_wellness * 0.16 +
    systolic_wellness * 0.08 +
    diastolic_wellness * 0.08 +
    biosensor_stress_wellness * 0.16 +
    self_stress_wellness * 0.09 +
    sleep_wellness * 0.16 +
    mood_wellness * 0.16 +
    activity_wellness * 0.11
).round(2)

print(f" Wellness Score created (range: {df['Wellness_Score'].min():.2f} - {df['Wellness_Score'].max():.2f})")
print(f"  Mean: {df['Wellness_Score'].mean():.2f}, Std: {df['Wellness_Score'].std():.2f}")

# ============================================================================
# STEP 4: PREPARE FEATURES (X) AND TARGET (Y)
# ============================================================================
print("\n[STEP 4] Preparing features and target variable...")

# Select feature columns (X)
feature_cols = [
    'Age', 'Heart_Rate', 'Blood_Pressure_Systolic', 'Blood_Pressure_Diastolic',
    'Stress_Level_Biosensor', 'Stress_Level_Self_Report', 
    'Study_Hours', 'Project_Hours'
]

X_numeric = df[feature_cols]  # No .copy() needed since we don't modify it

# Encode categorical features
le_gender = LabelEncoder()
le_activity = LabelEncoder()
le_sleep = LabelEncoder()
le_mood = LabelEncoder()

df['Gender_Encoded'] = le_gender.fit_transform(df['Gender'])
df['Activity_Encoded'] = le_activity.fit_transform(df['Physical_Activity'])
df['Sleep_Encoded'] = le_sleep.fit_transform(df['Sleep_Quality'])
df['Mood_Encoded'] = le_mood.fit_transform(df['Mood'])

# Combine all features
X = pd.concat([
    X_numeric,
    df[['Gender_Encoded', 'Activity_Encoded', 'Sleep_Encoded', 'Mood_Encoded']]
], axis=1)

# Target variable
y = df['Wellness_Score']

print(f" Features (X): {X.shape[1]} features, {X.shape[0]} samples")
print(f"  Feature names: {X.columns.tolist()}")
print(f" Target (y): Wellness_Score, {y.shape[0]} samples")

# ============================================================================
# STEP 5: SPLIT DATA INTO TRAINING AND TESTING SETS
# ============================================================================
print("\n[STEP 5] Splitting data (80% train, 20% test)...")
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=67
)

print(f" Training set: {X_train.shape[0]} samples")
print(f" Testing set: {X_test.shape[0]} samples")

# ============================================================================
# STEP 6: TRAIN THE MULTIPLE LINEAR REGRESSION MODEL
# ============================================================================
print("\n[STEP 6] Training Multiple Linear Regression model...")
model = LinearRegression()
model.fit(X_train, y_train)
print(" Model training complete!")

# ============================================================================
# STEP 7: MAKE PREDICTIONS
# ============================================================================
print("\n[STEP 7] Making predictions...")
y_train_pred = model.predict(X_train)
y_test_pred = model.predict(X_test)
print(" Predictions generated for train and test sets")

# ============================================================================
# STEP 8: EVALUATE THE MODEL
# ============================================================================
print("\n[STEP 8] Evaluating model performance...")
print("\n" + "="*70)
print("MODEL PERFORMANCE METRICS")
print("="*70)

# Training set metrics
train_r2 = r2_score(y_train, y_train_pred)
train_mae = mean_absolute_error(y_train, y_train_pred)

# Calculate RMSE using NumPy
train_residuals = np.array(y_train) - np.array(y_train_pred)
train_rmse = np.sqrt(np.mean(train_residuals ** 2))

print("\nTRAINING SET:")
print(f"  R² Score: {train_r2:.4f}")
print(f"  MAE: {train_mae:.4f}")
print(f"  RMSE: {train_rmse:.4f} (NumPy)")

# Testing set metrics
test_r2 = r2_score(y_test, y_test_pred)
test_mae = mean_absolute_error(y_test, y_test_pred)

# Calculate RMSE using NumPy
test_residuals = np.array(y_test) - np.array(y_test_pred)
test_rmse = np.sqrt(np.mean(test_residuals ** 2))

print("\nTESTING SET:")
print(f"  R² Score: {test_r2:.4f}")
print(f"  MAE: {test_mae:.4f}")
print(f"  RMSE: {test_rmse:.4f} (NumPy)")

print("\n" + "="*70)
print(f"INTERPRETATION:")
print(f"  The model explains {test_r2*100:.2f}% of variance in Wellness Score")
print(f"  Average prediction error: ±{test_mae:.2f} points (on 0-100 scale)")
print("="*70)

# ============================================================================
# STEP 9: MYSQL DATABASE INTEGRATION
# ============================================================================
print("\n[STEP 9] Connecting to MySQL database...")

# MySQL Database Configuration
DB_CONFIG = {
    'host': 'localhost',
    'user': 'root',  # Change to your MySQL username
    'password': '',  # Change to your MySQL password
    'database': 'student_wellness_db'
}

def create_mysql_connection():
    """Create a connection to MySQL database"""
    try:
        connection = mysql.connector.connect(
            host=DB_CONFIG['host'],
            user=DB_CONFIG['user'],
            password=DB_CONFIG['password']
        )
        if connection.is_connected():
            return connection
    except Error as e:
        print(f"Error connecting to MySQL: {e}")
        return None

def create_database_and_table():
    """Create database and table if they don't exist"""
    connection = create_mysql_connection()
    if connection:
        cursor = connection.cursor()
        try:
            # Create database
            cursor.execute(f"CREATE DATABASE IF NOT EXISTS {DB_CONFIG['database']}")
            cursor.execute(f"USE {DB_CONFIG['database']}")
            
            # Create table
            create_table_query = """
            CREATE TABLE IF NOT EXISTS student_wellness (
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
            """
            cursor.execute(create_table_query)
            connection.commit()
            print("✓ Database and table created successfully")
            return True
        except Error as e:
            print(f"Error creating database/table: {e}")
            return False
        finally:
            cursor.close()
            connection.close()
    return False

def insert_dataset_to_mysql(dataframe):
    """Insert the entire dataset into MySQL"""
    try:
        connection = mysql.connector.connect(**DB_CONFIG)
        cursor = connection.cursor()
        
        # Clear existing data
        cursor.execute("TRUNCATE TABLE student_wellness")
        
        # Insert data
        insert_query = """
        INSERT INTO student_wellness 
        (Student_ID, Age, Gender, Heart_Rate, Blood_Pressure_Systolic, 
         Blood_Pressure_Diastolic, Stress_Level_Biosensor, Stress_Level_Self_Report,
         Physical_Activity, Sleep_Quality, Mood, Study_Hours, Project_Hours, Wellness_Score)
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
        """
        
        for _, row in dataframe.iterrows():
            cursor.execute(insert_query, (
                int(row['Student_ID']),
                int(row['Age']),
                row['Gender'],
                float(row['Heart_Rate']),
                float(row['Blood_Pressure_Systolic']),
                float(row['Blood_Pressure_Diastolic']),
                float(row['Stress_Level_Biosensor']),
                float(row['Stress_Level_Self_Report']),
                row['Physical_Activity'],
                row['Sleep_Quality'],
                row['Mood'],
                float(row['Study_Hours']),
                float(row['Project_Hours']),
                float(row['Wellness_Score'])
            ))
        
        connection.commit()
        print(f"✓ Successfully inserted {len(dataframe)} records into MySQL database")
        cursor.close()
        connection.close()
        return True
    except Error as e:
        print(f"Error inserting data: {e}")
        return False

def predict_new_student(model, encoders):
    """Get input for a new student and predict wellness score"""
    print("\n" + "="*70)
    print("PREDICT WELLNESS FOR NEW STUDENT")
    print("="*70)
    
    try:
        # Get user input
        age = int(input("\nEnter Age (18-24): "))
        gender = input("Enter Gender (M/F): ").upper()
        heart_rate = float(input("Enter Heart Rate (50-100): "))
        bp_systolic = float(input("Enter Blood Pressure Systolic (90-165): "))
        bp_diastolic = float(input("Enter Blood Pressure Diastolic (60-110): "))
        stress_biosensor = float(input("Enter Stress Level Biosensor (0-10): "))
        stress_self = float(input("Enter Stress Level Self Report (0-30): "))
        physical_activity = input("Enter Physical Activity (Low/Moderate/High): ").capitalize()
        sleep_quality = input("Enter Sleep Quality (Poor/Moderate/Good): ").capitalize()
        mood = input("Enter Mood (Stressed/Neutral/Happy): ").capitalize()
        study_hours = float(input("Enter Study Hours (0-60): "))
        project_hours = float(input("Enter Project Hours (0-30): "))
        
        # Encode categorical variables
        gender_encoded = encoders['gender'].transform([gender])[0]
        activity_encoded = encoders['activity'].transform([physical_activity])[0]
        sleep_encoded = encoders['sleep'].transform([sleep_quality])[0]
        mood_encoded = encoders['mood'].transform([mood])[0]
        
        # Create feature array
        features = np.array([[
            age, heart_rate, bp_systolic, bp_diastolic,
            stress_biosensor, stress_self, study_hours, project_hours,
            gender_encoded, activity_encoded, sleep_encoded, mood_encoded
        ]])
        
        # Make prediction
        predicted_wellness = model.predict(features)[0]
        
        print("\n" + "="*70)
        print("PREDICTION RESULT")
        print("="*70)
        print(f"Predicted Wellness Score: {predicted_wellness:.2f}")
        print("="*70)
        
        # Ask if user wants to save to database
        save = input("\nSave this record to database? (y/n): ").lower()
        if save == 'y':
            connection = mysql.connector.connect(**DB_CONFIG)
            cursor = connection.cursor()
            
            # Get next Student_ID
            cursor.execute("SELECT MAX(Student_ID) FROM student_wellness")
            max_id = cursor.fetchone()[0]
            new_id = (max_id + 1) if max_id else 1
            
            # Insert new record
            insert_query = """
            INSERT INTO student_wellness 
            (Student_ID, Age, Gender, Heart_Rate, Blood_Pressure_Systolic, 
             Blood_Pressure_Diastolic, Stress_Level_Biosensor, Stress_Level_Self_Report,
             Physical_Activity, Sleep_Quality, Mood, Study_Hours, Project_Hours, Wellness_Score)
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
            """
            cursor.execute(insert_query, (
                new_id, age, gender, heart_rate, bp_systolic, bp_diastolic,
                stress_biosensor, stress_self, physical_activity, sleep_quality,
                mood, study_hours, project_hours, predicted_wellness
            ))
            connection.commit()
            cursor.close()
            connection.close()
            print(f"✓ Record saved with Student_ID: {new_id}")
        
        return predicted_wellness
        
    except Exception as e:
        print(f"Error: {e}")
        return None

# Execute database operations
if create_database_and_table():
    insert_dataset_to_mysql(df)

# Store encoders for later use
encoders = {
    'gender': le_gender,
    'activity': le_activity,
    'sleep': le_sleep,
    'mood': le_mood
}

# ============================================================================
# STEP 10: PREDICTIONS FOR TEST SET ONLY
# ============================================================================
print("\n[STEP 9] Displaying predictions for test set...")

# Get the indices of test set to retrieve corresponding Student IDs
test_indices = X_test.index

# Create a DataFrame with Student ID, Actual, Predicted, and Error
test_results_df = pd.DataFrame({
    'Student_ID': df.loc[test_indices, 'Student_ID'].values,
    'Actual_Wellness_Score': y_test.values.round(2),
    'Predicted_Wellness_Score': y_test_pred.round(2),
    'Error': (y_test.values - y_test_pred).round(2)
})

print(f"\n✓ Predictions generated for {len(test_results_df)} test students")
print("\n" + "="*70)
print("TEST SET - ACTUAL vs PREDICTED WELLNESS SCORES")
print("="*70)
print(test_results_df.to_string(index=False))
print("="*70)

# Add summary statistics for errors
print("\n" + "="*70)
print("ERROR ANALYSIS")
print("="*70)
print(f"Mean Error: {test_results_df['Error'].mean():.2f}")
print(f"Absolute Mean Error (MAE): {test_results_df['Error'].abs().mean():.2f}")
print(f"Max Positive Error (Overestimation): {test_results_df['Error'].max():.2f}")
print(f"Max Negative Error (Underestimation): {test_results_df['Error'].min():.2f}")
print(f"Standard Deviation of Errors: {test_results_df['Error'].std():.2f}")
print("="*70)

# ============================================================================
# STEP 11: INTERACTIVE PREDICTION FOR NEW STUDENTS
# ============================================================================
print("\n" + "="*70)
print("INTERACTIVE PREDICTION MODE")
print("="*70)

while True:
    choice = input("\nDo you want to predict wellness for a new student? (y/n): ").lower()
    if choice == 'y':
        predict_new_student(model, encoders)
    else:
        break

print("\n" + "="*70)
print("PROJECT COMPLETE!")
print("="*70)
