\# System Health Monitor

\## Objective

Monitor Linux system health using Python and alert when configured

resource thresholds are exceeded.



\## Metrics monitored

\- CPU utilization using `/proc/stat`

\- Memory utilization using `/proc/meminfo`

\- Disk utilization using Python `shutil`

\- Running process count using `/proc`



\## Requirements

\- Linux or WSL Ubuntu

\- Python 3

\- Python standard library only



\## Configuration

Thresholds are configured in `config.json`.



Default thresholds:

\- CPU: 80%

\- Memory: 80%

\- Disk: 80%

\- Running processes: 300



\## Execution

Run from this directory:



```bash

python3 health\_monitor.py

```



Use a custom configuration:



```bash

python3 health\_monitor.py --config config.json

```



\## Logging

The script prints monitoring results to the console

and records them in `health\_monitor.log`.



\## Implementation

The script reads Linux system information from `/proc`,

calculates resource utilization, compares metrics against

configurable thresholds, and logs warnings when limits

are exceeded.



