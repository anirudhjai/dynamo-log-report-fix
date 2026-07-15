There's an access log at /app/access.log; parse it and write a summary report.

1. Write a JSON file to /app/report.json
2. total_requests is an integer equal to the number of non-blank lines in the log, each line being one request.
3. unique_ips is an integer equal to the number of distinct IP addresses across lines.
4. top_path is a string equal to the most frequently requested path.