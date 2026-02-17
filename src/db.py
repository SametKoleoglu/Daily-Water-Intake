import os
import sqlite3
import logging
from datetime import datetime
from typing import List, Tuple
from dotenv import load_dotenv

# Yapılandırma
load_dotenv()
DB_NAME = os.getenv("DB_NAME", "water_intake.db")
logger = logging.getLogger(__name__)

def init_db():
    """Veritabanı tablolarını oluşturur."""
    try:
        with sqlite3.connect(DB_NAME) as conn:
            cursor = conn.cursor()
            cursor.execute('''
            CREATE TABLE IF NOT EXISTS water_intakes (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id TEXT,
                timestamp TEXT,
                amount_ml INTEGER
            )
            ''')
            conn.commit()
    except sqlite3.Error as e:
        logger.error(f"Veritabanı hazırlama hatası: {e}")

def save_intake(user_id: str, amount_ml: int):
    """Kullanıcının su tüketimini kaydeder."""
    try:
        with sqlite3.connect(DB_NAME) as conn:
            cursor = conn.cursor()
            cursor.execute('''
            INSERT INTO water_intakes (user_id, timestamp, amount_ml)
            VALUES (?, ?, ?)
            ''', (user_id, datetime.now().strftime("%Y-%m-%d %H:%M:%S"), amount_ml))
            conn.commit()
    except sqlite3.Error as e:
        logger.error(f"Tüketim kaydetme hatası: {e}")
        raise

def get_history(user_id: str) -> List[Tuple[int, str]]:
    """Kullanıcının su tüketim geçmişini döndürür."""
    try:
        with sqlite3.connect(DB_NAME) as conn:
            cursor = conn.cursor()
            cursor.execute('''
            SELECT amount_ml, timestamp FROM water_intakes
            WHERE user_id = ?
            ORDER BY timestamp DESC
            ''', (user_id,))
            return cursor.fetchall()
    except sqlite3.Error as e:
        logger.error(f"Geçmiş getirme hatası: {e}")
        return []

# Modül yüklendiğinde tabloları oluştur
init_db()
