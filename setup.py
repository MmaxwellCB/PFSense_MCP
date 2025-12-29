#!/usr/bin/env python3
"""
Setup script for pfSense Monitor
"""

import json
import getpass
import sys

def setup_config():
    """Interactive setup for configuration file."""
    print("pfSense Monitor Setup")
    print("=" * 30)
    
    config = {
        "pfsense": {},
        "thresholds": {},
        "gmail": {},
        "check_interval_seconds": 300,
        "alert_cooldown_minutes": 30,
        "log_level": "INFO"
    }
    
    # pfSense configuration
    print("\n1. pfSense Configuration:")
    config["pfsense"]["host"] = input("pfSense IP/hostname (e.g., 192.168.1.1): ").strip()
    config["pfsense"]["username"] = input("pfSense username (default: admin): ").strip() or "admin"
    config["pfsense"]["password"] = getpass.getpass("pfSense password: ")
    
    ssl_verify = input("Verify SSL certificates? (y/N): ").strip().lower()
    config["pfsense"]["verify_ssl"] = ssl_verify == 'y'
    
    # Threshold configuration
    print("\n2. Alert Thresholds:")
    try:
        cpu_threshold = input("CPU usage threshold % (default: 80): ").strip()
        config["thresholds"]["cpu_percent"] = float(cpu_threshold) if cpu_threshold else 80.0
        
        load_threshold = input("Load average threshold (default: 2.0): ").strip()
        config["thresholds"]["load_avg"] = float(load_threshold) if load_threshold else 2.0
    except ValueError:
        print("Invalid threshold values, using defaults")
        config["thresholds"]["cpu_percent"] = 80.0
        config["thresholds"]["load_avg"] = 2.0
    
    # Gmail configuration
    print("\n3. Gmail Configuration:")
    print("Note: You'll need to generate an App Password for Gmail")
    print("Go to: Google Account > Security > 2-Step Verification > App passwords")
    
    config["gmail"]["from_email"] = input("From email address: ").strip()
    config["gmail"]["to_email"] = input("Alert recipient email: ").strip()
    config["gmail"]["app_password"] = getpass.getpass("Gmail App Password: ")
    
    # Monitoring intervals
    print("\n4. Monitoring Configuration:")
    try:
        check_interval = input("Check interval in seconds (default: 300): ").strip()
        config["check_interval_seconds"] = int(check_interval) if check_interval else 300
        
        cooldown = input("Alert cooldown in minutes (default: 30): ").strip()
        config["alert_cooldown_minutes"] = int(cooldown) if cooldown else 30
    except ValueError:
        print("Invalid interval values, using defaults")
        config["check_interval_seconds"] = 300
        config["alert_cooldown_minutes"] = 30
    
    # Save configuration
    try:
        with open('config.json', 'w') as f:
            json.dump(config, f, indent=2)
        print("\n✓ Configuration saved to config.json")
        return True
    except Exception as e:
        print(f"\n✗ Failed to save configuration: {e}")
        return False

def test_connection():
    """Test connection to pfSense."""
    try:
        from pfsense_monitor import PfSenseMonitor
        
        print("\nTesting pfSense connection...")
        monitor = PfSenseMonitor()
        stats = monitor.get_system_stats()
        
        if stats:
            print("✓ Successfully connected to pfSense")
            print(f"Current stats: {stats}")
            return True
        else:
            print("✗ Failed to retrieve stats from pfSense")
            return False
    except Exception as e:
        print(f"✗ Connection test failed: {e}")
        return False

def main():
    """Main setup function."""
    print("Welcome to pfSense Monitor Setup!")
    
    if len(sys.argv) > 1 and sys.argv[1] == "test":
        test_connection()
        return
    
    # Setup configuration
    if not setup_config():
        print("Setup failed. Please try again.")
        return
    
    # Test connection
    test_choice = input("\nTest connection now? (Y/n): ").strip().lower()
    if test_choice != 'n':
        test_connection()
    
    print("\nSetup complete!")
    print("To start monitoring, run: python3 pfsense_monitor.py")
    print("To test connection only, run: python3 setup.py test")

if __name__ == "__main__":
    main()