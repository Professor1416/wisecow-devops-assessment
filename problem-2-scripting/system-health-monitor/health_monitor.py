
#!/usr/bin/env python3

"""
System Health Monitor
Monitors CPU, memory, disk usage and running processes on Linux.
Uses Python standard library only.
"""

import argparse
import json
import logging
import os
import shutil
import time
from pathlib import Path


def load_config(config_path):
    """Load monitoring thresholds from JSON configuration."""
    with open(config_path, "r", encoding="utf-8") as file:
        return json.load(file)


def setup_logging(log_file):
    """Configure console and file logging."""
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(message)s",
        handlers=[
            logging.StreamHandler(),
            logging.FileHandler(log_file)
        ]
    )


def get_cpu_usage(interval):
    """Calculate CPU usage using Linux /proc/stat."""
    def read_cpu_times():
        with open("/proc/stat", "r", encoding="utf-8") as file:
            values = list(map(int, file.readline().split()[1:]))

        idle = values[3] + (values[4] if len(values) > 4 else 0)
        total = sum(values)
        return idle, total

    idle_before, total_before = read_cpu_times()
    time.sleep(interval)
    idle_after, total_after = read_cpu_times()

    total_delta = total_after - total_before
    idle_delta = idle_after - idle_before

    if total_delta <= 0:
        return 0.0

    usage = 100 * (1 - idle_delta / total_delta)
    return round(max(0.0, min(100.0, usage)), 2)


def get_memory_usage():
    """Calculate memory utilization using /proc/meminfo."""
    memory_info = {}

    with open("/proc/meminfo", "r", encoding="utf-8") as file:
        for line in file:
            key, value = line.split(":", 1)
            memory_info[key] = int(value.strip().split()[0])

    total = memory_info["MemTotal"]
    available = memory_info["MemAvailable"]

    if total == 0:
        return 0.0

    used = total - available
    return round((used / total) * 100, 2)


def get_disk_usage(path):
    """Return disk usage percentage for the configured path."""
    usage = shutil.disk_usage(path)
    return round((usage.used / usage.total) * 100, 2)


def get_process_count():
    """Count visible Linux processes through /proc."""
    return sum(
        1 for entry in Path("/proc").iterdir()
        if entry.name.isdigit()
    )


def check_threshold(metric, value, threshold):
    """Log a warning when a metric exceeds its configured threshold."""
    if value > threshold:
        logging.warning(
            "%s is above threshold: %.2f (threshold: %s)",
            metric, value, threshold
        )
    else:
        logging.info(
            "%s is normal: %.2f (threshold: %s)",
            metric, value, threshold
        )


def main():
    parser = argparse.ArgumentParser(
        description="Linux System Health Monitoring Script"
    )

    parser.add_argument(
        "--config",
        default="config.json",
        help="Path to JSON configuration file"
    )

    args = parser.parse_args()

    config = load_config(args.config)
    thresholds = config["thresholds"]

    log_file = Path(args.config).resolve().parent / config.get(
    "log_file", "health_monitor.log"
	)
    setup_logging(log_file)

    disk_path = config.get("disk_path", "/")
    interval = config.get("cpu_sample_interval", 1)

    logging.info("Starting System Health Monitor")

    try:
        cpu = get_cpu_usage(interval)
        memory = get_memory_usage()
        disk = get_disk_usage(disk_path)
        processes = get_process_count()

        logging.info("========== SYSTEM HEALTH REPORT ==========")

        check_threshold(
            "CPU usage (%)",
            cpu,
            thresholds["cpu_percent"]
        )

        check_threshold(
            "Memory usage (%)",
            memory,
            thresholds["memory_percent"]
        )

        check_threshold(
            "Disk usage (%)",
            disk,
            thresholds["disk_percent"]
        )

        check_threshold(
            "Running processes",
            processes,
            thresholds["process_count"]
        )

        logging.info("System health check completed.")

    except (OSError, KeyError, ValueError, ZeroDivisionError) as error:
        logging.exception("Monitoring failed: %s", error)
        raise SystemExit(1)


if __name__ == "__main__":
    main()
