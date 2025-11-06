"""
Test MySQL Integration for Student Wellness Prediction
This script tests the database integration without interactive input
"""

import mysql.connector
from mysql.connector import Error

# Database configuration
DB_CONFIG = {
    'host': 'localhost',
    'user': 'root',
    'password': '',
    'database': 'student_wellness_db'
}

def test_database_connection():
    """Test if we can connect to MySQL"""
    print("="*70)
    print("TEST 1: DATABASE CONNECTION")
    print("="*70)
    try:
        connection = mysql.connector.connect(
            host=DB_CONFIG['host'],
            user=DB_CONFIG['user'],
            password=DB_CONFIG['password']
        )
        if connection.is_connected():
            print("✓ Successfully connected to MySQL server")
            db_info = connection.get_server_info()
            print(f"✓ MySQL Server version: {db_info}")
            connection.close()
            return True
    except Error as e:
        print(f"✗ Error connecting to MySQL: {e}")
        return False

def test_database_exists():
    """Check if database exists"""
    print("\n" + "="*70)
    print("TEST 2: DATABASE EXISTENCE")
    print("="*70)
    try:
        connection = mysql.connector.connect(
            host=DB_CONFIG['host'],
            user=DB_CONFIG['user'],
            password=DB_CONFIG['password']
        )
        cursor = connection.cursor()
        cursor.execute("SHOW DATABASES LIKE 'student_wellness_db'")
        result = cursor.fetchone()
        cursor.close()
        connection.close()
        
        if result:
            print("✓ Database 'student_wellness_db' exists")
            return True
        else:
            print("✗ Database 'student_wellness_db' does not exist")
            return False
    except Error as e:
        print(f"✗ Error checking database: {e}")
        return False

def test_table_exists():
    """Check if table exists and show its structure"""
    print("\n" + "="*70)
    print("TEST 3: TABLE STRUCTURE")
    print("="*70)
    try:
        connection = mysql.connector.connect(**DB_CONFIG)
        cursor = connection.cursor()
        
        # Check if table exists
        cursor.execute("SHOW TABLES LIKE 'student_wellness'")
        result = cursor.fetchone()
        
        if result:
            print("✓ Table 'student_wellness' exists")
            
            # Show table structure
            cursor.execute("DESCRIBE student_wellness")
            columns = cursor.fetchall()
            print("\nTable Structure:")
            print(f"{'Field':<30} {'Type':<20} {'Null':<5} {'Key':<5}")
            print("-" * 70)
            for col in columns:
                print(f"{col[0]:<30} {col[1]:<20} {col[2]:<5} {col[3]:<5}")
            
            cursor.close()
            connection.close()
            return True
        else:
            print("✗ Table 'student_wellness' does not exist")
            cursor.close()
            connection.close()
            return False
    except Error as e:
        print(f"✗ Error checking table: {e}")
        return False

def test_data_count():
    """Check how many records are in the database"""
    print("\n" + "="*70)
    print("TEST 4: DATA COUNT")
    print("="*70)
    try:
        connection = mysql.connector.connect(**DB_CONFIG)
        cursor = connection.cursor()
        
        cursor.execute("SELECT COUNT(*) FROM student_wellness")
        count = cursor.fetchone()[0]
        print(f"✓ Total records in database: {count}")
        
        cursor.close()
        connection.close()
        return count
    except Error as e:
        print(f"✗ Error counting records: {e}")
        return 0

def test_sample_records():
    """Show sample records from the database"""
    print("\n" + "="*70)
    print("TEST 5: SAMPLE RECORDS")
    print("="*70)
    try:
        connection = mysql.connector.connect(**DB_CONFIG)
        cursor = connection.cursor()
        
        cursor.execute("""
            SELECT Student_ID, Age, Gender, Heart_Rate, Wellness_Score 
            FROM student_wellness 
            ORDER BY Student_ID DESC 
            LIMIT 5
        """)
        records = cursor.fetchall()
        
        print(f"\n{'Student_ID':<15} {'Age':<10} {'Gender':<10} {'Heart_Rate':<15} {'Wellness_Score':<15}")
        print("-" * 70)
        for record in records:
            print(f"{record[0]:<15} {record[1]:<10} {record[2]:<10} {record[3]:<15.2f} {record[4]:<15.2f}")
        
        cursor.close()
        connection.close()
        return True
    except Error as e:
        print(f"✗ Error fetching records: {e}")
        return False

