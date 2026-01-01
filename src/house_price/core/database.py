"""
Database module for persisting project history using SQLite.
"""
import sqlite3
import json
from datetime import datetime
import os

DB_NAME = "projects.db"

class ProjectDatabase:
    def __init__(self, db_name=DB_NAME):
        self.db_name = db_name
        self._init_db()

    def _init_db(self):
        """Creates the table if it doesn't exist."""
        conn = sqlite3.connect(self.db_name)
        c = conn.cursor()
        c.execute('''
            CREATE TABLE IF NOT EXISTS projects (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                timestamp TEXT,
                land_area REAL,
                building_area REAL,
                dist_toll REAL,
                total_price REAL,
                cost_breakdown TEXT
            )
        ''')
        conn.commit()
        conn.close()

    def save_project(self, data):
        """
        Saves a project calculation to database.
        
        Args:
            data (dict): Dictionary containing project details.
        """
        conn = sqlite3.connect(self.db_name)
        c = conn.cursor()
        
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        breakdown_json = json.dumps(data.get('breakdown', {}))
        
        c.execute('''
            INSERT INTO projects (timestamp, land_area, building_area, dist_toll, total_price, cost_breakdown)
            VALUES (?, ?, ?, ?, ?, ?)
        ''', (
            timestamp, 
            data['land_area'], 
            data['building_area'], 
            data['dist_toll'], 
            data['total_price'],
            breakdown_json
        ))
        
        conn.commit()
        conn.close()

    def get_history(self):
        """
        Retrieves all project history.
        
        Returns:
            list: List of records (tuples).
        """
        conn = sqlite3.connect(self.db_name)
        c = conn.cursor()
        c.execute('SELECT * FROM projects ORDER BY id DESC')
        rows = c.fetchall()
        conn.close()
        return rows
