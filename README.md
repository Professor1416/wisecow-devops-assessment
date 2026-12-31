# AccuKnox DevOps Trainee Assessment

This repository contains practical implementations for the AccuKnox DevOps Trainee assessment.

The assessment covers containerization, Kubernetes deployment, CI/CD, TLS configuration, and Python-based DevOps automation.

## Problem Statement 1: Wisecow Containerization

Implemented:

- Dockerized the Wisecow application.
- Built and published the Docker image to Docker Hub.
- Created Kubernetes Deployment and Service manifests.
- Configured three replicas, resource requests, limits, and health probes.
- Applied container security hardening, including non-root execution and dropped Linux capabilities.
- Configured NGINX Ingress with TLS.
- Created a GitHub Actions workflow to build and publish Docker images.

**Docker image:** `dasnur11/wisecow:1.1`

**CI/CD scope:** GitHub Actions builds and publishes the container image. Kubernetes deployment is managed separately.

## Problem Statement 2: Python DevOps Scripting

Two objectives were selected and implemented using Python's standard library:

### 1. System Health Monitor

Monitors CPU utilization, memory utilization, disk usage, and running process count. Supports configurable thresholds and console/file logging.

Location: `problem-2-scripting/system-health-monitor/`

### 2. Web Server Log Analyzer

Analyzes Apache/Nginx-style access logs, reports HTTP status distribution, identifies frequently requested pages and client IP addresses, and lists 404 errors.

Location: `problem-2-scripting/log-file-analyzer/`

See the individual README files for setup, usage, configuration, and testing instructions.

## Technologies

- Docker
- Kubernetes
- Git and GitHub
- GitHub Actions
- Linux / Ubuntu
- Bash
- Python 3
- NGINX Ingress
- TLS

## Repository Structure

```text
.
├── .github/
│   └── workflows/
├── problem-1-containerization/
│   ├── docker/
│   └── k8s/
├── problem-2-scripting/
│   ├── system-health-monitor/
│   └── log-file-analyzer/
├── .gitignore
└── README.md
```

## Testing Environment

- Windows 11
- WSL Ubuntu
- Python 3.14.4
- Docker Desktop with Kubernetes enabled

## Original Application

Wisecow source: https://github.com/nyrahul/wisecow

The original Apache License 2.0 is preserved in the Problem 1 directory.
