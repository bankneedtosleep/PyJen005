pipeline {
    agent any

    stages {
        stage('Build') {
            steps {
                bat 'build.bat'
            }
        }
        stage('Test') {
            steps {
                bat 'python -m unittest -v'
            }
        }
        stage('Deploy') {
            steps {
                bat 'deploy.bat'
            }
        }
    }

    post {
        success {
            echo 'PyJen005 pipeline succeeded: build, test, and deploy.'
        }
        failure {
            echo 'PyJen005 pipeline failed.'
        }
    }
}
