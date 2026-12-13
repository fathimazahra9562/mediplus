pipeline {
    agent any

    stages {
        stage('Checkout') {
            steps {
                echo 'Mediplus pipeline started'
                checkout scm
            }
        }

        stage('Python Version') {
            steps {
                sh 'python3 --version'
            }
        }

        stage('Install Dependencies') {
            steps {
                sh '''
                    python3 -m venv jenkins-venv
                    . jenkins-venv/bin/activate
                    pip install --upgrade pip
                    pip install -r requirements.txt
                '''
            }
        }

        stage('Django Check') {
            steps {
                sh '''
                    . jenkins-venv/bin/activate
                    python manage.py check
                '''
            }
        }

        stage('Bandit SAST') {
            steps {
                sh '''
                    . jenkins-venv/bin/activate
                    bandit -r admin_app user_app mediplus
                '''
            }
        }

        stage('Dependency Scan') {
            steps {
                sh '''
                    . jenkins-venv/bin/activate
                    pip-audit -r requirements.txt
                '''
            }
        }
    }
}
