#  Basic Kubernetes Cluster with Minikube

A beginner-friendly Cloud Computing project demonstrating how to deploy a **Python Flask** application on a **Kubernetes** cluster using **Minikube** and **Docker**.

This project showcases the fundamentals of containerization, Kubernetes deployments, services, pod orchestration, self-healing, and scaling.

---

##  Project Overview

The objective of this project is to understand how modern cloud applications are deployed and managed using Kubernetes.

The project includes:

- Building a Docker image for a Flask application
- Running a local Kubernetes cluster with Minikube
- Deploying the application using Kubernetes Deployment
- Exposing the application using a NodePort Service
- Demonstrating Kubernetes self-healing
- Demonstrating horizontal scaling

---

## 🛠️ Technologies Used

- Python 3
- Flask
- Docker
- Kubernetes
- Minikube
- kubectl

---

##  Project Structure

```
.
├── app.py
├── Dockerfile
├── deployment.yml
├── service.yml
├── requirements.txt
└── README.md
```

---

##  Prerequisites

Before running the project, install:

- Docker Desktop
- Minikube
- kubectl
- Python 3

---

#  Getting Started

## 1. Start Minikube

```bash
minikube start --memory=2048 --cpus=2
```

Verify the cluster:

```bash
kubectl get nodes
```

---

## 2. Use Minikube Docker Environment

```bash
minikube docker-env
```

or (PowerShell)

```powershell
& minikube -p minikube docker-env | Invoke-Expression
```

---

## 3. Build Docker Image

```bash
docker build -t python-k8s-app:1.0 .
```

Verify image:

```bash
docker images
```

---

## 4. Deploy the Application

```bash
kubectl apply -f deployment.yml
kubectl apply -f service.yml
```

Check deployment:

```bash
kubectl get deployments
kubectl get pods
```

---

## 5. Access the Application

```bash
minikube service python-app-service
```

The Flask application will open in your browser.

---

##  Kubernetes Self-Healing

Delete a running pod:

```bash
kubectl delete pod -l app=python-app
```

Check pods again:

```bash
kubectl get pods
```

Kubernetes automatically creates a new pod to replace the deleted one.

---

##  Scaling the Application

Increase the number of replicas:

```bash
kubectl scale deployment python-app-deployment --replicas=3
```

Verify:

```bash
kubectl get pods
```

You should now see **3 running pods**.

---

#  Screenshots

## Project Workflow

### Minikube Started

> *(Add screenshot here)*

```
images/minikube-start.png
```

---

### Docker Image Built

> *(Add screenshot here)*

```
images/docker-build.png
```

---

### Deployment Created

> *(Add screenshot here)*

```
images/deployment.png
```

---

### Running Pods

> *(Add screenshot here)*

```
images/pods.png
```

---

### Flask Application Running

> *(Add screenshot here)*

```
images/flask-app.png
```

---

### Self-Healing Demonstration

> *(Add screenshot here)*

```
images/self-healing.png
```

---

### Scaling Demonstration

> *(Add screenshot here)*

```
images/scaling.png
```

---

#  Features

- Dockerized Python Flask application
- Local Kubernetes cluster using Minikube
- Kubernetes Deployment
- NodePort Service
- Pod management
- Automatic self-healing
- Horizontal scaling
- Beginner-friendly project structure

---

#  Learning Outcomes

Through this project, I learned:

- Docker containerization
- Kubernetes architecture
- Deployments and Pods
- Services in Kubernetes
- Container orchestration
- Self-healing mechanisms
- Horizontal scaling
- Local cloud development using Minikube

---

#  Future Improvements

- Deploy to a cloud Kubernetes service (AWS EKS, Google GKE, Azure AKS)
- Configure Persistent Volumes
- Integrate CI/CD using GitHub Actions
- Monitor the cluster with Prometheus and Grafana

---

#  Author

**Muhammad Shees**

BS Computer Science

Cloud Computing Project

Iqra University

---

##  If you found this project helpful, consider giving it a Star!
