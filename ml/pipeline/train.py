
import joblib
import mlflow
import mlflow.sklearn

from pathlib import Path

from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report


PROJECT_ROOT = Path(__file__).resolve().parents[2]

MODEL_DIR = PROJECT_ROOT / "ml" / "serving"
MODEL_PATH = MODEL_DIR / "iris_model.joblib"

# MLflow local tracking database
mlflow.set_tracking_uri(
    f"sqlite:///{PROJECT_ROOT / 'mlflow.db'}"
)

mlflow.set_experiment("iris-classification")


def train_model():

    print("Loading Iris dataset...")

    iris = load_iris()

    X = iris.data
    y = iris.target

    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.2,
        random_state=42,
        stratify=y
    )

    n_estimators = 200
    random_state = 21

    with mlflow.start_run():

        print("Training Random Forest model...")

        model = RandomForestClassifier(
            n_estimators=n_estimators,
            random_state=random_state
        )

        model.fit(X_train, y_train)

        predictions = model.predict(X_test)

        accuracy = accuracy_score(y_test, predictions)

        print("\nAccuracy:", accuracy)

        print("\nClassification Report:")
        print(classification_report(
            y_test,
            predictions,
            target_names=iris.target_names
        ))

        MODEL_DIR.mkdir(parents=True, exist_ok=True)

        joblib.dump(
            {
                "model": model,
                "target_names": iris.target_names.tolist(),
                "feature_names": iris.feature_names
            },
            MODEL_PATH
        )

        # Track experiment parameters
        mlflow.log_param("algorithm", "RandomForest")
        mlflow.log_param("n_estimators", n_estimators)
        mlflow.log_param("random_state", random_state)
        mlflow.log_param("test_size", 0.2)

        # Track evaluation metrics
        mlflow.log_metric("accuracy", accuracy)

        # Save model as an experiment artifact
        mlflow.log_artifact(str(MODEL_PATH))

        print("\nMLflow experiment recorded!")
        print("Model saved:", MODEL_PATH)


if __name__ == "__main__":
    train_model()

