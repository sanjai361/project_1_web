
pipeline {
    agent any

    triggers {
        pollSCM('H/2 * * * *')
    }

    stages {
        stage('Pull Code from GitHub') {
            steps {
                checkout scm
                echo 'Code successfully pulled from GitHub!'
            }
        }

        stage('Verify Code') {
            steps {
                sh 'ls -la'
                echo 'Code successfully pulled from GitHub!'
            }
        }
        stage('Build'){
            steps {
                echo 'Building latest code'
                sh 'docker build -t devops-week2-app:v1 .'
            }
        }
        stage('Check Docker images') {
            steps {
                sh 'docker images'
            }
        }
    }
}
