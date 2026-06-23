import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report
import joblib

def train_placement_model(dataset_path="placement_dataset.csv", model_path="placement_model.pkl"):
    print("Loading dataset...")
    if not pd.io.common.file_exists(dataset_path):
        raise FileNotFoundError(f"Dataset not found at {dataset_path}. Please run dataset_generator.py first.")
        
    df = pd.read_csv(dataset_path)
    
    # Separate features and target
    X = df.drop(columns=['Placement_Status'])
    y = df['Placement_Status']
    
    # Train-test split (80/20 split)
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)
    
    print(f"Training set size: {X_train.shape[0]}")
    print(f"Testing set size: {X_test.shape[0]}")
    
    # Initialize and train Random Forest Classifier
    # We set random_state for reproducibility and hyperparams for a solid model
    model = RandomForestClassifier(n_estimators=100, max_depth=10, random_state=42, n_jobs=-1)
    
    print("Training Random Forest Classifier...")
    model.fit(X_train, y_train)
    
    # Predictions
    y_pred = model.predict(X_test)
    y_prob = model.predict_proba(X_test)[:, 1]
    
    # Accuracy
    accuracy = accuracy_score(y_test, y_pred)
    print("\n" + "="*50)
    print(f"MODEL ACCURACY: {accuracy * 100:.2f}%")
    print("="*50)
    
    # Confusion Matrix
    cm = confusion_matrix(y_test, y_pred)
    print("\nCONFUSION MATRIX:")
    print(cm)
    
    # Classification Report
    cr = classification_report(y_test, y_pred, target_names=["Not Placed", "Placed"])
    print("\nCLASSIFICATION REPORT:")
    print(cr)
    
    # Feature Importances
    importances = model.feature_importances_
    features = X.columns
    feature_imp_df = pd.DataFrame({'Feature': features, 'Importance': importances}).sort_values(by='Importance', ascending=False)
    
    print("\nFEATURE IMPORTANCES:")
    print(feature_imp_df.to_string(index=False))
    
    # Save Model
    # We serialize the trained model and feature names together for safe loading
    model_data = {
        'model': model,
        'features': list(X.columns)
    }
    joblib.dump(model_data, model_path)
    print(f"\nModel saved successfully as '{model_path}'")

if __name__ == "__main__":
    train_placement_model()
