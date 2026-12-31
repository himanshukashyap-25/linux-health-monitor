# Smart Linux Health Monitoring & Alert System

An automated Linux system monitoring solution built using
Python, Bash scripting, and Cron to monitor system resources,
detect high resource utilization, and maintain health reports.

## Features

- CPU, RAM, and disk utilization monitoring
- Top 5 memory-consuming process identification
- Configurable threshold-based alerts
- Automated system health logging
- Timestamp-based report generation
- Scheduled monitoring every 5 minutes
- Log rotation and compressed backups
- Automatic cleanup of reports older than 7 days
- Configuration validation and fallback mechanism
- Modular Python architecture

## Technologies Used

- Python
- Linux (Ubuntu)
- Psutil
- Bash Scripting
- Cron Scheduler
- JSON
- Logrotate
- Oracle VirtualBox

## Project Structure

```text
linux-health-monitor/
├── src/
│   ├── main.py
│   ├── system_monitor.py
│   ├── process_monitor.py
│   ├── alert_system.py
│   ├── logger.py
│   ├── report_generator.py
│   └── cleanup.py
├── config/
│   ├── settings.json
│   └── logrotate.conf
├── logs/
├── reports/
├── run_monitor.sh
├── requirements.txt
├── .gitignore
└── README.md
```

## System Architecture

Cron Scheduler
    -> Bash Script
    -> Main Controller
    -> Resource Monitoring
    -> Process Monitoring
    -> Alert Detection and Logging
    -> Report Cleanup
    -> Report Generation

## Installation

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
chmod +x run_monitor.sh
```

## Usage

```bash
./run_monitor.sh
```

## Default Alert Thresholds

| Resource | Threshold |
|----------|-----------|
| CPU | 80% |
| RAM | 85% |
| Disk | 90% |

Thresholds can be modified in config/settings.json.

## Automation

Configure a Cron job using crontab -e:

```bash
*/5 * * * * /absolute/project/path/run_monitor.sh >> /absolute/project/path/logs/cron.log 2>&1
```

Replace the example path with your actual project path.
Create the logs directory before enabling the Cron job.

For Cron log rotation, update the absolute path in
config/logrotate.conf and schedule logrotate separately.

## Testing

- System resource monitoring
- Process monitoring
- Normal and warning alert conditions
- Missing configuration fallback
- Log file generation
- Report generation
- Report cleanup
- Bash script execution
- Scheduled Cron execution
- Forced Cron log rotation

## Limitations

- Monitors the Linux guest system when running in VirtualBox.
- Alerts are recorded locally, not sent through email or SMS.
- Reports currently read the active system health log.
- Monitoring requires the Linux system to remain running.

## Author

Himanshu Kashyap

## Project Objective

To demonstrate practical skills in Linux administration,
Python automation, system monitoring, task scheduling,
configuration management, and resource management.


## Project Screenshots

### System health monitoring and integrated execution

![System monitoring output](screenshots/system_monitor.webp)

### Top five memory-consuming processes

![Process monitoring output](screenshots/process_monitor.webp)

### Alert system test

Warnings were intentionally triggered by temporarily lowering the thresholds during testing, not by overloading the system.

![Simulated warning test](screenshots/alerts.webp)

### Automated monitoring with Cron

![Scheduled monitoring output](screenshots/cron_automation.webp)

### Generated system health report

![Health report output](screenshots/health_report.webp)

## Architecture Diagram

```mermaid
flowchart TD
    A[Cron scheduler] --> B[run_monitor.sh]
    B --> C[main.py]
    C --> D[CPU, RAM and disk monitoring]
    D --> E[Top five memory-consuming processes]
    E --> F[Alert detection and logging]
    G[JSON threshold settings] --> F
    F --> H[Report cleanup]
    H --> I[Health report generation]
    F --> J[(System health log)]
    J --> I
```

