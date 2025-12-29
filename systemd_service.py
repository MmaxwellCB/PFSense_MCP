#!/usr/bin/env python3
"""
Script to create systemd service for pfSense monitor
"""

import os
import sys
import subprocess
from pathlib import Path

def create_systemd_service():
    """Create systemd service file for pfSense monitor."""
    
    # Get current directory and Python path
    current_dir = Path.cwd().absolute()
    python_path = sys.executable
    
    service_content = f"""[Unit]
Description=pfSense Monitor Agent
After=network.target
Wants=network.target

[Service]
Type=simple
User={os.getenv('USER', 'root')}
WorkingDirectory={current_dir}
ExecStart={python_path} {current_dir}/pfsense_monitor.py
Restart=always
RestartSec=10
StandardOutput=journal
StandardError=journal

[Install]
WantedBy=multi-user.target
"""
    
    service_file = "/etc/systemd/system/pfsense-monitor.service"
    
    try:
        # Write service file (requires sudo)
        print(f"Creating systemd service file: {service_file}")
        
        with open("/tmp/pfsense-monitor.service", "w") as f:
            f.write(service_content)
        
        # Move to systemd directory with sudo
        subprocess.run(["sudo", "mv", "/tmp/pfsense-monitor.service", service_file], check=True)
        
        # Reload systemd
        subprocess.run(["sudo", "systemctl", "daemon-reload"], check=True)
        
        print("✓ Systemd service created successfully!")
        print("\nTo manage the service:")
        print("  Start:   sudo systemctl start pfsense-monitor")
        print("  Stop:    sudo systemctl stop pfsense-monitor")
        print("  Enable:  sudo systemctl enable pfsense-monitor")
        print("  Status:  sudo systemctl status pfsense-monitor")
        print("  Logs:    sudo journalctl -u pfsense-monitor -f")
        
        # Ask if user wants to enable and start
        enable = input("\nEnable service to start on boot? (Y/n): ").strip().lower()
        if enable != 'n':
            subprocess.run(["sudo", "systemctl", "enable", "pfsense-monitor"], check=True)
            print("✓ Service enabled for startup")
        
        start = input("Start service now? (Y/n): ").strip().lower()
        if start != 'n':
            subprocess.run(["sudo", "systemctl", "start", "pfsense-monitor"], check=True)
            print("✓ Service started")
            
            # Show status
            subprocess.run(["sudo", "systemctl", "status", "pfsense-monitor", "--no-pager"])
        
    except subprocess.CalledProcessError as e:
        print(f"✗ Failed to create service: {e}")
        return False
    except Exception as e:
        print(f"✗ Unexpected error: {e}")
        return False
    
    return True

def remove_systemd_service():
    """Remove systemd service."""
    try:
        print("Removing pfSense monitor service...")
        
        # Stop and disable service
        subprocess.run(["sudo", "systemctl", "stop", "pfsense-monitor"], check=False)
        subprocess.run(["sudo", "systemctl", "disable", "pfsense-monitor"], check=False)
        
        # Remove service file
        subprocess.run(["sudo", "rm", "/etc/systemd/system/pfsense-monitor.service"], check=True)
        
        # Reload systemd
        subprocess.run(["sudo", "systemctl", "daemon-reload"], check=True)
        
        print("✓ Service removed successfully!")
        
    except subprocess.CalledProcessError as e:
        print(f"✗ Failed to remove service: {e}")
        return False
    except Exception as e:
        print(f"✗ Unexpected error: {e}")
        return False
    
    return True

def main():
    """Main function."""
    if len(sys.argv) > 1:
        if sys.argv[1] == "remove":
            remove_systemd_service()
            return
        elif sys.argv[1] == "install":
            create_systemd_service()
            return
    
    print("pfSense Monitor - Systemd Service Manager")
    print("=" * 40)
    print("1. Install service")
    print("2. Remove service")
    print("3. Exit")
    
    choice = input("\nSelect option (1-3): ").strip()
    
    if choice == "1":
        create_systemd_service()
    elif choice == "2":
        remove_systemd_service()
    elif choice == "3":
        print("Goodbye!")
    else:
        print("Invalid choice")

if __name__ == "__main__":
    main()