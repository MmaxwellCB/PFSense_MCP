# Configuration Guide

This document explains all configuration options for the pfSense Monitor Agent.

## Configuration File Structure

The `config.json` file contains all settings for the monitor:

```json
{
  "pfsense": {
    "host": "192.168.1.1",
    "username": "admin", 
    "password": "your_password",
    "verify_ssl": false
  },
  "thresholds": {
    "cpu_percent": 80,
    "load_avg": 2.0
  },
  "gmail": {
    "from_email": "monitor@yourdomain.com",
    "to_email": "alerts@yourdomain.com", 
    "app_password": "your_app_password"
  },
  "check_interval_seconds": 300,
  "alert_cooldown_minutes": 30,
  "log_level": "INFO"
}
```

## pfSense Configuration

### host
- **Type**: String
- **Required**: Yes
- **Description**: IP address or hostname of your pfSense firewall
- **Examples**: 
  - `"192.168.1.1"` (typical LAN IP)
  - `"pfsense.local"` (hostname)
  - `"10.0.0.1"` (custom network)

### username
- **Type**: String  
- **Required**: Yes
- **Default**: Usually "admin"
- **Description**: pfSense web interface username
- **Security**: Use a dedicated monitoring user if possible

### password
- **Type**: String
- **Required**: Yes
- **Description**: pfSense web interface password
- **Security**: Store securely, consider using environment variables

### verify_ssl
- **Type**: Boolean
- **Required**: No
- **Default**: false
- **Description**: Whether to verify SSL certificates
- **Note**: Most pfSense installations use self-signed certificates

## Threshold Configuration

### cpu_percent
- **Type**: Number (0-100)
- **Required**: Yes
- **Default**: 80
- **Description**: CPU usage percentage that triggers alerts
- **Recommendations**:
  - Home networks: 70-80%
  - Business networks: 60-70%
  - Critical systems: 50-60%

### load_avg
- **Type**: Number (typically 0-8)
- **Required**: Yes
- **Default**: 2.0
- **Description**: System load average that triggers alerts
- **Guidelines**:
  - Single core: 1.0 = 100% utilization
  - Dual core: 2.0 = 100% utilization
  - Quad core: 4.0 = 100% utilization
- **Recommendations**:
  - Conservative: 0.7 * number of cores
  - Moderate: 1.0 * number of cores
  - Aggressive: 1.5 * number of cores

## Gmail Configuration

### from_email
- **Type**: String (email address)
- **Required**: Yes
- **Description**: Gmail address to send alerts from
- **Requirements**: Must have 2FA enabled

### to_email
- **Type**: String (email address)
- **Required**: Yes
- **Description**: Email address to receive alerts
- **Note**: Can be same as from_email or different

### app_password
- **Type**: String
- **Required**: Yes
- **Description**: Gmail app-specific password
- **Setup**:
  1. Enable 2FA on Google account
  2. Go to Google Account > Security > 2-Step Verification
  3. Click "App passwords"
  4. Generate password for "Mail"
  5. Use this 16-character password

## Timing Configuration

### check_interval_seconds
- **Type**: Integer
- **Required**: No
- **Default**: 300 (5 minutes)
- **Description**: How often to check pfSense metrics
- **Recommendations**:
  - High-traffic networks: 60-180 seconds
  - Normal networks: 300-600 seconds
  - Low-priority monitoring: 900-1800 seconds
- **Considerations**: More frequent checks use more resources

### alert_cooldown_minutes
- **Type**: Integer
- **Required**: No
- **Default**: 30
- **Description**: Minimum time between alerts for same metric
- **Purpose**: Prevents email spam during extended high usage
- **Recommendations**:
  - Critical systems: 15-30 minutes
  - Normal systems: 30-60 minutes
  - Non-critical: 60-120 minutes

## Logging Configuration

### log_level
- **Type**: String
- **Required**: No
- **Default**: "INFO"
- **Options**: "DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"
- **Descriptions**:
  - **DEBUG**: Detailed information for troubleshooting
  - **INFO**: General information about operations
  - **WARNING**: Something unexpected but not critical
  - **ERROR**: Serious problems that prevent operation
  - **CRITICAL**: Very serious errors

## Advanced Configuration

### Environment Variables
You can override config values with environment variables:

```bash
export PFSENSE_HOST="192.168.1.1"
export PFSENSE_USERNAME="admin"
export PFSENSE_PASSWORD="secret"
export GMAIL_FROM="monitor@example.com"
export GMAIL_TO="alerts@example.com"
export GMAIL_APP_PASSWORD="abcd efgh ijkl mnop"
```

### Multiple Configurations
For monitoring multiple pfSense instances:

```bash
# Create separate config files
cp config.json config-site1.json
cp config.json config-site2.json

# Run with specific config
python3 pfsense_monitor.py config-site1.json
```

## Security Best Practices

1. **File Permissions**: Restrict config file access
   ```bash
   chmod 600 config.json
   ```

2. **Dedicated User**: Create a monitoring-only pfSense user

3. **Network Security**: Use VPN if monitoring remotely

4. **Gmail Security**: Use app passwords, not main password

5. **Log Security**: Rotate logs, secure log files

## Validation

Test your configuration:
```bash
python3 setup.py test
```

This will:
- Validate JSON syntax
- Test pfSense connection
- Verify Gmail authentication
- Check threshold values

## Common Issues

### SSL Certificate Errors
```json
{
  "pfsense": {
    "verify_ssl": false
  }
}
```

### Gmail Authentication Errors
- Ensure 2FA is enabled
- Use app password, not regular password
- Check for typos in email addresses

### Connection Timeouts
- Verify pfSense is accessible
- Check firewall rules
- Confirm web interface is enabled

### High False Positives
- Increase thresholds
- Extend cooldown period
- Check if pfSense is actually overloaded