from sqlalchemy import create_engine
import os

# Konfigurasi database MySQL (silakan sesuaikan dengan kredensial Anda)
DB_USER = os.getenv("DB_USER", "root")
DB_PASSWORD = os.getenv("DB_PASSWORD", "")
DB_HOST = os.getenv("DB_HOST", "localhost")
DB_PORT = os.getenv("DB_PORT", "3306")
DB_NAME = os.getenv("DB_NAME", "bi_tokopedia") # Ganti dengan nama database Anda

connection_string = f"mysql+pymysql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}"

try:
    engine = create_engine(connection_string)
except Exception as e:
    print(f"Error connecting to database: {e}")
