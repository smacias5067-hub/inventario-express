pipeline {
    agent any

    stages {

        stage('Validacion del codigo') {
            steps {
                echo 'Validando el codigo del proyecto...'
                sh 'python3 -m compileall -q src tests'
            }
        }

        stage('Instalacion de dependencias') {
            steps {
                echo 'Instalando dependencias...'
                sh 'python3 -m pip install -r requirements.txt'
            }
        }

        stage('Ejecucion de pruebas') {
            steps {
                echo 'Ejecutando pruebas automatizadas...'
                sh 'python3 -m pytest -v'
            }
        }

        stage('Construccion de imagen Docker') {
            steps {
                echo 'Construyendo imagen Docker...'
                sh 'docker build -t inventario-express:latest .'
            }
        }

        stage('Despliegue simulado') {
            steps {
                echo 'Realizando despliegue simulado...'
                sh 'echo "Despliegue simulado realizado correctamente"'
                sh 'echo "Inventario Express esta listo para pruebas"'
            }
        }
    }

    post {
        success {
            echo 'PIPELINE FINALIZADO CORRECTAMENTE'
        }

        failure {
            echo 'ERROR EN EL PIPELINE'
        }
    }
}