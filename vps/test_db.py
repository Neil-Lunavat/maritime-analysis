#!/usr/bin/env python3
"""
Simple test script to read and display data from maritime.db
"""
import sqlite3
import os

# Path to the database
DB_PATH = os.path.join(os.path.dirname(__file__), 'data', 'maritime.db')

def test_database():
    """Read and display first few rows from ships and positions tables"""
    
    # Check if database exists
    if not os.path.exists(DB_PATH):
        print(f"❌ Database not found at: {DB_PATH}")
        return
    
    print(f"✅ Database found at: {DB_PATH}\n")
    
    # Connect to database
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    # Test Ships table
    print("=" * 80)
    print("SHIPS TABLE - First 5 rows")
    print("=" * 80)
    
    cursor.execute("SELECT COUNT(*) FROM ships")
    ship_count = cursor.fetchone()[0]
    print(f"Total ships: {ship_count}\n")
    
    if ship_count > 0:
        cursor.execute("SELECT * FROM ships LIMIT 5")
        ships = cursor.fetchall()
        
        # Get column names
        columns = [description[0] for description in cursor.description]
        print(f"Columns: {', '.join(columns)}\n")
        
        for i, ship in enumerate(ships, 1):
            print(f"Ship {i}:")
            for col, val in zip(columns, ship):
                print(f"  {col}: {val}")
            print()
    else:
        print("No ships found in database.\n")
    
    # Test Positions table
    print("=" * 80)
    print("POSITIONS TABLE - First 5 rows")
    print("=" * 80)
    
    cursor.execute("SELECT COUNT(*) FROM positions")
    position_count = cursor.fetchone()[0]
    print(f"Total positions: {position_count}\n")
    
    if position_count > 0:
        cursor.execute("SELECT * FROM positions LIMIT 5")
        positions = cursor.fetchall()
        
        # Get column names
        columns = [description[0] for description in cursor.description]
        print(f"Columns: {', '.join(columns)}\n")
        
        for i, position in enumerate(positions, 1):
            print(f"Position {i}:")
            for col, val in zip(columns, position):
                print(f"  {col}: {val}")
            print()
    else:
        print("No positions found in database.\n")
    
    # Close connection
    conn.close()
    
    print("=" * 80)
    print(f"✅ Test complete! Found {ship_count} ships and {position_count} positions.")
    print("=" * 80)

if __name__ == "__main__":
    test_database()
