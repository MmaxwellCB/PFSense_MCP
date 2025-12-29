# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [1.0.0] - 2025-12-29

### Added
- Initial release of pfSense Monitor Agent
- CPU usage monitoring with configurable thresholds
- Load average monitoring with configurable thresholds
- Gmail alert system with SMTP authentication
- Alert cooldown system to prevent spam
- Comprehensive logging to file and console
- Interactive setup script for easy configuration
- Systemd service integration for Linux systems
- HTML parsing for pfSense system status page
- Session-based authentication with pfSense web interface
- Graceful error handling for network and parsing failures
- Type hints throughout codebase for better maintainability

### Features
- **Monitoring**: Tracks CPU usage percentage and system load average
- **Alerting**: Sends Gmail notifications when thresholds are exceeded
- **Configuration**: JSON-based configuration with example file
- **Logging**: Dual logging to file and console with configurable levels
- **Service**: Systemd service support for background operation
- **Setup**: Interactive configuration wizard
- **Testing**: Connection testing functionality

### Technical Details
- Python 3.6+ compatibility
- Minimal dependencies (requests, smtplib, standard library)
- Session-based authentication with pfSense
- Regex-based HTML parsing for metric extraction
- SMTP over TLS for secure email delivery
- Configurable check intervals and alert cooldowns