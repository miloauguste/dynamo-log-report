The file `/app/access.log` contains an Apache-style access log. Parse it and
write a JSON report to `/app/report.json` with these keys:

- `total_requests`: total number of log lines (integer)
- `unique_ips`: number of distinct client IP addresses (integer)
- `top_path`: the most frequently requested URL path (string)

Skip blank lines. Extract the request path from the HTTP method line
(e.g., `"GET /index.html HTTP/1.1"` → `/index.html`).

The report must meet these criteria:

1. `/app/report.json` exists, is valid JSON, and contains the three keys
   `total_requests`, `unique_ips`, and `top_path`.
2. `total_requests` is 6 (one per non-blank log line).
3. `unique_ips` is 3 (the distinct client addresses are 192.168.0.1,
   192.168.0.2, and 10.0.0.5).
4. `top_path` is `"/index.html"` (it appears 3 times; the next most
   frequent path, `/about.html`, appears twice).
