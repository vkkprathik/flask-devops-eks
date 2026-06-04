pipeline {
    agent any

    environment {
        IMAGE_NAME = "flask-devops-app"
        IMAGE_TAG  = "${BUILD_NUMBER}"
    }

    stages {

        stage('Checkout') {
            steps {
                echo 'Cloning repository...'
                checkout scm
            }
        }

        stage('Build Docker Image') {
            steps {
                echo 'Building Docker image...'
                sh "docker build -t ${IMAGE_NAME}:${IMAGE_TAG} ."
                sh "docker tag ${IMAGE_NAME}:${IMAGE_TAG} ${IMAGE_NAME}:latest"
            }
        }

        stage('Test') {
            steps {
                echo 'Running tests...'
                sh """
                    docker run --rm ${IMAGE_NAME}:${IMAGE_TAG} \
                    python -c "from app import app; print('App import OK')"
                """
            }
        }

        stage('Push to ECR') {
            steps {
                echo 'Pushing to AWS ECR...'
                sh """
                    aws ecr get-login-password --region us-east-1 | \
                    docker login --username AWS --password-stdin \
                    \$ECR_REGISTRY
                """
                sh "docker tag ${IMAGE_NAME}:${IMAGE_TAG} \$ECR_REGISTRY/${IMAGE_NAME}:${IMAGE_TAG}"
                sh "docker push \$ECR_REGISTRY/${IMAGE_NAME}:${IMAGE_TAG}"
            }
        }

        stage('Deploy to Kubernetes') {
            steps {
                echo 'Deploying to Kubernetes...'
                sh "kubectl set image deployment/flask-app flask-app=\$ECR_REGISTRY/${IMAGE_NAME}:${IMAGE_TAG}"
                sh "kubectl rollout status deployment/flask-app"
            }
        }
    }

    post {
        success {
            echo 'Pipeline succeeded!'
        }
        failure {
            echo 'Pipeline failed!'
        }
    }
}