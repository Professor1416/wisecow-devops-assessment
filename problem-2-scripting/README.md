\# Problem 2 – Python Scripting

\## Overview

This section contains two Python-based automation tasks implemented using the Python standard library.



The objectives were selected to demonstrate practical Linux system administration, monitoring, log analysis, and troubleshooting skills.



\## Objective 1: System Health Monitor

\*\*Location:\*\* `system-health-monitor/`



Monitors Linux system resources and checks them against configurable thresholds.



Metrics monitored:

\- CPU utilization using `/proc/stat`

\- Memory utilization using `/proc/meminfo`

\- Disk utilization using `shutil.disk\_usage()`

\- Running process count using `/proc`



Features:

\- Configurable thresholds through `config.json`

\- Console monitoring output

\- File-based logging

\- Warnings when configured thresholds are exceeded



Execution:



```bash

python3 system-health-monitor/health\_monitor.py \\

&#x20; --config system-health-monitor/config.json

```



\## Objective 2: Web Server Log Analyzer

\*\*Location:\*\* `log-file-analyzer/`



Analyzes Apache/Nginx-style access logs to identify request patterns and HTTP errors.



Features:

\- Counts valid HTTP requests

\- Identifies HTTP 404 errors

\- Displays the most requested pages

\- Identifies IP addresses generating the most requests

\- Shows HTTP status-code distribution

\- Tracks malformed log entries

\- Generates and saves a text report



Execution:



```bash

python3 log-file-analyzer/log\_analyzer.py \\

&#x20; --log log-file-analyzer/sample-access.log

```



Generate a report:



```bash

python3 log-file-analyzer/log\_analyzer.py \\

&#x20; --log log-file-analyzer/sample-access.log \\

&#x20; --top 3 \\

&#x20; --output log-file-analyzer/report.txt

```



\## Technologies Used

\- Python 3

\- Linux / WSL Ubuntu

\- Linux `/proc` filesystem

\- Regular expressions

\- Python `Counter`

\- JSON configuration

\- Python logging

\- Standard library modules



\## Testing

Both scripts were executed and tested in WSL Ubuntu using Python 3.14.4.



The System Health Monitor successfully collected system metrics and generated a log file.



The Web Server Log Analyzer successfully processed the supplied sample access log and generated the expected request statistics.



\## Limitations

\- The System Health Monitor performs a single monitoring snapshot per execution; it is not a continuous monitoring daemon.

\- The Log Analyzer supports a common Apache/Nginx access-log structure. Other log formats may require parser changes.

\- The supplied access log is test data, not production server traffic.



