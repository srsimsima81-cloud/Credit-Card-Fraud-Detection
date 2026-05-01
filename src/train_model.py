import os
import joblib
import matplotlib.pyplot as plt

from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report, confusion_matrix, ConfusionMatrixDisplay, roc_curve, auc
from imblearn.over_sampling import SMOTE

from preprocess import load_and_split

# =====================================================
# FOLDER SETUP
# =====================================================
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

MODEL_DIR = os.path.join(BASE_DIR, "models")
OUTPUT_DIR = os.path.join(BASE_DIR, "outputs")
IMAGE_DIR = os.path.join(BASE_DIR, "images")

os.makedirs(MODEL_DIR, exist_ok=True)
os.makedirs(OUTPUT_DIR, exist_ok=True)
os.makedirs(IMAGE_DIR, exist_ok=True)

# =====================================================
# TRAIN FUNCTION
# =====================================================
def train():

    X_train, X_test, y_train, y_test, scaler = load_and_split()

    # Handle imbalance
    sm = SMOTE(random_state=42)
    X_train_sm, y_train_sm = sm.fit_resample(X_train, y_train)

    # Model
    model = RandomForestClassifier(
        n_estimators=150,
        max_depth=8,
        random_state=42
    )

    model.fit(X_train_sm, y_train_sm)

    # Predictions
    y_pred = model.predict(X_test)
    y_prob = model.predict_proba(X_test)[:, 1]

    # =====================================================
    # 1. CLASSIFICATION REPORT (OUTPUTS)
    # =====================================================
    report = classification_report(y_test, y_pred)

    with open(os.path.join(OUTPUT_DIR, "classification_report.txt"), "w") as f:
        f.write(report)

    print("Classification Report Saved")

    # =====================================================
    # 2. CONFUSION MATRIX (IMAGES + OUTPUTS)
    # =====================================================
    cm = confusion_matrix(y_test, y_pred)
    disp = ConfusionMatrixDisplay(confusion_matrix=cm)
    disp.plot()

    plt.title("Confusion Matrix")
    plt.savefig(os.path.join(IMAGE_DIR, "confusion_matrix.png"))
    plt.close()

    # =====================================================
    # 3. ROC CURVE
    # =====================================================
    fpr, tpr, _ = roc_curve(y_test, y_prob)
    roc_auc = auc(fpr, tpr)

    plt.figure()
    plt.plot(fpr, tpr, label=f"AUC = {roc_auc:.2f}")
    plt.plot([0,1],[0,1],'--')

    plt.title("ROC Curve")
    plt.legend()

    
    plt.savefig(os.path.join(IMAGE_DIR, "roc_curve.png"))
    plt.close()

    # =====================================================
    # 4. SAVE MODEL
    # =====================================================
    joblib.dump(model, os.path.join(MODEL_DIR, "fraud_model.pkl"))
    joblib.dump(scaler, os.path.join(MODEL_DIR, "scaler.pkl"))

    print("✅ Model + Outputs + Images Saved Successfully")

# =====================================================
# RUN
# =====================================================
if __name__ == "__main__":
    train()