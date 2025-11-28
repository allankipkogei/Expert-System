# Deployment Guide
## Crop Disease Diagnostic Expert System

---

## Quick Deployment Options

### Option 1: Local Network Deployment (Easiest)

**For LAN access (other computers on same network):**

1. **Find your local IP address:**
   ```powershell
   ipconfig
   ```
   Look for "IPv4 Address" (e.g., 192.168.1.100)

2. **Run the app with host binding:**
   ```powershell
   python app.py
   ```

3. **Modify app.py for network access:**
   ```python
   if __name__ == '__main__':
       app.run(host='0.0.0.0', port=5000, debug=False)
   ```

4. **Access from other devices:**
   - Open browser on any device on same network
   - Navigate to: `http://YOUR_IP:5000`
   - Example: `http://192.168.1.100:5000`

5. **Firewall Configuration:**
   ```powershell
   # Allow Flask port through Windows Firewall
   netsh advfirewall firewall add rule name="Flask App" dir=in action=allow protocol=TCP localport=5000
   ```

---

### Option 2: Cloud Deployment with Render (Free)

**Render offers free hosting for web apps:**

#### Step 1: Prepare Your App

1. **Create `requirements.txt`:**
   ```bash
   pip freeze > requirements.txt
   ```

2. **Update `app.py` for production:**
   ```python
   if __name__ == '__main__':
       import os
       port = int(os.environ.get('PORT', 5000))
       app.run(host='0.0.0.0', port=port, debug=False)
   ```

3. **Create `.gitignore`:**
   ```
   __pycache__/
   *.pyc
   .env
   venv/
   .vscode/
   ```

#### Step 2: Push to GitHub

```bash
cd crop_disease_expert_system
git init
git add .
git commit -m "Initial commit"
git branch -M main
git remote add origin https://github.com/allankipkogei/Expert-System.git
git push -u origin main
```

#### Step 3: Deploy on Render

