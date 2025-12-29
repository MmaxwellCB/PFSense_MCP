# Installation Guide

This guide covers different ways to install and run the pfSense Monitor Agent.

## Prerequisites

- Python 3.6 or higher
- Network access to your pfSense web interface
- Gmail account with 2-Factor Authentication enabled
- pfSense with web interface accessible

## Method 1: Direct Python Installation

### 1. Clone the Repository
```bash
git clone https://github.com/yourusername/pfsense-monitor.git
cd pfsense-monitor
```

### 2. Create Virtual Environment (Recommended)
```bash
python3 -m venv venv
source venv/bin/activate  # Linux/Mac
# or
venv\Scripts\activate     # Windows
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Configure
```bash
cp config.example.json config.json
python3 setup.py
```

### 5. Run
```bash
python3 pfsense_monitor.py
```

## Method 2: Docker Installation

### 1. Clone and Build
```bash
git clone https://github.com/yourusername/pfsense-monitor.git
cd pfsense-monitor
cp config.example.json config.json
# Edit config.json with your settings
docker build -t pfsense-monitor .
```

### 2. Run Container
```bash
docker run -d \
  --name pfsense-monitor \
  --restart unless-stopped \
  -v $(pwd)/config.json:/app/config.json:ro \
  -v $(pwd)/logs:/app/logs \
  pfsense-monitor
```

### 3. Using Docker Compose
```bash
docker-compose up -d
```

## Method 3: Systemd Service (Linux)

### 1. Install Python Version
Follow Method 1 steps 1-4

### 2. Create Service
```bash
python3 systemd_service.py
```

### 3. Manage Service
```bash
sudo systemctl start pfsense-monitor
sudo systemctl enable pfsense-monitor
sudo systemctl status pfsense-monitor
```

## Configuration Details

### pfSense Settings
- **host**: IP address or hostname of your pfSense
- **username**: pfSense admin username (usually 'admin')
- **password**: pfSense admin password
- **verify_ssl**: Set to false for self-signed certificates

### Gmail Settings
1. Enable 2-Factor Authentication on your Google account
2. Go to Google Account > Security > 2-Step Verification > App passwords
3. Generate an app password for "Mail"
4. Use this app password (not your regular password)

### Threshold Settings
- **cpu_percent**: CPU usage percentage (0-100)
- **load_avg**: System load average (typically 0-4 for most systems)

### Timing Settings
- **check_interval_seconds**: How often to check (300 = 5 minutes)
- **alert_cooldown_minutes**: Minimum time between alerts (30 minutes)

## Troubleshooting

### Connection Issues
```bash
# Test pfSense connection
python3 setup.py test

# Check logs
tail -f pfsense_monitor.log
```

### Gmail Issues
- Verify 2FA is enabled
- Use app password, not regular password
- Check Gmail security settings
- Ensure "Less secure app access" is disabled (use app passwords instead)

### Permission Issues (Linux)
```bash
# If running as service
sudo chown -R $USER:$USER /path/to/pfsense-monitor
chmod +x pfsense_monitor.py
```

## Monitoring Multiple pfSense Instances

Create separate configuration files:
```bash
cp config.json config-site1.json
cp config.json config-site2.json
# Edit each with different pfSense details

# Run multiple instances
python3 pfsense_monitor.py config-site1.json &
python3 pfsense_monitor.py config-site2.json &
```

## Updating

### Python Installation
```bash
git pull origin main
pip install -r requirements.txt --upgrade
# Restart the service
```

### Docker Installation
```bash
git pull origin main
docker-compose down
docker-compose build
docker-compose up -d
```

## Uninstalling

### Python Installation
```bash
# Stop if running as service
sudo systemctl stop pfsense-monitor
sudo systemctl disable pfsense-monitor
python3 systemd_service.py remove

# Remove files
rm -rf /path/to/pfsense-monitor
```

### Docker Installation
```bash
docker-compose down
docker rmi pfsense-monitor
```