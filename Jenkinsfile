[200~pipeline {
    agent any

    stages {
        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        stage('Python Version') {
            steps {
                sh 'python3 --version'
            }
        }

        stage('Create Virtual Environment') {
            steps {
                sh '''
                    python3 -m venv jenkins-venv
                    . jenkins-venv/bin/activate
                    python -m pip install --upgrade pip
                    pip install -r requirements.txt
                    pip install pip-audit bandit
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

        stage('SAST - Bandit') {
            steps {
                sh '''
                    . jenkins-venv/bin/activate
                    bandit -r . -x ./jenkins-venv,./venv,./.git
                '''
            }
        }

        stage('Dependency Scan') {
            steps {
                sh '''
                    . jenkins-venv/bin/activate
                    pip-audit -r requirements.txt --format json > pip-audit-report.json || true
                    echo "Dependency scan completed. Review pip-audit-report.json for vulnerabilities."
                '''
            }
        }
    }

    post {
        always {
            archiveArtifacts artifacts: 'pip-audit-report.json', allowEmptyArchive: true
        }
    }
}
