# Finance SaaS - Backend API

## 🚀 Deploy Instructions

### Quick Deploy Options

#### Option 1: Render (Recommended)
1. Go to https://render.com
2. Sign up/Login with GitHub
3. Click "New +" → "Web Service"
4. Connect this repository
5. Use these settings:
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `python backend_server.py`
   - **Environment**: Python 3

#### Option 2: Railway
1. Go to https://railway.app
2. Login with GitHub
3. "New Project" → "Deploy from GitHub repo"
4. Select this repository

### Environment Variables
Set these in your hosting platform:
- `PORT`: Will be set automatically
- `FLASK_ENV`: Set to `production`

### API Endpoints
- `POST /auth/signup` - User registration
- `POST /auth/signin` - User login
- `POST /auth/reset-password` - Password reset
- `GET /accounts` - List accounts
- `POST /accounts` - Create account
- `PUT /accounts/<id>` - Update account
- `DELETE /accounts/<id>` - Delete account
- `GET /transactions` - List transactions
- `POST /transactions` - Create transaction
- `PUT /transactions/<id>` - Update transaction
- `DELETE /transactions/<id>` - Delete transaction
- `GET /categories` - List categories
- `POST /categories` - Create category
- `PUT /categories/<id>` - Update category
- `DELETE /categories/<id>` - Delete category
- `GET /health` - Health check

### Frontend Integration
After deployment, update the frontend files to use your backend URL:
- Replace `http://localhost:8000` with your deployed URL
- Update in: `login.html`, `signup.html`, `dashboard.html`, `categories.html`

## 📱 Frontend
Frontend is deployed at: https://simplifiqueai-c2704.web.app

## 🔧 Local Development
```bash
pip install -r requirements.txt
python backend_server.py
```

Server runs on http://localhost:8000