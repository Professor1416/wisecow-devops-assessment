\# Web Server Log Analyzer

\## Objective

Analyze Apache/Nginx access logs to identify HTTP errors,

popular pages, and IP addresses generating the most requests.



\## Features

\- Count total valid HTTP requests.

\- Identify HTTP 404 responses.

\- Display the most requested pages.

\- Identify IP addresses with the most requests.

\- Show HTTP status-code distribution.

\- Count malformed or unsupported log entries.

\- Optionally save the report to a text file.



\## Requirements

\- Python 3

\- Linux, WSL Ubuntu, or Windows

\- Python standard library only



\## Run the analyzer

```bash

python3 log\_analyzer.py --log sample-access.log

```



Display the top 3 results:



```bash

python3 log\_analyzer.py --log sample-access.log --top 3

```



Save the report:



```bash

python3 log\_analyzer.py --log sample-access.log --top 5 --output report.txt

```



\## Log format

The parser supports the common Apache/Nginx Combined Access Log

structure containing client IP, timestamp, request, HTTP status,

and response size.



\## Implementation

The script uses regular expressions to parse access log entries

and Python Counter objects to calculate request statistics.



