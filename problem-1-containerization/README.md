# Wisecow Containerization and Kubernetes Deployment

This project containerizes the Wisecow application and deploys it to Kubernetes with service exposure, ingress routing, and TLS.

## Architecture

The application runs inside a Docker container and listens on port 4499.

Kubernetes exposes the application through a ClusterIP Service on port 80. An Ingress routes external HTTPS traffic to the service.

## Technologies

- Docker
- Ubuntu 24.04
- Bash
- Kubernetes
- Kubernetes Deployment and Service
- NGINX Ingress
- TLS
- GitHub Actions
- Docker Hub

## Project Structure

```text
problem-1-containerization/
├── app/
│   └── wisecow.sh
├── docker/
│   └── Dockerfile
├── k8s/
│   ├── deployment.yaml
│   ├── service.yaml
│   └── ingress.yaml
├── .dockerignore
├── LICENSE
└── SOURCE.md
```

## 1. Docker Containerization

The Docker image is based on Ubuntu 24.04.

The container installs the required application dependencies:

- Bash
- cowsay
- fortune-mod
- fortunes-min
- netcat-openbsd

The application runs using a dedicated non-root user with UID 10001.

Build the image from the repository root:

```bash
docker build \
  -f problem-1-containerization/docker/Dockerfile \
  -t dasnur11/wisecow:1.1 \
  problem-1-containerization
```

Run the container:

```bash
docker run --rm -p 4499:4499 dasnur11/wisecow:1.1
```

Test the application:

```bash
curl -i http://localhost:4499
```

## 2. Kubernetes Deployment

The Kubernetes manifests configure:

- Three application replicas.
- ClusterIP Service.
- Container resource requests and limits.
- Liveness and readiness probes.
- Non-root container execution.
- Dropped Linux capabilities.
- RuntimeDefault seccomp profile.

Create the namespace:

```bash
kubectl create namespace wisecow
```

Apply the deployment and service:

```bash
kubectl apply -n wisecow \
  -f problem-1-containerization/k8s/deployment.yaml

kubectl apply -n wisecow \
  -f problem-1-containerization/k8s/service.yaml
```

Check the deployment:

```bash
kubectl get pods -n wisecow
kubectl get deployment -n wisecow
kubectl get service -n wisecow
```

## 3. Ingress and TLS

The Ingress configuration uses:

- Host: `wisecow.local`
- Ingress class: `nginx`
- TLS secret: `wisecow-tls`
- Backend Service: `wisecow-service`
- Backend port: 80

Prerequisites:

- An NGINX Ingress controller installed in the cluster.
- A TLS certificate and private key.
- A Kubernetes TLS secret named `wisecow-tls` in the `wisecow` namespace.
- Local DNS or hosts-file configuration for `wisecow.local`.

Create the TLS secret using your certificate files:

```bash
kubectl create secret tls wisecow-tls \
  --cert=path/to/tls.crt \
  --key=path/to/tls.key \
  -n wisecow
```

Apply the Ingress:

```bash
kubectl apply -f problem-1-containerization/k8s/ingress.yaml
```

Check the Ingress:

```bash
kubectl get ingress -n wisecow
```

Test HTTPS with a self-signed certificate:

```bash
curl -k https://wisecow.local
```

The `-k` option skips certificate verification and is intended only for this local demonstration.

## 4. GitHub Actions CI

The GitHub Actions workflow builds the Docker image and publishes it to Docker Hub when changes are pushed to the main branch.

Configure these GitHub repository secrets:

- `DOCKERHUB_USERNAME`
- `DOCKERHUB_TOKEN`

The workflow publishes:

- `dasnur11/wisecow:latest`
- `dasnur11/wisecow:<commit-sha>`

Pull requests build the image without publishing it.

**Pipeline scope:** The workflow implements image build and publishing. Kubernetes deployment is managed separately; this is not an automated Kubernetes CD pipeline.

## Security Measures

- Dedicated non-root container user.
- Kubernetes `runAsNonRoot`.
- Fixed UID and GID.
- `allowPrivilegeEscalation: false`.
- All Linux capabilities dropped.
- RuntimeDefault seccomp profile.
- TLS configured at the Ingress.

## Testing Environment

- Windows 11
- Docker Desktop
- Kubernetes enabled in Docker Desktop
- WSL Ubuntu

The deployment and ingress were tested in a local Kubernetes environment.

## Original Application

Original project: https://github.com/nyrahul/wisecow

The original Apache License 2.0 is preserved in this directory.
