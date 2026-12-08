pipeline {
    agent any

    triggers {
        pollSCM('H/2 * * * *')
    }

    environment {
        // A MODIFIER : votre nom d'utilisateur Docker Hub (en minuscules)
        DOCKERHUB_USER = 'aminabenkhay'
        IMAGE          = "${DOCKERHUB_USER}/flask-cicd-app"
        DOCKERHUB      = credentials('dockerhub-creds')
    }

    stages {
        stage('1 - Recuperer le code depuis GitHub') {
            steps {
                checkout scm
            }
        }

        stage('2 - Installer les dependances') {
            steps {
                sh '''
                    python3 -m venv venv
                    venv/bin/pip install --upgrade pip
                    venv/bin/pip install -r requirements-dev.txt
                '''
            }
        }

        stage('3 - Tests unitaires') {
            steps {
                sh 'venv/bin/python -m pytest -v --junitxml=report.xml'
            }
            post {
                always {
                    junit allowEmptyResults: true, testResults: 'report.xml'
                }
            }
        }

        stage('4 - Construire l image Docker') {
            steps {
                sh '''
                    docker build -t $IMAGE:$BUILD_NUMBER -t $IMAGE:latest .
                    docker images $IMAGE
                '''
            }
        }

        stage('5 - Publier sur Docker Hub') {
            steps {
                sh '''
                    echo $DOCKERHUB_PSW | docker login -u $DOCKERHUB_USR --password-stdin
                    docker push $IMAGE:$BUILD_NUMBER
                    docker push $IMAGE:latest
                    docker logout
                '''
            }
        }

        stage('6 - Recuperer l image depuis Docker Hub') {
            steps {
                sh '''
                    docker rmi $IMAGE:$BUILD_NUMBER $IMAGE:latest || true
                    docker pull $IMAGE:$BUILD_NUMBER
                '''
            }
        }

        stage('7 - Deployer le conteneur') {
            steps {
                sh '''
                    docker network inspect cicd-net >/dev/null 2>&1 || docker network create cicd-net
                    docker rm -f flask-app || true
                    docker run -d --name flask-app --network cicd-net -p 5001:5000 $IMAGE:$BUILD_NUMBER
                    docker ps --filter name=flask-app
                '''
            }
        }

        stage('8 - Verifier l application') {
            steps {
                sh '''
                    for i in 1 2 3 4 5 6 7 8 9 10; do
                        if curl -fsS http://flask-app:5000/health; then
                            echo
                            echo "Application OK"
                            exit 0
                        fi
                        echo "Tentative $i : application pas encore prete..."
                        sleep 3
                    done
                    echo "Application KO"
                    docker logs flask-app
                    exit 1
                '''
            }
        }
    }

    post {
        success {
            echo 'Pipeline termine avec succes : application disponible sur http://localhost:5001'
        }
        failure {
            echo 'Pipeline en echec : consulter la Console Output.'
        }
    }
}