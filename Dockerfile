
FROM python:3.12-slim

WORKDIR /app

# Copy dependencies
COPY ml/serving/requirements.txt ./ml/serving/requirements.txt

# Install dependencies
RUN pip install --no-cache-dir -r ml/serving/requirements.txt

# Copy API and trained ML model
COPY ml/serving/app.py ./ml/serving/app.py
COPY ml/serving/iris_model.joblib ./ml/serving/iris_model.joblib

# API port
EXPOSE 8000

# Start FastAPI
CMD ["uvicorn", "ml.serving.app:app", "--host", "0.0.0.0", "--port", "8000"]

