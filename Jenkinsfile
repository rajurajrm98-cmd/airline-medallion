pipeline {
  agent any
  environment {
    DATABRICKS_HOST  = 'https://dbc-aee05468-2393.cloud.databricks.com'
    DATABRICKS_TOKEN = credentials('databricks-token')
    CLI = '/opt/homebrew/bin/databricks'
  }
  stages {
    stage('Validate') { steps { sh '$CLI bundle validate -t dev' } }
    stage('Deploy')   { steps { sh '$CLI bundle deploy -t dev' } }
    stage('Run')      { steps { sh '$CLI bundle run -t dev airline_job' } }
  }
}
