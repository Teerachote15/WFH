import os
import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split

# =================================================
# 0️⃣ BASE PATH
# =================================================
BASE_PATH = r"C:\Users\mossl\OneDrive\Desktop\Work\DBwork"

RAW_ZONE = os.path.join(BASE_PATH, "Raw Zone")
STAGING_ZONE = os.path.join(BASE_PATH, "Staging Zone")
CLEANSING_ZONE = os.path.join(BASE_PATH, "Cleansing Zone")
PRESENTATION_ZONE = os.path.join(BASE_PATH, "Presentation Zone")
PREDICTION_ZONE = os.path.join(BASE_PATH, "Prediction Zone")

# สร้างโฟลเดอร์ถ้ายังไม่มี
for folder in [RAW_ZONE, STAGING_ZONE, CLEANSING_ZONE, PRESENTATION_ZONE, PREDICTION_ZONE]:
    os.makedirs(folder, exist_ok=True)

RAW_FILE = os.path.join(RAW_ZONE, "work_from_home_burnout_dataset.csv")
STAGING_FILE = os.path.join(STAGING_ZONE, "staging_data.csv")
CLEAN_FILE = os.path.join(CLEANSING_ZONE, "cleaned_data.csv")
KPI_FILE = os.path.join(PRESENTATION_ZONE, "kpi_summary.csv")

# =================================================
# 1️⃣ RAW ZONE
# =================================================
print("\n📥 RAW ZONE")

if not os.path.exists(RAW_FILE):
    raise FileNotFoundError(f"❌ ไม่พบไฟล์ใน Raw Zone: {RAW_FILE}")

raw_df = pd.read_csv(RAW_FILE)
print("Raw Data Shape:", raw_df.shape)

# =================================================
# 2️⃣ STAGING ZONE
# =================================================
print("\n📦 STAGING ZONE")

staging_df = raw_df.copy()

# จัด format column
staging_df.columns = staging_df.columns.str.strip()
staging_df.columns = staging_df.columns.str.replace(" ", "_")

staging_df.to_csv(STAGING_FILE, index=False)
print("✅ Saved to Staging Zone")

# =================================================
# 3️⃣ CLEANSING ZONE
# =================================================
print("\n🧹 CLEANSING ZONE")

df = staging_df.copy()

# ลบข้อมูลซ้ำ
df = df.drop_duplicates()

# เติมค่า missing numeric ด้วย median
numeric_cols = df.select_dtypes(include=np.number).columns
df[numeric_cols] = df[numeric_cols].fillna(df[numeric_cols].median())

# กรองค่าผิดปกติ
if "Working_Hours_per_Day" in df.columns:
    df = df[df["Working_Hours_per_Day"] <= 24]

df.to_csv(CLEAN_FILE, index=False)
print("✅ Cleaned data saved")

# =================================================
# 4️⃣ PRESENTATION ZONE
# =================================================
print("\n📊 PRESENTATION ZONE")

summary = {
    "Total_Employees": len(df)
}

if "Productivity_Score" in df.columns:
    summary["Avg_Productivity"] = round(df["Productivity_Score"].mean(), 2)

if "Working_Hours_per_Day" in df.columns:
    summary["Avg_Working_Hours"] = round(df["Working_Hours_per_Day"].mean(), 2)

summary_df = pd.DataFrame([summary])
summary_df.to_csv(KPI_FILE, index=False)

print("✅ KPI Summary saved")

# =================================================
# 5️⃣ PREDICTION ZONE (Prepare Train/Test Only)
# =================================================
print("\n🤖 PREDICTION ZONE")

TARGET = "burnout_risk"

if TARGET in df.columns:

    # แยก Target ก่อน
    y = df[TARGET]

    # เอาทุก column ยกเว้น target และ user_id
    X = df.drop(columns=[TARGET])

    if "user_id" in X.columns:
        X = X.drop(columns=["user_id"])

    print("🎯 Target:", TARGET)
    print("📌 Features:", X.columns.tolist())

    from sklearn.model_selection import train_test_split

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )

    X_train.to_csv(os.path.join(PREDICTION_ZONE, "X_train.csv"), index=False)
    X_test.to_csv(os.path.join(PREDICTION_ZONE, "X_test.csv"), index=False)
    y_train.to_csv(os.path.join(PREDICTION_ZONE, "y_train.csv"), index=False)
    y_test.to_csv(os.path.join(PREDICTION_ZONE, "y_test.csv"), index=False)

    print("✅ Train/Test datasets prepared")

else:
    print("❌ ไม่พบ Target Column")