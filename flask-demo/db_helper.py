from datetime import datetime

import pymysql
from pymysql.cursors import DictCursor

# 資料庫連線設定
DB_CONFIG = {
    "host": "127.0.0.1",
    "port": 3307,
    "user": "root",          # 請替換為你的帳號
    "password": "1234567890",  # 請替換為你的密碼
    "database": "TESTDB",
    "charset": "utf8mb4",
    "cursorclass": DictCursor  # 讓查詢結果直接以 dict 格式回傳
}

def get_all_staff():
    """撈取 Staff 資料表的所有資料"""
    connection = None
    try:
        connection = pymysql.connect(**DB_CONFIG)
        with connection.cursor() as cursor:
            sql = """
                SELECT 
                    ID, Name, DeptId, Age, Gender, Salary, 
                    DATE_FORMAT(recordDt, '%Y-%m-%d %H:%i:%s') AS recordDt 
                FROM Staff
            """
            cursor.execute(sql)
            result = cursor.fetchall()
            return result
    except Exception as e:
        print(f"Database query error: {e}")
        raise e
    finally:
        if connection:
            connection.close()

def insert_staff(staff_data):
    """新增一筆員工資料至 Staff 資料表"""
    connection = None
    try:
        connection = pymysql.connect(**DB_CONFIG)
        with connection.cursor() as cursor:
            sql = """
                INSERT INTO Staff (ID, Name, DeptId, Age, Gender, Salary, recordDt)
                VALUES (%s, %s, %s, %s, %s, %s, %s)
            """
            # 若前端未傳入 recordDt，則自動帶入系統當前時間
            record_dt = staff_data.get("recordDt") or datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            
            values = (
                staff_data["ID"],
                staff_data["Name"],
                staff_data["DeptId"],
                staff_data.get("Age"),      # 允許為 None (對應資料庫 NULL)
                staff_data.get("Gender"),   # 允許為 None
                staff_data.get("Salary"),   # 允許為 None
                record_dt
            )
            cursor.execute(sql, values)
        
        # 寫入操作必須執行 commit 才會真正存入資料庫
        connection.commit()
        return True
    except pymysql.err.IntegrityError as e:
        # 攔截主鍵重複 (Duplicate entry) 等完整性錯誤
        if connection:
            connection.rollback()
        raise ValueError(f"員工 ID '{staff_data.get('ID')}' 已存在或資料格式違反限制") from e
    except Exception as e:
        if connection:
            connection.rollback()
        raise e
    finally:
        if connection:
            connection.close()