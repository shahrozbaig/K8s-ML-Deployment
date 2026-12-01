
pipeline {
    agent any

    stages {
        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        stage('Validate Project') {
            steps {
                sh '''
                    echo "Checking project files..."

                    test -f ml/serving/app.py
                    test -f ml/serving/iris_model.joblib
                    test -f ml/serving/Dockerfile
                    test -f kubernetes/deployment.yaml
                    test -f kubernetes/service.yaml

                    echo "All required files are present!"
                '''
            }
        }

        stage('Build Status') {
            steps {
                echo 'Iris MLOps CI pipeline completed successfully!'
            }
        }
    }
}

