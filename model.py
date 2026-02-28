import pandas as pd
from sqlalchemy import create_engine
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.compose import ColumnTransformer
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report, accuracy_score
from imblearn.over_sampling import SMOTE
from imblearn.pipeline import Pipeline as ImbPipeline
import joblib
import os

# =====================================================
# DATABASE CONFIG
# =====================================================
MYSQL_USER = "root"
MYSQL_PASSWORD = "1234"
MYSQL_HOST = "localhost"
MYSQL_DB = "burnout_dw"

engine = create_engine(
    f"mysql+pymysql://{MYSQL_USER}:{MYSQL_PASSWORD}@{MYSQL_HOST}/{MYSQL_DB}"
)

# =====================================================
# 1️⃣ LOAD DATA
# =====================================================
print("📥 Loading data from MySQL...")
df = pd.read_sql("SELECT * FROM cleaned_data", engine)

TARGET = "burnout_risk"

# Drop unnecessary columns
drop_cols = ["user_id", "cleaned_timestamp"]
for col in drop_cols:
    if col in df.columns:
        df = df.drop(columns=[col])

print("\n📊 Original Class Distribution:")
print(df[TARGET].value_counts())
print(df[TARGET].value_counts(normalize=True) * 100)

# Split X, y
X = df.drop(columns=[TARGET, "burnout_score"])
y = df[TARGET]

# =====================================================
# 2️⃣ TRAIN TEST SPLIT (Stratified)
# =====================================================
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

print("\n📊 Train Distribution Before SMOTE:")
print(y_train.value_counts())

# =====================================================
# 3️⃣ PREPROCESSING
# =====================================================
numeric_features = X.select_dtypes(include=["int64", "float64"]).columns
categorical_features = X.select_dtypes(include=["object"]).columns

preprocessor = ColumnTransformer(
    transformers=[
        ("num", StandardScaler(), numeric_features),
        ("cat", OneHotEncoder(handle_unknown="ignore"), categorical_features),
    ]
)

# =====================================================
# 4️⃣ PIPELINE WITH SMOTE
# =====================================================
pipeline = ImbPipeline(steps=[
    ("preprocessor", preprocessor),
    ("smote", SMOTE(random_state=42)),
    ("model", RandomForestClassifier(
        random_state=42,
        n_estimators=300
    ))
])

# =====================================================
# 5️⃣ TRAIN MODEL
# =====================================================
print("\n🤖 Training model with SMOTE...")
pipeline.fit(X_train, y_train)

# =====================================================
# 6️⃣ EVALUATE
# =====================================================
y_pred = pipeline.predict(X_test)

print("\n🎯 Accuracy:", accuracy_score(y_test, y_pred))
print("\n📊 Classification Report:\n")
print(classification_report(y_test, y_pred))

# ตรวจสอบว่ามีการทำนาย High หรือไม่
all_pred = pipeline.predict(X)
print("\n📊 Prediction Distribution (All Data):")
print(pd.Series(all_pred).value_counts())

# =====================================================
# 7️⃣ SAVE MODEL
# =====================================================
os.makedirs("model_artifacts", exist_ok=True)
joblib.dump(pipeline, "model_artifacts/model_pipeline.pkl")

print("\n💾 Saved: model_artifacts/model_pipeline.pkl")