pipeline {
    agent any
    stages {
        stage('Checkout') {
            steps { checkout scm }
        }
        stage('Install dependencies') {
            steps {
                sh 'python3 -m pip install -r requirements.txt'
            }
        }
        stage('Run basic validation') {
            steps {
                sh 'python3 -m py_compile app.py'
            }
        }
        stage('Build Docker image') {
            steps {
                sh 'docker build -t fake-email-detector:latest .'
            }
        }
    }
}
