# COADP — Container Orchestration & Automated Deployment Platform

A local DevOps project demonstrating containerization, orchestration, load balancing, caching, monitoring and continuous integration.

 1. Tools and Technologies

 Tools and their Purpose 

Python & Flask: Backend application development. 
Docker: Containerization and multi-container orchestration using Docker Compose.
Nginx: Reverse proxy and load balancing.
Redis: Application caching and data persistence.
Prometheus: Metrics collection and monitoring.
Grafana: Monitoring dashboards and visualization.
Git & GitHub: Version control, code hosting and automated CI using GitHub Actions.
PowerShell: Command-line project management and execution.

 2. Key Features

- Flask application running in three replicas.
- Docker Compose orchestration.
- Nginx reverse proxy and load balancing.
- Redis caching and persistent storage.
- Application health checks.
- Prometheus metrics collection.
- Grafana monitoring dashboards.
- Automated CI pipeline using GitHub Actions.

 3. Application Endpoints and Functions
 `/`  Application information
 `/health`  Health status
 `/info`  Instance information
 `/cache`  Redis caching demonstration
 `/metrics`  Prometheus metrics

## 4. Running Locally

Prerequisite tools: Docker Desktop and Git.

Clone the repository:

```bash
git clone https://github.com/Rita02-brad/coadp-devops-project.git
cd coadp-devops-project
```

Start the platform:

```bash
docker compose up -d --build --scale app=3
```

Check services:

```bash
docker compose ps
```

Access services:

- Application: http://localhost:8080
- Prometheus: http://localhost:9090
- Grafana: http://localhost:3000
- cAdvisor: http://localhost:8081

Stop services:

```bash
docker compose down
```

 5. Continuous Integration

GitHub Actions automatically:

1. Checks out the repository.
2. Sets up Python.
3. Installs dependencies.
4. Checks Python syntax.
5. Builds the Docker image.

 6. Project Status

Core infrastructure implemented and tested. GitHub Actions CI pipeline successfully executed.

# Author
Rita02-brad

[GitHub Repository](https://github.com/Rita02-brad/coadp-devops-project)