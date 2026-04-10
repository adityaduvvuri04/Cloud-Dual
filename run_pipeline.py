import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import warnings
import pickle
from sklearn.preprocessing import LabelEncoder, StandardScaler
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report

warnings.filterwarnings('ignore')

print("Loading dataset...")
df = pd.read_csv('loan_data.csv')
print("Dataset Shape:", df.shape)

for col in df.columns:
    if pd.api.types.is_numeric_dtype(df[col]):
        df[col].fillna(df[col].median(), inplace=True)
    else:
        df[col].fillna(df[col].mode()[0], inplace=True)

le = LabelEncoder()
categorical_cols = df.select_dtypes(include=['object']).columns
for col in categorical_cols:
    df[col] = le.fit_transform(df[col])

X = df.drop('not.fully.paid', axis=1)
y = df['not.fully.paid']

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

scaler = StandardScaler()
X_train = scaler.fit_transform(X_train)
X_test = scaler.transform(X_test)

print("\nTraining Logistic Regression...")
log_reg = LogisticRegression()
log_reg.fit(X_train, y_train)

print("Training Random Forest...")
rf_clf = RandomForestClassifier(random_state=42)
rf_clf.fit(X_train, y_train)
print("\n")

def evaluate(model, name):
    y_pred = model.predict(X_test)
    print(f'--- {name} ---')
    print('Accuracy:', accuracy_score(y_test, y_pred))
    print('\nConfusion Matrix:\n', confusion_matrix(y_test, y_pred))
    print('\nClassification Report:\n', classification_report(y_test, y_pred))
    print('='*40)

evaluate(log_reg, 'Logistic Regression')
evaluate(rf_clf, 'Random Forest')

artifacts_dir = r"C:\Users\vempa\.gemini\antigravity\brain\dec5475b-efa6-4b15-a888-6cc05c3314a7"

plt.figure(figsize=(12, 8))
sns.heatmap(df.corr(), annot=False, cmap='coolwarm')
plt.title('Correlation Heatmap')
plt.savefig(f"{artifacts_dir}\\correlation_heatmap.png")
plt.close()

plt.figure(figsize=(6, 4))
sns.countplot(x='not.fully.paid', data=df)
plt.title('Loan Status Count (not.fully.paid)')
plt.savefig(f"{artifacts_dir}\\loan_status_count.png")
plt.close()

with open('loan_model.pkl', 'wb') as f:
    pickle.dump(rf_clf, f)
print('\nModel saved successfully as loan_model.pkl')