1. Go to [render.com](https://render.com) and sign up
2. Click "New +" → "Web Service"
3. Connect your GitHub repository
4. Configure:
   - **Name:** crop-disease-expert-system
   - **Environment:** Python 3
   - **Build Command:** `pip install -r requirements.txt`
   - **Start Command:** `python app.py`
5. Click "Create Web Service"
6. Wait for deployment (5-10 minutes)
7. Access your app at: `https://crop-disease-expert-system.onrender.com`

---

### Option 3: Heroku Deployment (Free Tier Available)

#### Step 1: Install Heroku CLI

Download from: https://devcenter.heroku.com/articles/heroku-cli

#### Step 2: Create Required Files

1. **Create `Procfile` (no extension):**
   ```
   web: python app.py
   ```

2. **Create `runtime.txt`:**
   ```
   python-3.11.0
   ```

3. **Ensure `requirements.txt` exists:**
   ```bash
   pip freeze > requirements.txt
   ```

#### Step 3: Deploy

```bash
# Login to Heroku
heroku login

# Create new app
heroku create crop-disease-expert-system

# Push to Heroku
git push heroku main

# Open app
heroku open
```

Your app will be at: `https://crop-disease-expert-system.herokuapp.com`

---

### Option 4: PythonAnywhere (Free Tier)

**Best for beginners, 100% free tier:**

#### Step 1: Sign Up
1. Go to [pythonanywhere.com](https://www.pythonanywhere.com)
2. Create free account

#### Step 2: Upload Files
1. Click "Files" tab
2. Create directory: `crop_disease_expert_system`
3. Upload all your files:
   - app.py
   - knowledge_base.py
   - inference_engine.py
   - knowledge_acquisition.py
   - templates/ folder
   - static/ folder

#### Step 3: Install Dependencies
1. Click "Consoles" → "Bash"
2. Run:
   ```bash
   pip3 install --user flask
   ```

#### Step 4: Configure Web App
1. Click "Web" tab
2. Click "Add a new web app"
3. Choose "Flask"
4. Select Python 3.10
5. Set project path: `/home/yourusername/crop_disease_expert_system`
6. Edit WSGI file:
   ```python
   import sys
   path = '/home/yourusername/crop_disease_expert_system'
   if path not in sys.path:
       sys.path.append(path)
   
   from app import app as application
   ```
7. Set static files:
   - URL: `/static/`
   - Directory: `/home/yourusername/crop_disease_expert_system/static`
8. Click "Reload" button

Your app will be at: `https://yourusername.pythonanywhere.com`

---

### Option 5: Railway (Modern Cloud Platform)

**Fast deployment with free tier:**

1. Go to [railway.app](https://railway.app)
2. Sign in with GitHub
3. Click "New Project" → "Deploy from GitHub repo"
4. Select your Expert-System repository
5. Railway auto-detects Python and deploys
6. Access your app at the provided URL

---

### Option 6: Vercel (Serverless)

#### Step 1: Create `vercel.json`

```json
{
  "version": 2,
  "builds": [
    {
      "src": "app.py",
      "use": "@vercel/python"
    }
  ],
  "routes": [
    {
      "src": "/(.*)",
      "dest": "app.py"
    }
  ]
}
```

#### Step 2: Install Vercel CLI

```bash
npm install -g vercel
```

#### Step 3: Deploy

```bash
cd crop_disease_expert_system
vercel
```

Follow prompts, and your app will be deployed instantly.

---

### Option 7: Docker Container (Portable)

#### Step 1: Create `Dockerfile`

```dockerfile
FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

EXPOSE 5000

CMD ["python", "app.py"]
```

#### Step 2: Create `.dockerignore`

```
__pycache__
*.pyc
.git
.gitignore
README.md
```

#### Step 3: Build and Run

```bash
# Build image
docker build -t crop-disease-expert .

# Run container
docker run -p 5000:5000 crop-disease-expert
```

#### Step 4: Deploy to Docker Hub

```bash
docker tag crop-disease-expert yourusername/crop-disease-expert
docker push yourusername/crop-disease-expert
```

---

### Option 8: Google Cloud Platform (Free Tier)

#### Using Google Cloud Run:

1. **Install Google Cloud SDK**
2. **Create `Dockerfile`** (see Option 7)
3. **Deploy:**

```bash
gcloud run deploy crop-disease-expert \
  --source . \
  --platform managed \
  --region us-central1 \
  --allow-unauthenticated
```

---

### Option 9: Azure App Service

#### Using Azure CLI:

```bash
# Login to Azure
az login

# Create resource group
az group create --name crop-expert-rg --location eastus

# Create App Service plan
az appservice plan create --name crop-expert-plan --resource-group crop-expert-rg --sku FREE

# Create web app
az webapp create --resource-group crop-expert-rg --plan crop-expert-plan --name crop-disease-expert --runtime "PYTHON:3.11"

# Deploy code
az webapp up --name crop-disease-expert --resource-group crop-expert-rg
```

---

### Option 10: On Windows Server (Production)

#### Step 1: Install IIS and Python

1. Install IIS with CGI support
2. Install Python 3.11+
3. Install Flask: `pip install flask`

#### Step 2: Install wfastcgi

```powershell
pip install wfastcgi
wfastcgi-enable
```

#### Step 3: Configure IIS

1. Create new website in IIS
2. Point to your app directory
3. Add `web.config`:

```xml
<?xml version="1.0" encoding="UTF-8"?>
<configuration>
  <system.webServer>
    <handlers>
      <add name="Python FastCGI" path="*" verb="*" modules="FastCgiModule" 
           scriptProcessor="C:\Python311\python.exe|C:\Python311\Lib\site-packages\wfastcgi.py" 
           resourceType="Unspecified" requireAccess="Script" />
    </handlers>
  </system.webServer>
  <appSettings>
    <add key="WSGI_HANDLER" value="app.app" />
    <add key="PYTHONPATH" value="C:\inetpub\wwwroot\crop_disease_expert_system" />
  </appSettings>
</configuration>
```

---

## Production Checklist

Before deploying to production:

### 1. Security Updates

```python
# In app.py
if __name__ == '__main__':
    # Set debug=False for production
    app.run(host='0.0.0.0', port=5000, debug=False)
```

### 2. Environment Variables

Create `.env` file:
```
FLASK_ENV=production
SECRET_KEY=your-secret-key-here
```

Update app.py:
```python
import os
from dotenv import load_dotenv

load_dotenv()

app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY', 'fallback-secret-key')
```

### 3. Use Production WSGI Server

Install Gunicorn (Linux/Mac) or Waitress (Windows):

```bash
# Linux/Mac
pip install gunicorn
gunicorn -w 4 -b 0.0.0.0:5000 app:app

# Windows
pip install waitress
waitress-serve --host=0.0.0.0 --port=5000 app:app
```

Update `Procfile`:
```
web: gunicorn app:app
```

### 4. Add Logging

```python
import logging

if not app.debug:
    logging.basicConfig(level=logging.INFO)
    app.logger.setLevel(logging.INFO)
```

### 5. Error Handling

```python
@app.errorhandler(404)
def not_found(error):
    return render_template('404.html'), 404

@app.errorhandler(500)
def internal_error(error):
    return render_template('500.html'), 500
```

---

## Recommended Deployment Path

### For Students/Learning (FREE):
**→ PythonAnywhere** (Easiest, 100% free, no credit card)

### For Quick Demo (FREE):
**→ Render** (GitHub integration, automatic deploys)

### For Professional Project (FREE tier available):
**→ Railway or Heroku** (Easy scaling, good documentation)

### For Enterprise/Production:
**→ AWS, Azure, or GCP** (Most features, best performance)

---

## Cost Comparison

| Platform | Free Tier | Paid Plans | Best For |
|----------|-----------|------------|----------|
| PythonAnywhere | Yes (limited) | $5/mo+ | Beginners |
| Render | Yes | $7/mo+ | Modern apps |
| Heroku | Yes | $7/mo+ | Quick deploys |
| Railway | Yes | $5/mo+ | Developers |
| Vercel | Yes | $20/mo+ | Serverless |
| AWS/Azure/GCP | Yes (12 months) | Varies | Enterprise |
| Local Network | Free | N/A | Internal use |

---

## Monitoring Your Deployed App

### 1. Uptime Monitoring
- Use [UptimeRobot](https://uptimerobot.com) (free)
- Checks if your app is online every 5 minutes

### 2. Error Tracking
- Integrate [Sentry](https://sentry.io) (free tier available)

### 3. Analytics
- Add Google Analytics to track usage

---

## Domain Name Setup (Optional)

### 1. Get Free Domain
- [Freenom](https://www.freenom.com) - Free domains
- [Namecheap](https://www.namecheap.com) - Paid domains ($10/year)

### 2. Configure DNS
Point your domain to deployment:
- **A Record:** Point to IP address
- **CNAME Record:** Point to platform URL

### 3. Enable HTTPS
Most platforms provide free SSL certificates automatically.

---

## Troubleshooting

### App Won't Start
```bash
# Check logs
heroku logs --tail  # Heroku
railway logs        # Railway
```

### Port Issues
Ensure app uses environment PORT:
```python
port = int(os.environ.get('PORT', 5000))
```

### Static Files Not Loading
Check static file paths:
```python
url_for('static', filename='style.css')
```

### Database Connection (if added later)
Use environment variables:
```python
DATABASE_URL = os.environ.get('DATABASE_URL')
```

---

## Next Steps After Deployment

1. ✅ Share URL with users
2. ✅ Monitor for errors
3. ✅ Collect user feedback
4. ✅ Iterate and improve
5. ✅ Add analytics
6. ✅ Document API
7. ✅ Create user guide
8. ✅ Set up CI/CD pipeline

---

## Support

For deployment issues:
- Check platform documentation
- Review application logs
- Test locally first
- Verify all files uploaded
- Check environment variables

---

**Happy Deploying! 🚀**
