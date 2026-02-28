import os
import pandas as pd
from sqlalchemy import create_engine

# =================================================
# CONFIG
# =================================================
BASE_PATH = r"C:\Users\mossl\OneDrive\Desktop\Work\DBwork"

MYSQL_USER = "root"
MYSQL_PASSWORD = "1234"   
MYSQL_HOST = "localhost"
MYSQL_DB = "burnout_dw"

engine = create_engine(
    f"mysql+pymysql://{MYSQL_USER}:{MYSQL_PASSWORD}@{MYSQL_HOST}/{MYSQL_DB}"
)

# =================================================
# FILE PATHS
# =================================================
files = {
    "raw_data": os.path.join(BASE_PATH, "Raw Zone", "work_from_home_burnout_dataset.csv"),
    "staging_data": os.path.join(BASE_PATH, "Staging Zone", "staging_data.csv"),
    "cleaned_data": os.path.join(BASE_PATH, "Cleansing Zone", "cleaned_data.csv"),
    "kpi_summary": os.path.join(BASE_PATH, "Presentation Zone", "kpi_summary.csv"),
    "prediction_X_train": os.path.join(BASE_PATH, "Prediction Zone", "X_train.csv"),
    "prediction_X_test": os.path.join(BASE_PATH, "Prediction Zone", "X_test.csv"),
    "prediction_y_train": os.path.join(BASE_PATH, "Prediction Zone", "y_train.csv"),
    "prediction_y_test": os.path.join(BASE_PATH, "Prediction Zone", "y_test.csv"),
}

# =================================================
# LOAD TO MYSQL
# =================================================
print("\n🚀 Loading Data to MySQL...\n")

for table_name, path in files.items():

    if os.path.exists(path):

        df = pd.read_csv(path)

        df.to_sql(
            name=table_name,
            con=engine,
            if_exists="replace",   # replace table ถ้ามีอยู่แล้ว
            index=False
        )

        print(f"✅ Loaded: {table_name}")

    else:
        print(f"❌ File not found: {path}")

print("\n🎉 All Zones Loaded to MySQL Successfully!")