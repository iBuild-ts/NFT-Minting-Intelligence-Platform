# NFT Minting Intelligence Platform - Deployment Guide

## 📋 Table of Contents

1. [Local Development Setup](#local-development-setup)
2. [Backend Deployment](#backend-deployment)
3. [Frontend Deployment](#frontend-deployment)
4. [Database Setup](#database-setup)
5. [Environment Configuration](#environment-configuration)
6. [Monitoring & Maintenance](#monitoring--maintenance)
7. [Troubleshooting](#troubleshooting)

---

## Local Development Setup

### Prerequisites

- **Python 3.10+**
- **Node.js 16+** and npm
- **Redis** (for Celery task queue)
- **Git**
- **Virtual Environment** (venv or conda)

### Backend Setup

1. **Clone the repository**:
```bash
git clone https://github.com/yourusername/nft-minting-platform.git
cd nft-minting-platform
```

2. **Create virtual environment**:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. **Install dependencies**:
```bash
pip install -r requirements.txt
```

4. **Configure environment variables**:
```bash
cp .env.example .env
# Edit .env with your settings
```

5. **Initialize database**:
```bash
python backend/init_db.py
```

6. **Start the API server**:
```bash
python backend/app.py
```

The API will be available at `http://localhost:5000`

### Frontend Setup

1. **Navigate to frontend directory**:
```bash
cd frontend
```

2. **Install dependencies**:
```bash
npm install
```

3. **Start development server**:
```bash
npm start
```

The frontend will be available at `http://localhost:3000`

### Start Scheduler (Optional)

In a separate terminal:
```bash
python backend/scheduler.py
```

---

## Backend Deployment

### Option 1: AWS EC2

1. **Launch EC2 Instance**:
   - AMI: Ubuntu 22.04 LTS
   - Instance Type: t3.medium (minimum)
   - Security Group: Allow ports 22, 80, 443, 5000

2. **Connect and setup**:
```bash
ssh -i your-key.pem ubuntu@your-instance-ip

# Update system
sudo apt update && sudo apt upgrade -y

# Install dependencies
sudo apt install -y python3.10 python3-pip python3-venv redis-server nginx

# Clone repository
git clone https://github.com/yourusername/nft-minting-platform.git
cd nft-minting-platform

# Setup Python environment
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt

# Initialize database
python backend/init_db.py
```

3. **Configure Gunicorn** (production WSGI server):
```bash
pip install gunicorn
```

Create `/etc/systemd/system/nft-api.service`:
```ini
[Unit]
Description=NFT Minting Platform API
After=network.target

[Service]
User=ubuntu
WorkingDirectory=/home/ubuntu/nft-minting-platform
Environment="PATH=/home/ubuntu/nft-minting-platform/venv/bin"
ExecStart=/home/ubuntu/nft-minting-platform/venv/bin/gunicorn \
    --workers 4 \
    --worker-class sync \
    --bind 0.0.0.0:5000 \
    --timeout 120 \
    backend.app:app

[Install]
WantedBy=multi-user.target
```

4. **Configure Nginx** (reverse proxy):
```bash
sudo nano /etc/nginx/sites-available/nft-platform
```

```nginx
server {
    listen 80;
    server_name your-domain.com;

    location / {
        proxy_pass http://127.0.0.1:5000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }
}
```

5. **Enable and start services**:
```bash
sudo systemctl enable nft-api
sudo systemctl start nft-api
sudo systemctl enable nginx
sudo systemctl start nginx
```

6. **Setup SSL with Let's Encrypt**:
```bash
sudo apt install -y certbot python3-certbot-nginx
sudo certbot --nginx -d your-domain.com
```

### Option 2: DigitalOcean App Platform

1. **Create App**:
   - Connect GitHub repository
   - Select Python runtime
   - Set environment variables from `.env`

2. **Configure**:
```yaml
name: nft-minting-platform
services:
- name: api
  github:
    repo: yourusername/nft-minting-platform
    branch: main
  build_command: pip install -r requirements.txt && python backend/init_db.py
  run_command: gunicorn --workers 4 --bind 0.0.0.0:8080 backend.app:app
  http_port: 8080
  envs:
  - key: FLASK_ENV
    value: production
  - key: DATABASE_URL
    scope: RUN_AND_BUILD_TIME
    value: ${db.connection_string}
databases:
- name: db
  engine: SQLITE
  version: "3"
```

### Option 3: Heroku

1. **Install Heroku CLI**:
```bash
curl https://cli.heroku.com/install.sh | sh
```

2. **Login and create app**:
```bash
heroku login
heroku create nft-minting-platform
```

3. **Create Procfile**:
```
web: gunicorn --workers 4 backend.app:app
worker: python backend/scheduler.py
```

4. **Deploy**:
```bash
git push heroku main
heroku run python backend/init_db.py
```

---

## Frontend Deployment

### Option 1: Netlify

1. **Build the app**:
```bash
cd frontend
npm run build
```

2. **Deploy via Netlify CLI**:
```bash
npm install -g netlify-cli
netlify deploy --prod --dir=build
```

Or connect GitHub repository directly in Netlify dashboard.

### Option 2: Vercel

1. **Install Vercel CLI**:
```bash
npm install -g vercel
```

2. **Deploy**:
```bash
cd frontend
vercel --prod
```

### Option 3: AWS S3 + CloudFront

1. **Build the app**:
```bash
cd frontend
npm run build
```

2. **Create S3 bucket**:
```bash
aws s3 mb s3://nft-minting-platform
aws s3 sync build/ s3://nft-minting-platform --delete
```

3. **Create CloudFront distribution** for CDN and HTTPS

---

## Database Setup

### SQLite (Development)

Default setup, no additional configuration needed.

### PostgreSQL (Production)

1. **Install PostgreSQL**:
```bash
sudo apt install -y postgresql postgresql-contrib
```

2. **Create database**:
```bash
sudo -u postgres createdb nft_platform
sudo -u postgres createuser nft_user
sudo -u postgres psql -c "ALTER USER nft_user WITH PASSWORD 'secure_password';"
sudo -u postgres psql -c "GRANT ALL PRIVILEGES ON DATABASE nft_platform TO nft_user;"
```

3. **Update `.env`**:
```env
DATABASE_URL=postgresql://nft_user:secure_password@localhost:5432/nft_platform
DB_TYPE=postgresql
```

4. **Install Python driver**:
```bash
pip install psycopg2-binary
```

### MongoDB (Alternative)

1. **Install MongoDB**:
```bash
sudo apt install -y mongodb
```

2. **Update `.env`**:
```env
MONGODB_URI=mongodb://localhost:27017/nft_platform
DB_TYPE=mongodb
```

---

## Environment Configuration

### Critical Environment Variables

```env
# Flask
FLASK_ENV=production
SECRET_KEY=your-very-secure-random-key-here
DEBUG=false

# Database
DATABASE_URL=postgresql://user:password@host:5432/nft_platform
DB_TYPE=postgresql

# JWT
JWT_SECRET_KEY=your-jwt-secret-key

# Redis
REDIS_URL=redis://localhost:6379/0

# API Keys (obtain from respective services)
TWITTER_BEARER_TOKEN=your_token
DISCORD_BOT_TOKEN=your_token

# Blockchain
WEB3_PROVIDER=https://eth-mainnet.g.alchemy.com/v2/YOUR_KEY
SOLANA_RPC=https://api.mainnet-beta.solana.com

# Notifications
TWILIO_ACCOUNT_SID=your_sid
TWILIO_AUTH_TOKEN=your_token
SENDGRID_API_KEY=your_key

# CORS
CORS_ORIGINS=https://yourdomain.com,https://www.yourdomain.com

# Scraping
SCRAPE_INTERVAL=900
MAX_CONCURRENT_SCRAPES=5
```

---

## Monitoring & Maintenance

### Logging

Configure logging in `backend/app.py`:
```python
import logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('logs/app.log'),
        logging.StreamHandler()
    ]
)
```

### Health Checks

Monitor the health endpoint:
```bash
curl http://localhost:5000/health
```

### Database Backups

```bash
# PostgreSQL
pg_dump nft_platform > backup_$(date +%Y%m%d).sql

# Restore
psql nft_platform < backup_20231212.sql
```

### Celery Monitoring

```bash
# Install Flower (Celery monitoring tool)
pip install flower

# Start Flower
celery -A backend.tasks flower
```

Access at `http://localhost:5555`

---

## Troubleshooting

### Common Issues

**1. Database Connection Error**
```
Error: could not connect to server
```
Solution: Check DATABASE_URL and ensure database service is running
```bash
sudo systemctl status postgresql
```

**2. Redis Connection Error**
```
Error: Connection refused
```
Solution: Start Redis service
```bash
sudo systemctl start redis-server
```

**3. CORS Errors**
```
Access to XMLHttpRequest blocked by CORS policy
```
Solution: Update CORS_ORIGINS in `.env` to include frontend domain

**4. API Port Already in Use**
```
Address already in use
```
Solution: Kill process on port 5000
```bash
lsof -i :5000
kill -9 <PID>
```

**5. Module Not Found**
```
ModuleNotFoundError: No module named 'backend'
```
Solution: Ensure you're in the project root directory and venv is activated

### Debug Mode

Enable debug logging:
```bash
export FLASK_DEBUG=1
export LOG_LEVEL=DEBUG
python backend/app.py
```

### Performance Optimization

1. **Enable caching**:
```python
from flask_caching import Cache
cache = Cache(app, config={'CACHE_TYPE': 'redis'})
```

2. **Database indexing**:
```python
# Add indexes to frequently queried fields
Index('idx_mint_date', NFTMint.mint_date)
Index('idx_blockchain', NFTMint.blockchain)
```

3. **API rate limiting**:
```bash
pip install Flask-Limiter
```

---

## Security Checklist

- [ ] Change all default passwords
- [ ] Enable HTTPS/SSL
- [ ] Configure firewall rules
- [ ] Set strong SECRET_KEY and JWT_SECRET_KEY
- [ ] Enable CORS only for trusted domains
- [ ] Use environment variables for sensitive data
- [ ] Regular security updates
- [ ] Database backups
- [ ] Monitor logs for suspicious activity
- [ ] Implement rate limiting
- [ ] Use strong API keys for external services

---

## Support

For issues or questions:
- Check logs: `tail -f logs/nft_platform.log`
- Review documentation
- Open GitHub issue
- Contact support team

---

**Last Updated**: December 2025
