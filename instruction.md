A teammate left an Apache-style access log on this machine at /app/access.log and asked for a quick traffic summary before our review meeting. Please work through the log and hand back a compact report.

Write the report as a single JSON object to the absolute path /app/report.json. The object must use exactly these three keys:

- "total_requests" (integer): the number of request lines in the log. Ignore any blank lines.
- "unique_ips" (integer): the number of distinct client IP addresses. The client IP is the first whitespace-separated field on each line.
- "top_path" (string): the request path that appears in the greatest number of requests. The request path is the URL path taken from the quoted HTTP request line (for example, in "GET /index.html HTTP/1.1" the path is /index.html).

Success criteria:

1. A single valid JSON object exists at /app/report.json and contains exactly the keys total_requests, unique_ips, and top_path.
2. total_requests equals the number of non-blank request lines in /app/access.log.
3. unique_ips equals the number of distinct client IP addresses in /app/access.log.
4. top_path equals the request path that occurs in the greatest number of requests.
