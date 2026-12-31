
pipeline {
    agent any

    stages {
        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        stage('Install dependencies') {
            steps {
                bat 'python -m pip install -r requirements.txt'
            }
        }

        stage('Run basic validation') {
            steps {
                bat 'python -m py_compile app.py'
            }
        }

        stage('Build Docker image') {
            steps {
                bat 'docker build -t fake-email-detector:latest .'
            }
        }
    }
}
