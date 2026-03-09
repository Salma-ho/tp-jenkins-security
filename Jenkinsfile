pipeline {
    agent any
    
    environment {
        // Configuration for SonarQube
        SONARQUBE_SCANNER_HOME = tool 'SonarQubeScanner'
        // Configuration for Dependency-Check
        DEPENDENCY_CHECK_HOME = tool 'Dependency-Check'
    }
    
    stages {
        stage('Clone Repository') {
            steps {
                // Clean workspace before cloning
                cleanWs()
                // Clone the repository
                git branch: 'main', url: 'https://github.com/Salma-ho/tp-jenkins-security.git'
            }
        }
        
        stage('Setup Python Environment') {
            steps {
                // Install Python dependencies
                sh 'python -m pip install --upgrade pip'
                sh 'pip install -r requirements.txt'
            }
        }
        
        stage('Run Tests') {
            steps {
                // Run pytest with coverage
                sh 'pytest --cov=. --cov-report=xml --cov-report=html'
                // Publish test results
                publishTestResults testResultsPattern: 'test-results.xml'
                publishCoverage adapters: [coberturaAdapter('coverage.xml')], sourceFileResolver: sourceFiles('STORE_LAST_BUILD')
            }
        }
        
        stage('Code Quality - Flake8') {
            steps {
                // Run code quality checks
                sh 'flake8 --format=junit-xml --output-file=flake8-results.xml . || true'
                publishTestResults testResultsPattern: 'flake8-results.xml'
            }
        }
        
        stage('SAST Scan - SonarQube') {
            steps {
                script {
                    // Run SonarQube scan
                    withSonarQubeEnv('MySonarQubeServer') {
                        sh "${SONARQUBE_SCANNER_HOME}/bin/sonar-scanner"
                    }
                }
            }
        }
        
        stage('SCA Scan - OWASP Dependency-Check') {
            steps {
                script {
                    // Run OWASP Dependency-Check
                    sh "${DEPENDENCY_CHECK_HOME}/bin/dependency-check.sh --project 'TP-Jenkins-Security' --scan . --format HTML --format XML --out dependency-check-reports"
                    
                    // Publish Dependency-Check report
                    publishHTML([
                        allowMissing: false,
                        alwaysLinkToLastBuild: true,
                        keepAll: true,
                        reportDir: 'dependency-check-reports',
                        reportFiles: 'dependency-check-report.html',
                        reportName: 'Dependency-Check Report',
                        reportTitles: 'OWASP Dependency-Check Security Analysis'
                    ])
                    
                    // Check for critical vulnerabilities (CVSS >= 7.0)
                    def reportFile = 'dependency-check-reports/dependency-check-report.xml'
                    if (fileExists(reportFile)) {
                        def criticalVulns = sh(
                            script: "grep -c 'cvssScore=\"[7-9]\\.[0-9]\\|cvssScore=\"10' ${reportFile} || echo 0",
                            returnStdout: true
                        ).trim()
                        
                        if (criticalVulns.toInteger() > 0) {
                            error("Build failed: ${criticalVulns} critical vulnerabilities found (CVSS >= 7.0)")
                        }
                    }
                }
            }
        }
        
        stage('Quality Gate') {
            steps {
                script {
                    // Wait for SonarQube quality gate
                    timeout(time: 5, unit: 'MINUTES') {
                        def qg = waitForQualityGate()
                        if (qg.status != 'OK') {
                            error "Pipeline aborted due to quality gate failure: ${qg.status}"
                        }
                    }
                }
            }
        }
    }
    
    post {
        always {
            // Clean up workspace
            cleanWs()
        }
        
        success {
            echo 'Build completed successfully!'
            // Send success notification (optional)
            // emailext subject: 'Jenkins Build Success', body: 'The build completed successfully!', to: 'your-email@example.com'
        }
        
        failure {
            echo 'Build failed due to errors or vulnerabilities'
            // Send failure notification (optional)
            // emailext subject: 'Jenkins Build Failed', body: 'The build failed. Please check the logs.', to: 'your-email@example.com'
        }
        
        unstable {
            echo 'Build is unstable due to warnings or minor issues'
        }
    }
}
