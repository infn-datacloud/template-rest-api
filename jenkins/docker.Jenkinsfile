#!groovy
@Library('jenkins-libraries') _

pipeline {
    agent {
        node { label 'jenkins-node-label-1' }
    }

    environment {
        PROJECT_NAME = 'app-rest-api'
        DOCKERFILE = './docker/Dockerfile'
    }

    triggers {
        cron("${dockerRepository.periodicTrigger(env.BRANCH_NAME)}")
    }
    
    stages {
        stage('Create and push images') {
            parallel {
                stage('Image for single instance deployment with python 3.12 published on Harbor') {
                    steps {
                        script {
                            dockerRepository.buildAndPushImage(
                                imageName: "${PROJECT_NAME}",
                                dockerfile: "${DOCKERFILE}",
                                registryType: 'harbor2',
                                pythonVersion: '3.12',
                                isLatest: true
                            )
                        }
                    }
                }
                stage('Image for single instance deployment with python 3.12 published on DockerHub') {
                    steps {
                        script {
                            dockerRepository.buildAndPushImage(
                                imageName: "${PROJECT_NAME}",
                                dockerfile: "${DOCKERFILE}",
                                registryType: 'dockerhub',
                                pythonVersion: '3.12',
                                isLatest: true
                            )
                        }
                    }
                }
            }
        }
    }
}
