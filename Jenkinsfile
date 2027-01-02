
pipeline {
    agent any

    triggers {
        pollSCM('H/2 * * * *')
    }

    environment {
        IMAGE_NAME = 'devops-week2-app'
        DOCKER_CREDENTIALS = 'dockerhub-credentials'
        EC2_CREDENTIALS = 'ec2-ssh-key'
        EC2_HOST = 'ec2-3-110-154-14.ap-south-1.compute.amazonaws.com'
        EC2_USER = 'ec2-user'
        APP_PORT = '8000'
    }

    stages {

        stage('Pull Code from GitHub') {
            steps {
                checkout scm
                echo 'GitHub code pulled successfully!'
            }
        }

        stage('Verify Code') {
            steps {
                sh 'ls -la'
            }
        }

        stage('Build Docker Image') {
            steps {
                script {
                    env.IMAGE_TAG = "v${BUILD_NUMBER}"
                }

                sh '''
                    docker build \
                    -t ${IMAGE_NAME}:${IMAGE_TAG} .
                '''
            }
        }

        stage('Check Docker Images') {
            steps {
                sh 'docker images'
            }
        }

        stage('Push to Docker Hub') {
            steps {
                withCredentials([
                    usernamePassword(
                        credentialsId: 'dockerhub-credentials',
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

        stage('Deploy to AWS EC2') {
            steps {
                withCredentials([
                    usernamePassword(
                        credentialsId: 'dockerhub-credentials',
                        usernameVariable: 'DOCKER_USER',
                        passwordVariable: 'DOCKER_PASS'
                    ),
                    sshUserPrivateKey(
                        credentialsId: 'ec2-ssh-key',
                        keyFileVariable: 'SSH_KEY',
                        usernameVariable: 'SSH_USER'
                    )
                ]) {
                    sh '''
                     # Login to Docker Hub on EC2
                     printf '%s' "$DOCKER_PASS" | \
                ssh -i "$SSH_KEY" \
                -o StrictHostKeyChecking=no \
                $SSH_USER@$EC2_HOST \
                "docker login -u '$DOCKER_USER' --password-stdin"
                '''


                    sh '''
                        ssh -i "$SSH_KEY" \
                        -o StrictHostKeyChecking=yes \
                        $SSH_USER@$EC2_HOST \
                        "docker pull $DOCKER_USER/$IMAGE_NAME:$IMAGE_TAG &&
                         docker stop my-python-app || true"
                    '''

                    sh '''
                        ssh -i "$SSH_KEY" \
                        -o StrictHostKeyChecking=yes \
                        $SSH_USER@$EC2_HOST \
                        "docker rm my-python-app || true"
                    '''

                    sh '''
                        ssh -i "$SSH_KEY" \
                        -o StrictHostKeyChecking=yes \
                        $SSH_USER@$EC2_HOST \
                        "docker run -d \
                         --name my-python-app \
                         --restart unless-stopped \
                         -p 80:8000 \
                         $DOCKER_USER/$IMAGE_NAME:$IMAGE_TAG"
                    '''
                }
            }
        }
        stage('Verify AWS Authentication') {
          steps {
             withCredentials([
             usernamePassword(
                credentialsId: 'aws-lambda-invoke',
                usernameVariable: 'AWS_ACCESS_KEY_ID',
                passwordVariable: 'AWS_SECRET_ACCESS_KEY'
            )
        ]) {
            sh '''
            
                export AWS_DEFAULT_REGION=ap-south-1

                aws lambda invoke \
                    --function-name devops-ec2-health-check \
                    --payload '{}' \
                    --cli-binary-format raw-in-base64-out \
                    lambda-response.json

                cat lambda-response.json
            
            '''
        }
    }
}
    }

    post {
        success {
            echo 'Application successfully deployed to AWS EC2!'
        }

        failure {
            echo 'Pipeline failed. Check Jenkins Console Output.'
        }

        always {
            echo 'CI/CD execution completed.'
        }
    }
}
