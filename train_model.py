
import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import LabelEncoder
from sklearn.metrics import accuracy_score, classification_report

# 1. Load dataset
data = pd.read_csv('dataset/placement_data.csv')

# 2. Select input features
features = [
    'CGPA',
    'Internships',
    'Projects',
    'Workshops/Certifications',
    'AptitudeTestScore',
    'SoftSkillsRating',
    'ExtracurricularActivities',
    'PlacementTraining',
    'SSC_Marks',
    'HSC_Marks'
]

X = data[features]
y = data['PlacementStatus']

# 3. Convert Yes/No values into numbers
X = X.copy()

X['ExtracurricularActivities'] = (
    X['ExtracurricularActivities'].map({'No': 0, 'Yes': 1})
)

X['PlacementTraining'] = (
    X['PlacementTraining'].map({'No': 0, 'Yes': 1})
)

# 4. Convert target labels into numbers
encoder = LabelEncoder()
y = encoder.fit_transform(y)

# 5. Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

# 6. Train Random Forest model
model = RandomForestClassifier(
    n_estimators=100,
    random_state=42
)

model.fit(X_train, y_train)

# 7. Evaluate model
predictions = model.predict(X_test)

accuracy = accuracy_score(y_test, predictions)

print("PLACEMENT PREDICTION MODEL")
print("-------------------------")
print("Accuracy:", round(accuracy * 100, 2), "%")
print(classification_report(
    y_test,
    predictions,
    target_names=encoder.classes_
))

# 8. Save model and encoder
joblib.dump(model, 'predictor/model.pkl')
joblib.dump(encoder, 'predictor/label_encoder.pkl')

print("Model saved successfully!")
