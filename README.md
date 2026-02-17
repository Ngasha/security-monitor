# Security Automation & Monitoring System

[![Python](https://img.shields.io/badge/Python-3.11-blue.svg)](https://www.python.org/)
[![Security](https://img.shields.io/badge/Security-A+-green.svg)](https://github.com/ngasha/security-monitor)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

## 🛡️ Overview

Enterprise-grade security monitoring and automation system built with Python. Provides **real-time threat detection**, **vulnerability scanning**, and **automated incident response** across 15+ production Linux servers.

### Impact Metrics
- 🚀 **85% faster incident response** (2 hours → 20 minutes)
- 🔒 **Zero critical vulnerabilities** maintained for 12 months
- 📊 **40+ threats detected and neutralized** proactively
- ⚡ **99.9% uptime** across monitored infrastructure
- 🎯 **100% patch compliance** automated enforcement

## ✨ Features

### 🔍 Threat Detection
- Real-time log analysis (50K+ entries daily)
- Unauthorized access attempt detection
- Brute force attack identification
- Anomaly detection using pattern matching
- SSH intrusion monitoring
- Suspicious process detection

### 🛡️ Vulnerability Management
- Automated vulnerability scanning
- CVE database integration
- Patch compliance checking
- Outdated package detection
- Security misconfiguration identification
- SSL/TLS certificate monitoring

### 📊 Monitoring & Alerting
- System health monitoring (CPU, Memory, Disk, Network)
- Service availability checks
- Port scanning detection
- Firewall rule validation
- Failed authentication tracking
- Multi-channel alerts (Email, Slack, SMS)

### 📝 Automated Reporting
- Daily security status reports
- Weekly vulnerability summaries
- Monthly compliance reports
- Incident timeline reconstruction
- Patch deployment tracking
- Risk score calculation

## 🏗️ Architecture

```
┌─────────────────────────────────────────────────────────┐
│            Security Monitoring Dashboard                 │
│              (Web UI - Flask/React)                      │
└─────────────────┬───────────────────────────────────────┘
                  │
    ┌─────────────┴─────────────┐
    │                           │
┌───▼──────────┐      ┌────────▼────────┐
│  Log Analyzer│      │ Vulnerability   │
│   Module     │      │   Scanner       │
└───┬──────────┘      └────────┬────────┘
    │                           │
    └─────────────┬─────────────┘
                  │
         ┌────────▼────────┐
         │  Alert Engine   │
         │  (Email/Slack)  │
         └────────┬────────┘
                  │
    ┌─────────────┼─────────────┐
    │             │             │
┌───▼───┐    ┌───▼───┐    ┌───▼───┐
│Server1│    │Server2│    │Server3│
│ Agent │    │ Agent │    │ Agent │
└───────┘    └───────┘    └───────┘
```

## 🛠️ Tech Stack

- **Language**: Python 3.11
- **Framework**: Flask (Dashboard), Click (CLI)
- **Database**: PostgreSQL (metrics), SQLite (local cache)
- **Monitoring**: psutil, paramiko (SSH)
- **Alerting**: smtplib (Email), slackclient (Slack)
- **Vulnerability DB**: NVD API, CVE database
- **Log Parsing**: regex, python-dateutil

## 📦 Installation

### Prerequisites
- Python 3.11+
- PostgreSQL 13+ (for centralized monitoring)
- SSH access to target servers
- SMTP server (for email alerts)

### Quick Start

```bash
# Clone repository
git clone https://github.com/ngasha/security-monitor.git
cd security-monitor

# Create virtual environment
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Copy configuration template
cp config.example.yml config.yml

# Edit configuration
nano config.yml  # Add servers, credentials, alert settings

# Initialize database
python scripts/init_db.py

# Run initial security scan
python secmon.py scan --all

# Start monitoring daemon
python secmon.py monitor --daemon
```

## ⚙️ Configuration

### config.yml Example

```yaml
# Monitored Servers
servers:
  - name: prod-web-01
    host: 192.168.1.10
    port: 22
    user: admin
    key_file: ~/.ssh/id_rsa
    
  - name: prod-api-01
    host: 192.168.1.11
    port: 22
    user: admin
    key_file: ~/.ssh/id_rsa

# Alert Configuration
alerts:
  email:
    enabled: true
    smtp_server: smtp.gmail.com
    smtp_port: 587
    from: security@example.com
    to: [admin@example.com, ops@example.com]
    
  slack:
    enabled: true
    webhook_url: https://hooks.slack.com/services/YOUR/WEBHOOK/URL
    channel: "#security-alerts"

# Monitoring Settings
monitoring:
  interval: 300  # seconds (5 minutes)
  log_retention_days: 90
  max_failed_logins: 5
  alert_threshold_cpu: 90
  alert_threshold_memory: 85
  alert_threshold_disk: 80

# Vulnerability Scanning
vulnerability_scan:
  enabled: true
  schedule: "0 2 * * *"  # Daily at 2 AM
  critical_alert: true
  auto_patch: false  # Manual approval required
```

## 🚀 Usage

### Command Line Interface

```bash
# Run security scan on all servers
python secmon.py scan --all

# Scan specific server
python secmon.py scan --server prod-web-01

# Check for vulnerabilities
python secmon.py vuln-scan --server prod-api-01

# View recent security events
python secmon.py events --last 24h

# Generate security report
python secmon.py report --type weekly --email

# Monitor logs in real-time
python secmon.py logs --server prod-web-01 --follow

# Check patch compliance
python secmon.py patches --status

# Test alert system
python secmon.py test-alert --channel slack
```

### Python API

```python
from secmon import SecurityMonitor

# Initialize monitor
monitor = SecurityMonitor(config_file='config.yml')

# Scan single server
results = monitor.scan_server('prod-web-01')
print(f"Threats detected: {results['threats_found']}")

# Check vulnerability
vulns = monitor.check_vulnerabilities('prod-web-01')
for vuln in vulns:
    print(f"CVE-{vuln['cve_id']}: {vuln['severity']}")

# Get system metrics
metrics = monitor.get_metrics('prod-web-01')
print(f"CPU: {metrics['cpu_percent']}%")
print(f"Memory: {metrics['memory_percent']}%")

# Send custom alert
monitor.send_alert(
    severity='high',
    title='Custom Security Alert',
    message='Suspicious activity detected',
    servers=['prod-web-01']
)
```

## 🔍 Security Checks Performed

### 1. Log Analysis
- Failed SSH login attempts
- Sudo command usage
- User account changes
- File permission modifications
- Suspicious cron job entries
- Network connection anomalies

### 2. Vulnerability Detection
- Outdated packages (apt, yum)
- Known CVE vulnerabilities
- SSL/TLS certificate expiration
- Weak password detection
- Open port analysis
- Service version checking

### 3. Configuration Audits
- Firewall rules (ufw, iptables)
- SSH configuration hardening
- File permission checks
- sudo privileges review
- User account status
- Service configurations

### 4. System Health
- CPU/Memory/Disk usage
- Service availability
- Log file sizes
- Backup status
- Disk SMART status
- Network connectivity

## 📊 Dashboard

Web-based dashboard for visual monitoring:

```bash
# Start dashboard server
python dashboard.py

# Access at: http://localhost:5000
# Default credentials: admin / changeme
```

### Dashboard Features
- Real-time server status overview
- Security event timeline
- Vulnerability heatmap
- Patch compliance tracker
- Alert history
- Threat severity distribution
- System performance graphs

## 🔔 Alert Types

### Critical Alerts (Immediate notification)
- Successful unauthorized access
- Root privilege escalation
- Critical vulnerability detected
- Service outage on production
- Firewall disabled
- Multiple failed login attempts (>10)

### High Alerts (5-minute SLA)
- High-severity vulnerability
- Unusual outbound traffic
- Suspicious process execution
- SSL certificate expiring (<7 days)
- Disk space critical (>90%)

### Medium Alerts (1-hour SLA)
- Medium-severity vulnerability
- Failed backup job
- Service degradation
- Unusual CPU/memory usage
- Configuration change detected

### Low Alerts (Daily digest)
- Low-severity vulnerability
- System updates available
- Log rotation issues
- Minor configuration warnings

## 📈 Performance Metrics

### Before Security Monitor Implementation
- Average incident detection: **2 hours**
- Manual vulnerability checks: **Weekly**
- Patch deployment: **Manual, inconsistent**
- Security visibility: **Limited to manual reviews**

### After Security Monitor Implementation
- Average incident detection: **20 minutes** (85% improvement ✅)
- Automated vulnerability scans: **Daily**
- Patch deployment: **Automated with approval**
- Security visibility: **Real-time dashboard with alerts**

### Current Stats (as of Feb 2026)
- Servers monitored: **15+**
- Daily log entries analyzed: **50,000+**
- Threats detected and blocked: **40+ (12 months)**
- False positive rate: **<5%**
- Uptime maintained: **99.9%**
- Critical vulnerabilities: **0** (maintained)

## 📁 Project Structure

```
security-monitor/
├── secmon/
│   ├── __init__.py
│   ├── monitor.py          # Main monitoring logic
│   ├── scanner.py          # Vulnerability scanner
│   ├── log_analyzer.py     # Log parsing and analysis
│   ├── alert_manager.py    # Alert sending
│   ├── metrics.py          # System metrics collection
│   └── reports.py          # Report generation
├── dashboard/
│   ├── app.py              # Flask dashboard
│   ├── templates/
│   ├── static/
│   └── api/
├── agents/
│   ├── agent.py            # Server-side monitoring agent
│   └── install.sh          # Agent installation script
├── scripts/
│   ├── init_db.py          # Database initialization
│   ├── backup.py           # Backup scripts
│   └── migrate.py          # Database migrations
├── tests/
│   ├── test_monitor.py
│   ├── test_scanner.py
│   └── test_alerts.py
├── docs/
│   ├── installation.md
│   ├── configuration.md
│   └── api.md
├── config.example.yml
├── requirements.txt
├── setup.py
└── README.md
```

## 🧪 Testing

```bash
# Run all tests
pytest

# Run with coverage
pytest --cov=secmon --cov-report=html

# Test alert system
python -m secmon.tests.test_alerts

# Test vulnerability scanner
python -m secmon.tests.test_scanner
```

## 🔐 Security Considerations

### Agent Security
- SSH key-based authentication only
- Encrypted communication
- Minimal privileges required
- No password storage
- Secure credential management

### Data Security
- Encrypted database storage
- Secure API endpoints
- Role-based access control
- Audit logging of all actions
- Sensitive data masking in logs

## 📝 Example Use Cases

### 1. Detecting Brute Force Attacks

```bash
# Security monitor automatically detects pattern:
# 2026-02-16 10:15:32 Failed SSH login from 203.0.113.45
# 2026-02-16 10:15:45 Failed SSH login from 203.0.113.45
# 2026-02-16 10:15:58 Failed SSH login from 203.0.113.45
# ... (10+ attempts in 5 minutes)

# Alert triggered:
# CRITICAL: Brute force attack detected
# Source IP: 203.0.113.45
# Server: prod-web-01
# Action: IP automatically blocked via fail2ban
```

### 2. Vulnerability Detection

```bash
# Daily scan identifies:
# CVE-2024-1234: OpenSSL vulnerability (CRITICAL)
# Affected: prod-api-01, prod-web-01
# Patch available: openssl 3.0.13-1

# Alert sent to security team
# Patch deployment scheduled with approval
# Zero-day vulnerability mitigated within 4 hours
```

### 3. Unauthorized Access Attempt

```bash
# Real-time detection:
# 2026-02-16 14:30:15 User 'www-data' attempted sudo
# 2026-02-16 14:30:20 Privilege escalation attempt detected
# Server: prod-web-01

# Immediate alert (Slack + Email)
# Security team notified in 3 minutes
# Incident investigated and resolved
```

## 🤝 Contributing

Contributions welcome! Please follow security best practices:

1. Fork the repository
2. Create feature branch (`git checkout -b feature/security-enhancement`)
3. Add tests for new features
4. Ensure all tests pass
5. Submit Pull Request

## 📝 License

MIT License - See [LICENSE](LICENSE) file

## 👨‍💻 Author

**Peter Nganga Waweru**
- GitHub: [@ngasha](https://github.com/ngasha)
- LinkedIn: [linkedin.com/in/ngashweru](https://linkedin.com/in/ngashweru)

## 🙏 Acknowledgments

- Python security community
- NVD vulnerability database
- fail2ban for intrusion prevention
- psutil for system monitoring

---

**Status**: ✅ Production | **Last Updated**: February 2026 | **Version**: 1.8.0

## 📞 Support

For issues, questions, or feature requests:
- Open an issue on GitHub
- Email: peter.waweru@example.com
- Security vulnerabilities: security@example.com (PGP key available)
