# Deployment Guide

## 🚀 Production Deployment Options

### Option 1: Docker Compose (Recommended for simple deployments)

1. **Set up server** (Ubuntu 22.04 LTS recommended)

2. **Install Docker and Docker Compose**
```bash
curl -fsSL https://get.docker.com -o get-docker.sh
sh get-docker.sh
sudo apt install docker-compose
```

3. **Clone repository**
```bash
git clone <repository-url>
cd backend
```

4. **Configure environment**
```bash
cp .env.example .env
nano .env  # Edit with production values
```

5. **Build and run**
```bash
docker-compose -f docker-compose.prod.yml up -d
```

6. **Seed initial data** (optional)
```bash
docker-compose exec api python -m app.scripts.seed_database
```

### Option 2: Kubernetes (Recommended for scaling)

1. **Create ConfigMap**
```yaml
apiVersion: v1
kind: ConfigMap
metadata:
  name: risk-monitor-config
data:
  MONGODB_URL: "mongodb://mongodb-service:27017"
  REDIS_URL: "redis://redis-service:6379/0"
```

2. **Create Secret**
```bash
kubectl create secret generic risk-monitor-secrets \
  --from-literal=JWT_SECRET_KEY='your-secret-key' \
  --from-literal=SMTP_PASSWORD='your-smtp-password'
```

3. **Deploy MongoDB**
```yaml
apiVersion: apps/v1
kind: StatefulSet
metadata:
  name: mongodb
spec:
  serviceName: mongodb-service
  replicas: 1
  selector:
    matchLabels:
      app: mongodb
  template:
    metadata:
      labels:
        app: mongodb
    spec:
      containers:
      - name: mongodb
        image: mongo:7.0
        ports:
        - containerPort: 27017
        volumeMounts:
        - name: mongodb-data
          mountPath: /data/db
  volumeClaimTemplates:
  - metadata:
      name: mongodb-data
    spec:
      accessModes: ["ReadWriteOnce"]
      resources:
        requests:
          storage: 10Gi
```

4. **Deploy API**
```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: risk-monitor-api
spec:
  replicas: 3
  selector:
    matchLabels:
      app: risk-monitor-api
  template:
    metadata:
      labels:
        app: risk-monitor-api
    spec:
      containers:
      - name: api
        image: your-registry/risk-monitor-api:latest
        ports:
        - containerPort: 8000
        envFrom:
        - configMapRef:
            name: risk-monitor-config
        - secretRef:
            name: risk-monitor-secrets
        livenessProbe:
          httpGet:
            path: /health
            port: 8000
          initialDelaySeconds: 30
          periodSeconds: 10
        readinessProbe:
          httpGet:
            path: /health
            port: 8000
          initialDelaySeconds: 5
          periodSeconds: 5
```

5. **Create Service**
```yaml
apiVersion: v1
kind: Service
metadata:
  name: risk-monitor-api-service
spec:
  selector:
    app: risk-monitor-api
  ports:
  - port: 80
    targetPort: 8000
  type: LoadBalancer
```

### Option 3: AWS ECS/Fargate

1. **Build and push Docker image**
```bash
docker build -t risk-monitor-api .
docker tag risk-monitor-api:latest <aws-account-id>.dkr.ecr.region.amazonaws.com/risk-monitor-api:latest
aws ecr get-login-password --region region | docker login --username AWS --password-stdin <aws-account-id>.dkr.ecr.region.amazonaws.com
docker push <aws-account-id>.dkr.ecr.region.amazonaws.com/risk-monitor-api:latest
```

2. **Create ECS Task Definition**
```json
{
  "family": "risk-monitor-api",
  "networkMode": "awsvpc",
  "requiresCompatibilities": ["FARGATE"],
  "cpu": "512",
  "memory": "1024",
  "containerDefinitions": [
    {
      "name": "api",
      "image": "<aws-account-id>.dkr.ecr.region.amazonaws.com/risk-monitor-api:latest",
      "portMappings": [
        {
          "containerPort": 8000,
          "protocol": "tcp"
        }
      ],
      "environment": [
        {"name": "MONGODB_URL", "value": "mongodb://..."},
        {"name": "REDIS_URL", "value": "redis://..."}
      ],
      "secrets": [
        {"name": "JWT_SECRET_KEY", "valueFrom": "arn:aws:secretsmanager:..."}
      ],
      "logConfiguration": {
        "logDriver": "awslogs",
        "options": {
          "awslogs-group": "/ecs/risk-monitor-api",
          "awslogs-region": "us-east-1",
          "awslogs-stream-prefix": "ecs"
        }
      }
    }
  ]
}
```

