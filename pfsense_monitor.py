#!/usr/bin/env python3
"""
pfSense CPU and Load Monitor Agent
Monitors pfSense system metrics and sends Gmail alerts when thresholds are exceeded.
"""

import requests
import smtplib
import time
import json
import logging
from datetime import datetime
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from typing import Dict, Optional
import xml.etree.ElementTree as ET

class PfSenseMonitor:
    def __init__(self, config_file: str = "config.json"):
        """Initialize the pfSense monitor with configuration."""
        self.config = self.load_config(config_file)
        self.setup_logging()
        self.last_alert_time = {}
        
    def load_config(self, config_file: str) -> Dict:
        """Load configuration from JSON file."""
        try:
            with open(config_file, 'r') as f:
                return json.load(f)
        except FileNotFoundError:
            logging.error(f"Configuration file {config_file} not found")
            raise
        except json.JSONDecodeError:
            logging.error(f"Invalid JSON in configuration file {config_file}")
            raise
    
    def setup_logging(self):
        """Setup logging configuration."""
        log_level = self.config.get('log_level', 'INFO')
        logging.basicConfig(
            level=getattr(logging, log_level),
            format='%(asctime)s - %(levelname)s - %(message)s',
            handlers=[
                logging.FileHandler('pfsense_monitor.log'),
                logging.StreamHandler()
            ]
        )
        
    def get_system_stats(self) -> Optional[Dict]:
        """Fetch system statistics from pfSense."""
        try:
            # pfSense XML-RPC or REST API endpoint
            url = f"https://{self.config['pfsense']['host']}/status_system.php"
            
            # Create session for authentication
            session = requests.Session()
            session.verify = self.config['pfsense'].get('verify_ssl', False)
            
            # Login to pfSense
            login_data = {
                'usernamefld': self.config['pfsense']['username'],
                'passwordfld': self.config['pfsense']['password'],
                'login': 'Sign In'
            }
            
            login_url = f"https://{self.config['pfsense']['host']}/index.php"
            session.post(login_url, data=login_data)
            
            # Get system status page
            response = session.get(url)
            response.raise_for_status()
            
            # Parse the HTML response to extract CPU and load info
            stats = self.parse_system_stats(response.text)
            
            logging.info(f"Retrieved stats: CPU: {stats.get('cpu_usage', 'N/A')}%, Load: {stats.get('load_avg', 'N/A')}")
            return stats
            
        except requests.exceptions.RequestException as e:
            logging.error(f"Failed to fetch system stats: {e}")
            return None
        except Exception as e:
            logging.error(f"Unexpected error fetching stats: {e}")
            return None
    
    def parse_system_stats(self, html_content: str) -> Dict:
        """Parse HTML content to extract CPU and load statistics."""
        stats = {}
        
        # This is a simplified parser - you may need to adjust based on your pfSense version
        # Look for CPU usage patterns in the HTML
        import re
        
        # Extract CPU usage (pattern may vary by pfSense version)
        cpu_pattern = r'CPU usage.*?(\d+(?:\.\d+)?)%'
        cpu_match = re.search(cpu_pattern, html_content, re.IGNORECASE)
        if cpu_match:
            stats['cpu_usage'] = float(cpu_match.group(1))
        
        # Extract load average
        load_pattern = r'Load average.*?(\d+(?:\.\d+)?)'
        load_match = re.search(load_pattern, html_content, re.IGNORECASE)
        if load_match:
            stats['load_avg'] = float(load_match.group(1))
        
        return stats
    
    def check_thresholds(self, stats: Dict) -> Dict:
        """Check if any metrics exceed configured thresholds."""
        alerts = {}
        
        cpu_usage = stats.get('cpu_usage')
        load_avg = stats.get('load_avg')
        
        if cpu_usage is not None:
            cpu_threshold = self.config['thresholds']['cpu_percent']
            if cpu_usage > cpu_threshold:
                alerts['cpu'] = {
                    'current': cpu_usage,
                    'threshold': cpu_threshold,
                    'message': f"CPU usage is {cpu_usage}% (threshold: {cpu_threshold}%)"
                }
        
        if load_avg is not None:
            load_threshold = self.config['thresholds']['load_avg']
            if load_avg > load_threshold:
                alerts['load'] = {
                    'current': load_avg,
                    'threshold': load_threshold,
                    'message': f"Load average is {load_avg} (threshold: {load_threshold})"
                }
        
        return alerts
    
    def should_send_alert(self, alert_type: str) -> bool:
        """Check if enough time has passed since last alert to avoid spam."""
        cooldown = self.config.get('alert_cooldown_minutes', 30) * 60
        now = time.time()
        
        if alert_type not in self.last_alert_time:
            return True
        
        return (now - self.last_alert_time[alert_type]) > cooldown
    
    def send_gmail_alert(self, alerts: Dict):
        """Send alert email via Gmail."""
        try:
            gmail_config = self.config['gmail']
            
            # Create message
            msg = MIMEMultipart()
            msg['From'] = gmail_config['from_email']
            msg['To'] = gmail_config['to_email']
            msg['Subject'] = f"pfSense Alert - {self.config['pfsense']['host']}"
            
            # Create email body
            body = f"pfSense System Alert\n"
            body += f"Host: {self.config['pfsense']['host']}\n"
            body += f"Time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n"
            body += "Threshold Violations:\n"
            
            for alert_type, alert_info in alerts.items():
                body += f"- {alert_info['message']}\n"
            
            msg.attach(MIMEText(body, 'plain'))
            
            # Send email
            server = smtplib.SMTP('smtp.gmail.com', 587)
            server.starttls()
            server.login(gmail_config['from_email'], gmail_config['app_password'])
            
            text = msg.as_string()
            server.sendmail(gmail_config['from_email'], gmail_config['to_email'], text)
            server.quit()
            
            # Update last alert times
            current_time = time.time()
            for alert_type in alerts.keys():
                self.last_alert_time[alert_type] = current_time
            
            logging.info(f"Alert email sent successfully for: {', '.join(alerts.keys())}")
            
        except Exception as e:
            logging.error(f"Failed to send email alert: {e}")
    
    def run_monitoring_cycle(self):
        """Run a single monitoring cycle."""
        logging.info("Starting monitoring cycle")
        
        # Get system stats
        stats = self.get_system_stats()
        if not stats:
            logging.warning("No stats retrieved, skipping cycle")
            return
        
        # Check thresholds
        alerts = self.check_thresholds(stats)
        
        if alerts:
            logging.warning(f"Threshold violations detected: {list(alerts.keys())}")
            
            # Filter alerts based on cooldown
            alerts_to_send = {
                alert_type: alert_info 
                for alert_type, alert_info in alerts.items()
                if self.should_send_alert(alert_type)
            }
            
            if alerts_to_send:
                self.send_gmail_alert(alerts_to_send)
            else:
                logging.info("Alerts suppressed due to cooldown period")
        else:
            logging.info("All metrics within normal thresholds")
    
    def run(self):
        """Main monitoring loop."""
        logging.info("Starting pfSense monitor")
        
        try:
            while True:
                self.run_monitoring_cycle()
                
                # Wait for next cycle
                sleep_time = self.config.get('check_interval_seconds', 300)
                logging.info(f"Sleeping for {sleep_time} seconds")
                time.sleep(sleep_time)
                
        except KeyboardInterrupt:
            logging.info("Monitor stopped by user")
        except Exception as e:
            logging.error(f"Unexpected error in main loop: {e}")
            raise

if __name__ == "__main__":
    monitor = PfSenseMonitor()
    monitor.run()