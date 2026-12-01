
pipeline {
    agent any

    environment {
        IMAGE_NAME = 'iris-ml-api'
    }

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
                    test -f Dockerfile
                    test -f kubernetes/deployment.yaml
                    test -f kubernetes/service.yaml

                    echo "All required files are present!"
                '''
            }
        }

        stage('Build Docker Image') {
            steps {
                sh '''
                    echo "Building Iris ML API Docker image..."

                    docker build \
                        -t iris-ml-api:${BUILD_NUMBER} \
                        -t iris-ml-api:latest \
                        -f Dockerfile .

                    echo "Docker image built successfully!"
                '''
            }
        }

        stage('Verify Docker Image') {
            steps {
                sh '''
                    docker image inspect iris-ml-api:${BUILD_NUMBER}

                    echo "Docker image verification successful!"
                '''
            }
        }
    }

    post {
        success {
            echo 'Iris MLOps CI pipeline completed successfully!'
        }

        failure {
            echo 'Pipeline failed. Check the Console Output.'
        }
    }
}

