
#!/usr/bin/env python3

"""
Web Server Log Analyzer

Analyzes Apache/Nginx access logs and reports:
- Total valid requests
- HTTP 404 errors
- Most requested pages
- IP addresses with the most requests
- HTTP status-code distribution
- Malformed log entries

Uses Python standard library only.
"""

import argparse
import re
from collections import Counter
from pathlib import Path
from urllib.parse import urlsplit


# Common Apache/Nginx access log format
LOG_PATTERN = re.compile(
    r'^(?P<ip>\S+)\s+\S+\s+\S+\s+'
    r'\[(?P<timestamp>[^\]]+)\]\s+'
    r'"(?P<request>[^"]*)"\s+'
    r'(?P<status>\d{3})\s+'
    r'(?P<size>\S+)'
)


def parse_log_line(line):
    """Extract request information from one access log line."""

    match = LOG_PATTERN.match(line)

    if not match:
        return None

    data = match.groupdict()
    request_parts = data["request"].split()

    if len(request_parts) < 2:
        return None

    method = request_parts[0]
    requested_url = request_parts[1]

    # Remove query parameters when grouping requested pages.
    path = urlsplit(requested_url).path or "/"

    return {
        "ip": data["ip"],
        "method": method,
        "path": path,
        "status": int(data["status"])
    }


def analyze_log(log_path):
    """Read the log file and calculate request statistics."""

    total_requests = 0
    skipped_lines = 0

    ip_counter = Counter()
    page_counter = Counter()
    status_counter = Counter()
    error_404_counter = Counter()

    with open(
        log_path,
        "r",
        encoding="utf-8",
        errors="replace"
    ) as file:

        for line in file:

            # Ignore empty or whitespace-only lines.
            if not line.strip():
                continue

            record = parse_log_line(line)

            # Count only genuinely malformed entries.
            if record is None:
                skipped_lines += 1
                continue

            total_requests += 1

            ip_counter[record["ip"]] += 1
            page_counter[record["path"]] += 1
            status_counter[record["status"]] += 1

            if record["status"] == 404:
                error_404_counter[record["path"]] += 1

    return {
        "total_requests": total_requests,
        "skipped_lines": skipped_lines,
        "ip_counter": ip_counter,
        "page_counter": page_counter,
        "status_counter": status_counter,
        "error_404_counter": error_404_counter
    }


def generate_report(results, top_n):
    """Generate a readable text report."""

    lines = []

    lines.append("=" * 55)
    lines.append("           WEB SERVER LOG ANALYSIS REPORT")
    lines.append("=" * 55)

    lines.append(
        f"Total valid requests : {results['total_requests']}"
    )

    lines.append(
        f"Skipped log lines    : {results['skipped_lines']}"
    )

    lines.append(
        f"Total 404 responses  : "
        f"{results['status_counter'].get(404, 0)}"
    )

    # HTTP status-code distribution
    lines.append("\nHTTP STATUS CODE DISTRIBUTION")
    lines.append("-" * 40)

    if results["status_counter"]:
        for status, count in sorted(
            results["status_counter"].items()
        ):
            lines.append(f"HTTP {status}: {count}")
    else:
        lines.append("No valid HTTP status codes found.")

    # Most requested pages
    lines.append(f"\nTOP {top_n} REQUESTED PAGES")
    lines.append("-" * 40)

    if results["page_counter"]:
        for page, count in results["page_counter"].most_common(top_n):
            lines.append(f"{page}: {count}")
    else:
        lines.append("No valid page requests found.")

    # Top client IP addresses
    lines.append(f"\nTOP {top_n} IP ADDRESSES")
    lines.append("-" * 40)

    if results["ip_counter"]:
        for ip, count in results["ip_counter"].most_common(top_n):
            lines.append(f"{ip}: {count}")
    else:
        lines.append("No valid IP addresses found.")

    # HTTP 404 error pages
    lines.append("\n404 ERROR REQUESTED PAGES")
    lines.append("-" * 40)

    if results["error_404_counter"]:
        for page, count in results["error_404_counter"].most_common():
            lines.append(f"{page}: {count}")
    else:
        lines.append("No HTTP 404 errors found.")

    lines.append("\n" + "=" * 55)
    lines.append("Analysis completed.")
    lines.append("=" * 55)

    return "\n".join(lines)


def main():

    parser = argparse.ArgumentParser(
        description="Analyze Apache/Nginx access logs."
    )

    parser.add_argument(
        "--log",
        required=True,
        help="Path to the web server access log"
    )

    parser.add_argument(
        "--top",
        type=int,
        default=5,
        help="Number of top pages and IPs to display"
    )

    parser.add_argument(
        "--output",
        help="Optional path to save the analysis report"
    )

    args = parser.parse_args()

    log_path = Path(args.log)

    if not log_path.is_file():
        parser.error(f"Log file not found: {log_path}")

    if args.top < 1:
        parser.error("--top must be at least 1")

    # Analyze the access log.
    results = analyze_log(log_path)

    # Generate the report.
    report = generate_report(results, args.top)

    # Display the report.
    print(report)

    # Save the report if output path is provided.
    if args.output:

        output_path = Path(args.output)

        output_path.parent.mkdir(
            parents=True,
            exist_ok=True
        )

        output_path.write_text(
            report + "\n",
            encoding="utf-8"
        )

        print(f"\nReport saved to: {output_path}")


if __name__ == "__main__":
    main()