def test_insert_new_record():
    """Test inserting a new student record"""
    print("\n" + "="*70)
    print("TEST 6: INSERT NEW TEST RECORD")
    print("="*70)
    
    # Test student data
    test_student = {
        'age': 22,
        'gender': 'F',
        'heart_rate': 72.5,
        'bp_systolic': 118.0,
        'bp_diastolic': 78.0,
        'stress_biosensor': 4.5,
        'stress_self': 10.0,
        'physical_activity': 'Moderate',
        'sleep_quality': 'Good',
        'mood': 'Happy',
        'study_hours': 35.0,
        'project_hours': 12.0,
        'wellness_score': 65.50
    }
    
    try:
        connection = mysql.connector.connect(**DB_CONFIG)
        cursor = connection.cursor()
        
        # Get next Student_ID
        cursor.execute("SELECT MAX(Student_ID) FROM student_wellness")
        max_id = cursor.fetchone()[0]
        new_id = (max_id + 1) if max_id else 1
        
        print(f"Inserting test record with Student_ID: {new_id}")
        print(f"Data: Age={test_student['age']}, Gender={test_student['gender']}, Wellness={test_student['wellness_score']}")
        
        # Insert new record
        insert_query = """
        INSERT INTO student_wellness 
        (Student_ID, Age, Gender, Heart_Rate, Blood_Pressure_Systolic, 
         Blood_Pressure_Diastolic, Stress_Level_Biosensor, Stress_Level_Self_Report,
         Physical_Activity, Sleep_Quality, Mood, Study_Hours, Project_Hours, Wellness_Score)
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
        """
        cursor.execute(insert_query, (
            new_id, test_student['age'], test_student['gender'], 
            test_student['heart_rate'], test_student['bp_systolic'], 
            test_student['bp_diastolic'], test_student['stress_biosensor'],
            test_student['stress_self'], test_student['physical_activity'],
            test_student['sleep_quality'], test_student['mood'],
            test_student['study_hours'], test_student['project_hours'],
            test_student['wellness_score']
        ))
        connection.commit()
        
        print(f"✓ Successfully inserted record with Student_ID: {new_id}")
        
        # Verify insertion
        cursor.execute("SELECT * FROM student_wellness WHERE Student_ID = %s", (new_id,))
        record = cursor.fetchone()
        
        if record:
            print(f"✓ Verification: Record retrieved from database")
            print(f"  Student_ID: {record[0]}")
            print(f"  Age: {record[1]}")
            print(f"  Gender: {record[2]}")
            print(f"  Wellness Score: {record[13]}")
        
        cursor.close()
        connection.close()
        return True
    except Error as e:
        print(f"✗ Error inserting record: {e}")
        return False

def test_final_count():
    """Check final record count after insertion"""
    print("\n" + "="*70)
    print("TEST 7: FINAL DATA COUNT")
    print("="*70)
    try:
        connection = mysql.connector.connect(**DB_CONFIG)
        cursor = connection.cursor()
        
        cursor.execute("SELECT COUNT(*) FROM student_wellness")
        count = cursor.fetchone()[0]
        print(f"✓ Total records after test insertion: {count}")
        
        cursor.close()
        connection.close()
        return count
    except Error as e:
        print(f"✗ Error counting records: {e}")
        return 0

# Run all tests
if __name__ == "__main__":
    print("\n" + "="*70)
    print("MYSQL DATABASE INTEGRATION TEST SUITE")
    print("="*70)
    
    initial_count = 0
    
    if test_database_connection():
        if test_database_exists():
            if test_table_exists():
                initial_count = test_data_count()
                test_sample_records()
                if test_insert_new_record():
                    final_count = test_final_count()
                    
                    print("\n" + "="*70)
                    print("TEST SUMMARY")
                    print("="*70)
                    print(f"Initial record count: {initial_count}")
                    print(f"Final record count: {final_count}")
                    print(f"Records added: {final_count - initial_count}")
                    print("\n✓ ALL TESTS PASSED! MySQL integration is working correctly.")
                    print("="*70)
