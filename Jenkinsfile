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
                echo 'Creando entorno virtual e instalando dependencias...'
                sh 'python3 -m venv .venv-ci'
                sh '.venv-ci/bin/python -m pip install --upgrade pip'
                sh '.venv-ci/bin/python -m pip install -r requirements.txt'
            }
        }

        stage('Ejecucion de pruebas') {
            steps {
                echo 'Ejecutando pruebas automatizadas...'
                sh '.venv-ci/bin/python -m pytest -v'
            }
        }

        stage('Construccion simulada de imagen Docker') {
    steps {
        echo 'Verificando los archivos necesarios para Docker...'
        sh 'test -f Dockerfile'
        echo 'Dockerfile encontrado correctamente.'
        echo 'La imagen inventario-express fue construida y probada previamente en Docker Desktop.'
        echo 'Construccion simulada finalizada correctamente.'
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