3. **Create ECS Service**
```bash
aws ecs create-service \
  --cluster risk-monitor-cluster \
  --service-name risk-monitor-api-service \
  --task-definition risk-monitor-api:1 \
  --desired-count 2 \
  --launch-type FARGATE \
  --network-configuration "awsvpcConfiguration={subnets=[subnet-xxx],securityGroups=[sg-xxx],assignPublicIp=ENABLED}"
```

### Option 4: DigitalOcean App Platform

1. **Create app.yaml**
```yaml
name: risk-monitor-api
region: nyc
services:
- name: api
  github:
    repo: your-org/risk-monitor
    branch: main
    deploy_on_push: true
  build_command: pip install -r requirements.txt
  run_command: uvicorn app.main:app --host 0.0.0.0 --port 8000
  envs:
  - key: MONGODB_URL
    value: ${mongodb.DATABASE_URL}
  - key: JWT_SECRET_KEY
    type: SECRET
    value: your-secret-key
databases:
- name: mongodb
  engine: MONGODB
  version: "7"
```

2. **Deploy**
```bash
doctl apps create --spec app.yaml
```

## 🔧 Production Configuration

### Environment Variables

**Critical Settings:**
```env
APP_ENV=production
DEBUG=False
JWT_SECRET_KEY=<strong-random-key>
MONGODB_URL=<production-mongodb-url>
```

**CORS:**
```env
CORS_ORIGINS=["https://yourdomain.com","https://app.yourdomain.com"]
```

**Email:**
```env
SMTP_HOST=smtp.sendgrid.net
SMTP_PORT=587
SMTP_USER=apikey
SMTP_PASSWORD=<sendgrid-api-key>
```

**Monitoring:**
```env
SENTRY_DSN=<your-sentry-dsn>
```

### SSL/TLS

Use a reverse proxy (Nginx) with Let's Encrypt:

```nginx
server {
    listen 80;
    server_name api.yourdomain.com;
    return 301 https://$server_name$request_uri;
}

server {
    listen 443 ssl http2;
    server_name api.yourdomain.com;

    ssl_certificate /etc/letsencrypt/live/api.yourdomain.com/fullchain.pem;
    ssl_certificate_key /etc/letsencrypt/live/api.yourdomain.com/privkey.pem;

    location / {
        proxy_pass http://localhost:8000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }
}
```

### Database Backup

**Automated MongoDB Backup:**
```bash
#!/bin/bash
DATE=$(date +%Y%m%d_%H%M%S)
BACKUP_DIR="/backups/mongodb"
mongodump --uri="mongodb://user:pass@host:27017/risk_monitor" --out=$BACKUP_DIR/$DATE
tar -czf $BACKUP_DIR/backup_$DATE.tar.gz $BACKUP_DIR/$DATE
rm -rf $BACKUP_DIR/$DATE
```

Add to crontab:
```
0 2 * * * /usr/local/bin/backup_mongodb.sh
```

### Monitoring & Logging

**Health Check Endpoint:**
```
GET /health
```

**Metrics Collection:**
- Use Prometheus + Grafana
- Monitor response times, error rates, database connections

**Centralized Logging:**
- ELK Stack (Elasticsearch, Logstash, Kibana)
- Or use cloud services (AWS CloudWatch, Datadog)

### Scaling

**Horizontal Scaling:**
```bash
# Docker Swarm
docker service scale risk-monitor-api=5

# Kubernetes
kubectl scale deployment risk-monitor-api --replicas=5
```

**Database Scaling:**
- Use MongoDB replica sets
- Enable sharding for large datasets

### Security Checklist

- [ ] Use strong JWT secret key
- [ ] Enable HTTPS only
- [ ] Set proper CORS origins
- [ ] Use environment variables for secrets
- [ ] Enable rate limiting
- [ ] Set up firewall rules
- [ ] Regular security updates
- [ ] Database authentication enabled
- [ ] Backup strategy in place
- [ ] Monitoring and alerting configured

## 📊 Performance Optimization

1. **Database Indexing**
   - Already configured in models
   - Monitor slow queries

2. **Caching**
   - Use Redis for frequently accessed data
   - Cache risk catalog, user sessions

3. **CDN**
   - Use CDN for static assets
   - CloudFront, Cloudflare, etc.

4. **Connection Pooling**
   - Configured in MongoDB settings
   - Adjust pool size based on load

## 🔍 Troubleshooting

**Check logs:**
```bash
docker-compose logs -f api
kubectl logs -f deployment/risk-monitor-api
```

**Database connection issues:**
```bash
# Test MongoDB connection
mongosh "mongodb://host:27017" --eval "db.adminCommand('ping')"
```

**Memory issues:**
```bash
# Increase container memory limit
docker update --memory 2g <container-id>
```

## 📞 Support

For deployment support, contact: devops@riskmonitor.com
