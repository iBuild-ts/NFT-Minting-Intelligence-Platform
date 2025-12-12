# Quick Start Guide

Get the NFT Minting Intelligence Platform running in 5 minutes!

## 🚀 Prerequisites

- Python 3.10+
- Node.js 16+
- Git

## 📦 Installation

### 1. Clone & Setup Backend

```bash
# Clone repository
git clone https://github.com/yourusername/nft-minting-platform.git
cd nft-minting-platform

# Create virtual environment
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Setup environment
cp .env.example .env

# Initialize database with sample data
python backend/init_db.py
```

### 2. Setup Frontend

```bash
cd frontend
npm install
```

## 🎯 Running the Application

### Terminal 1: Start Backend API

```bash
cd nft-minting-platform
source venv/bin/activate
python backend/app.py
```

Backend runs at: `http://localhost:5000`

### Terminal 2: Start Frontend

```bash
cd nft-minting-platform/frontend
npm start
```

Frontend runs at: `http://localhost:3000`

### Terminal 3: Start Scheduler (Optional)

```bash
cd nft-minting-platform
source venv/bin/activate
python backend/scheduler.py
```

## 🔍 Testing the API

### Get Upcoming Mints
```bash
curl http://localhost:5000/api/mints
```

### Get Trending Mints
```bash
curl http://localhost:5000/api/analytics/trending
```

### Health Check
```bash
curl http://localhost:5000/health
```

## 📊 Dashboard Access

Open your browser and navigate to:
```
http://localhost:3000
```

**Demo Credentials:**
- Username: `demo_user`
- Email: `demo@nftintelligence.io`

## 🗂️ Project Structure

```
nft-minting-platform/
├── backend/
│   ├── app.py              # Flask application
│   ├── models.py           # Database models
│   ├── config.py           # Configuration
│   ├── database.py         # Database setup
│   ├── scheduler.py        # Task scheduler
│   ├── init_db.py          # Database initialization
│   ├── scrapers/           # Web scrapers
│   ├── services/           # Business logic
│   ├── utils/              # Utilities
│   └── api/                # API endpoints
├── frontend/
│   ├── src/
│   │   ├── components/     # React components
│   │   ├── pages/          # Page components
│   │   └── App.js          # Main app
│   └── package.json
├── requirements.txt        # Python dependencies
└── README.md
```

## 🔧 Configuration

Edit `.env` file to customize:

```env
# Server
FLASK_ENV=development
DEBUG=true

# Database
DATABASE_URL=sqlite:///nft_platform.db

# Scraping
SCRAPE_INTERVAL=900  # 15 minutes

# API Keys (optional)
TWITTER_BEARER_TOKEN=your_token
DISCORD_BOT_TOKEN=your_token
```

## 📝 Sample Data

The database is pre-populated with 3 sample NFT mints:
1. **Pixel Apes NFT** - Ethereum
2. **Solana Surfers** - Solana
3. **Polygon Punks** - Polygon

## 🚨 Troubleshooting

### Port Already in Use
```bash
# Kill process on port 5000
lsof -i :5000
kill -9 <PID>

# Or use different port
python backend/app.py --port 5001
```

### Module Not Found
```bash
# Ensure virtual environment is activated
source venv/bin/activate

# Reinstall dependencies
pip install -r requirements.txt
```

### Database Issues
```bash
# Reset database
rm nft_platform.db
python backend/init_db.py
```

## 📚 Next Steps

1. **Explore the Dashboard**: Check out the trending mints and analytics
2. **Create Alerts**: Set up notifications for your favorite projects
3. **Customize Preferences**: Configure your blockchain and theme preferences
4. **Review API Docs**: Check `/api/mints` and other endpoints
5. **Deploy**: Follow [DEPLOYMENT.md](DEPLOYMENT.md) for production setup

## 🔗 Useful Links

- [Full Documentation](README.md)
- [Deployment Guide](DEPLOYMENT.md)
- [API Reference](#api-reference)
- [Contributing Guide](CONTRIBUTING.md)

## 💡 Tips

- **Real-time Updates**: The scheduler runs every 15 minutes to fetch new mints
- **Hype Scoring**: Mints are automatically scored based on social metrics
- **Risk Detection**: Automatic scam signal detection for each project
- **Custom Alerts**: Set up alerts for specific blockchains and price ranges

## 🆘 Need Help?

- Check the logs: `tail -f logs/nft_platform.log`
- Review [README.md](README.md) for detailed documentation
- Open an issue on GitHub
- Contact support: support@nftintelligence.io

---

**Happy minting! 🚀**
