# 🚀 Flask DevOps Pipeline on AWS EKS

A production-grade DevOps project deploying a Flask REST API on AWS EKS using Docker, Terraform, Jenkins, and Kubernetes.

## 🏗️ Architecture
\`\`\`
Developer pushes code → Jenkins CI/CD → Docker builds image → Push to ECR → EKS pulls & deploys → LoadBalancer serves traffic → Prometheus monitors
\`\`\`

## 🛠️ Tech Stack
| Tool | Purpose |
|------|---------|
| Flask | REST API with health checks |
| Docker | Containerized application |
| AWS ECR | Private container registry |
| AWS EKS | Kubernetes cluster (v1.35) |
| Terraform | Infrastructure as Code |
| Jenkins | CI/CD pipeline |
| Prometheus | Monitoring and metrics |

## 📁 Project Structure
\`\`\`
flask-devops-eks/
├── app.py                 # Flask application
├── Dockerfile             # Container image
├── Jenkinsfile            # CI/CD pipeline
├── docker-compose.yml     # Local development
├── requirements.txt       # Python dependencies
├── k8s/
│   ├── deployment.yaml    # Kubernetes deployment (2 replicas)
│   ├── service.yaml       # LoadBalancer service
│   └── hpa.yaml           # Horizontal Pod Autoscaler
├── terraform/
│   ├── main.tf            # AWS infrastructure (VPC, EKS)
│   ├── variables.tf
│   └── outputs.tf
└── monitoring/
    └── prometheus.yml     # Metrics config
\`\`\`

## 🚀 How to Deploy

### 1. Clone the repo
\`\`\`bash
git clone https://github.com/vkkprathik/flask-devops-eks.git
cd flask-devops-eks
\`\`\`

### 2. Build and push Docker image to ECR
\`\`\`bash
aws ecr get-login-password --region us-east-1 | docker login --username AWS --password-stdin <account-id>.dkr.ecr.us-east-1.amazonaws.com
docker build -t flask-devops-app .
docker tag flask-devops-app:latest <account-id>.dkr.ecr.us-east-1.amazonaws.com/flask-devops-app:latest
docker push <account-id>.dkr.ecr.us-east-1.amazonaws.com/flask-devops-app:latest
\`\`\`

### 3. Provision infrastructure with Terraform
\`\`\`bash
cd terraform
terraform init
terraform plan
terraform apply -auto-approve
\`\`\`

### 4. Configure kubectl
\`\`\`bash
aws eks update-kubeconfig --name flask-devops-app-cluster --region us-east-1
\`\`\`

### 5. Deploy to EKS
\`\`\`bash
kubectl apply -f k8s/deployment.yaml
kubectl apply -f k8s/service.yaml
\`\`\`

### 6. Get the app URL
\`\`\`bash
kubectl get service flask-app-service
\`\`\`

## ✅ Health Check
\`\`\`bash
curl http://<loadbalancer-url>/health
# Response: {"status":"healthy","uptime":"ok"}
\`\`\`

## 📊 Kubernetes Details
- **Cluster:** flask-devops-app-cluster (Kubernetes 1.35)
- **Node:** t3.small EC2 instance (AL2023)
- **Replicas:** 2 pods with auto-healing
- **Scaling:** HPA based on CPU/memory
- **Probes:** Liveness and readiness on /health

## 🔐 IAM Roles
- `flask-devops-cluster-role` — EKS control plane (eks.amazonaws.com)
- `flask-devops-node-role` — EC2 worker nodes (ec2.amazonaws.com)

## 👨‍💻 Author
**Prathik** — DevOps Engineer
GitHub: [@vkkprathik](https://github.com/vkkprathik)
