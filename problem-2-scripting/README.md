# Problem Statement 2: Python DevOps Scripting

This directory contains two selected DevOps scripting tasks implemented using Python's standard library.

## Selected Objectives

1. System Health Monitor
2. Web Server Log Analyzer

Both scripts were executed and tested in WSL Ubuntu using Python 3.14.4.

## 1. System Health Monitor

Location: `system-health-monitor/`

Monitors Linux system resources and checks them against configurable thresholds.

Features:

- CPU utilization using `/proc/stat`.
- Memory utilization using `/proc/meminfo`.
- Disk utilization using `shutil.disk_usage()`.
- Running process count using `/proc`.
- Configurable thresholds through `config.json`.
- Console output and file-based logging.
- Warnings when configured thresholds are exceeded.

Run from the repository root:

```bash
python3 problem-2-scripting/system-health-monitor/health_monitor.py \
  --config problem-2-scripting/system-health-monitor/config.json
```

## 2. Web Server Log Analyzer

Location: `log-file-analyzer/`

Analyzes Apache/Nginx-style access logs to identify request patterns and HTTP errors.

Features:

- Counts valid HTTP requests.
- Identifies HTTP 404 errors.
- Displays HTTP status-code distribution.
- Finds frequently requested pages.
- Identifies client IP addresses generating the most requests.
- Tracks malformed log entries.
- Generates a text report.

Run from the repository root:

```bash
python3 problem-2-scripting/log-file-analyzer/log_analyzer.py \
  --log problem-2-scripting/log-file-analyzer/sample-access.log \
  --top 3
```

Generate and save a report:

```bash
python3 problem-2-scripting/log-file-analyzer/log_analyzer.py \
  --log problem-2-scripting/log-file-analyzer/sample-access.log \
  --top 3 \
  --output problem-2-scripting/log-file-analyzer/report.txt
```

## Technologies Used

- Python 3
- Linux / WSL Ubuntu
- Linux `/proc` filesystem
- Regular expressions
- Python `Counter`
- JSON configuration
- Python logging
- Python standard library

## Testing

The System Health Monitor was executed to verify CPU, memory, disk, and process-count reporting.

The Web Server Log Analyzer was tested using the included sample access log containing 12 valid requests.

The generated report showed:

- 9 HTTP 200 responses.
- 2 HTTP 404 responses.
- 1 HTTP 500 response.
- 0 skipped non-empty malformed lines.

## Limitations

- The System Health Monitor performs one monitoring snapshot per execution, not continuous monitoring.
- The System Health Monitor depends on Linux `/proc` interfaces.
- The Log Analyzer supports the common Apache/Nginx access-log structure implemented by its parser.
- Custom log formats may require parser modifications.
- The included access log is sample test data, not production traffic.
