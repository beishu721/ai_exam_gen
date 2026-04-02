import sqlite3
import json
from datetime import datetime

class Database:
    def __init__(self, db_path="data/exam.db"):
        self.db_path = db_path
        self.conn = None
        self.cursor = None
        self.connect()
        self.create_tables()
    
    def connect(self):
        """连接到SQLite数据库"""
        try:
            self.conn = sqlite3.connect(self.db_path)
            self.cursor = self.conn.cursor()
        except sqlite3.Error as e:
            print(f"数据库连接错误: {e}")
    
    def create_tables(self):
        """创建所需的表"""
        # 资料表
        self.cursor.execute('''
        CREATE TABLE IF NOT EXISTS materials (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            file_name TEXT NOT NULL,
            content_text TEXT NOT NULL,
            upload_time TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
        ''')
        
        # 题目表
        self.cursor.execute('''
        CREATE TABLE IF NOT EXISTS questions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            material_id INTEGER,
            type TEXT, -- 'single_choice' or 'fill_blank'
            knowledge_tag TEXT,
            question_text TEXT,
            options_json TEXT, -- JSON string for A/B/C/D
            answer TEXT,
            explanation TEXT,
            FOREIGN KEY(material_id) REFERENCES materials(id)
        )
        ''')
        
        # 练习记录表
        self.cursor.execute('''
        CREATE TABLE IF NOT EXISTS practice_logs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            start_time TIMESTAMP,
            total_count INTEGER,
            first_round_correct_rate REAL,
            weak_points_json TEXT -- JSON string: [{"tag": "力学", "count": 3}]
        )
        ''')
        
        self.conn.commit()
    
    def close(self):
        """关闭数据库连接"""
        if self.conn:
            self.conn.close()
    
    # 资料表操作
    def add_material(self, file_name, content_text):
        """添加资料"""
        self.cursor.execute(
            "INSERT INTO materials (file_name, content_text) VALUES (?, ?)",
            (file_name, content_text)
        )
        self.conn.commit()
        return self.cursor.lastrowid
    
    def get_all_materials(self):
        """获取所有资料"""
        self.cursor.execute("SELECT * FROM materials ORDER BY upload_time DESC")
        return self.cursor.fetchall()
    
    def get_material_by_id(self, material_id):
        """根据ID获取资料"""
        self.cursor.execute("SELECT * FROM materials WHERE id = ?", (material_id,))
        return self.cursor.fetchone()
    
    def delete_material(self, material_id):
        """删除资料"""
        # 先删除相关题目
        self.cursor.execute("DELETE FROM questions WHERE material_id = ?", (material_id,))
        # 再删除资料
        self.cursor.execute("DELETE FROM materials WHERE id = ?", (material_id,))
        self.conn.commit()
    
    # 题目表操作
    def add_question(self, material_id, type, knowledge_tag, question_text, options_json, answer, explanation):
        """添加题目"""
        self.cursor.execute(
            "INSERT INTO questions (material_id, type, knowledge_tag, question_text, options_json, answer, explanation) VALUES (?, ?, ?, ?, ?, ?, ?)",
            (material_id, type, knowledge_tag, question_text, options_json, answer, explanation)
        )
        self.conn.commit()
        return self.cursor.lastrowid
    
    def batch_add_questions(self, questions):
        """批量添加题目"""
        self.cursor.executemany(
            "INSERT INTO questions (material_id, type, knowledge_tag, question_text, options_json, answer, explanation) VALUES (?, ?, ?, ?, ?, ?, ?)",
            questions
        )
        self.conn.commit()
        return self.cursor.rowcount
    
    def get_questions_by_material_id(self, material_id):
        """根据资料ID获取题目"""
        self.cursor.execute("SELECT * FROM questions WHERE material_id = ?", (material_id,))
        return self.cursor.fetchall()
    
    def get_all_questions(self):
        """获取所有题目"""
        self.cursor.execute("SELECT * FROM questions")
        return self.cursor.fetchall()
    
    def delete_questions_by_material_id(self, material_id):
        """根据资料ID删除题目"""
        self.cursor.execute("DELETE FROM questions WHERE material_id = ?", (material_id,))
        self.conn.commit()
        return self.cursor.rowcount
    
    # 练习记录表操作
    def add_practice_log(self, start_time, total_count, first_round_correct_rate, weak_points):
        """添加练习记录"""
        weak_points_json = json.dumps(weak_points)
        self.cursor.execute(
            "INSERT INTO practice_logs (start_time, total_count, first_round_correct_rate, weak_points_json) VALUES (?, ?, ?, ?)",
            (start_time, total_count, first_round_correct_rate, weak_points_json)
        )
        self.conn.commit()
        return self.cursor.lastrowid
    
    def get_all_practice_logs(self):
        """获取所有练习记录"""
        self.cursor.execute("SELECT * FROM practice_logs ORDER BY start_time DESC")
        return self.cursor.fetchall()
    
    def get_recent_practice_logs(self, limit=10):
        """获取最近的练习记录"""
        self.cursor.execute("SELECT * FROM practice_logs ORDER BY start_time DESC LIMIT ?", (limit,))
        return self.cursor.fetchall()