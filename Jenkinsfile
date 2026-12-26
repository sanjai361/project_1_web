
pipeline {
    agent any

    triggers {
        pollSCM('H/2 * * * *')
    }

    environment {
        IMAGE_NAME = 'devops-week2-app'
        DOCKER_CREDENTIALS = 'dockerhub-credentials'
    }

    stages {

        stage('Pull Code from GitHub') {
            steps {
                checkout scm

                echo 'Successfully pulled latest GitHub code!'
            }
        }

        stage('Verify Code') {
            steps {
                sh 'ls -la'

                echo 'Verifying application files...'
            }
        }

        stage('Build Docker Image') {
            steps {
                script {
                    env.IMAGE_TAG = "v${BUILD_NUMBER}"
                }

                echo "Building Docker image: ${IMAGE_NAME}:${IMAGE_TAG}"

                sh '''
                    docker build -t ${IMAGE_NAME}:${IMAGE_TAG} .
                '''
            }
        }

        stage('Check Docker Images') {
            steps {
                sh 'docker images'
            }
        }

        stage('Push Image to Docker Hub') {
            steps {
                withCredentials([
                    usernamePassword(
                        credentialsId: "${DOCKER_CREDENTIALS}",
                        usernameVariable: 'DOCKER_USER',
                        passwordVariable: 'DOCKER_PASS'
                    )
                ]) {

                    sh '''
                        echo "$DOCKER_PASS" | docker login \
                        -u "$DOCKER_USER" --password-stdin

                        docker tag ${IMAGE_NAME}:${IMAGE_TAG} \
                        $DOCKER_USER/${IMAGE_NAME}:${IMAGE_TAG}

                        docker push \
                        $DOCKER_USER/${IMAGE_NAME}:${IMAGE_TAG}

                        docker logout
                    '''
                }
            }
        }

        stage('Verify Docker Hub Image') {
            steps {
                echo "Successfully pushed Docker image!"

                echo "Image: ${IMAGE_NAME}:${IMAGE_TAG}"
            }
        }
    }

    post {
        success {
            echo 'CI/CD Pipeline completed successfully!'
        }

        failure {
            echo 'CI/CD Pipeline failed. Check Console Output.'
        }

        always {
            echo 'Jenkins Pipeline execution completed.'
        }
    }
}
