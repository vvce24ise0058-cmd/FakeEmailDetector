
pipeline {
    agent any

    environment {
        PYTHON = 'C:\\Users\\LENOVO\\AppData\\Local\\Programs\\Python\\Python314\\python.exe'
    }

    stages {
        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        stage('Install dependencies') {
            steps {
                bat '"%PYTHON%" -m pip install -r requirements.txt'
            }
        }

        stage('Run basic validation') {
            steps {
                bat '"%PYTHON%" -m py_compile app.py'
            }
        }

        stage('Build Docker image') {
            steps {
                bat '"C:\\Users\\LENOVO\\AppData\\Local\\Programs\\DockerDesktop\\resources\\bin\\docker.exe" build -t fake-email-detector:latest .'
            }
        }
    }
}
