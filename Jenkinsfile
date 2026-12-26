
pipeline {
    agent any

    triggers {
        pollSCM('H/2 * * * *')
    }

    stages {
        stage('Pull Code from GitHub') {
            steps {
                git branch: 'main',
                    url: 'https://github.com/sanjai361/project_1_web'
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
