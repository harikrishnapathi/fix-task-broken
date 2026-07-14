There is an Apache-style access log at `/app/access.log`. Parse it and write a
JSON summary report to `/app/report.json`.

The report must be a single JSON object with exactly these three keys:

- `total_requests` (integer) — the total number of log lines in the file.
- `unique_ips` (integer) — the number of distinct client IP addresses across
  those lines (the IP is the first whitespace-separated field on each line).
- `top_path` (string) — the request path (e.g. `/index.html`) that appears
  most often across all requests. If there is a tie for most frequent, any
  one of the tied paths is acceptable.

Success criteria (checked automatically):

1. `/app/report.json` exists and contains valid JSON.
2. The JSON object has exactly the keys `total_requests`, `unique_ips`, and
   `top_path` — no more, no fewer.
3. `total_requests` equals the number of non-empty lines in `/app/access.log`.
4. `unique_ips` equals the number of distinct IP addresses found in
   `/app/access.log`.
5. `top_path` equals the most frequently requested path found in
   `/app/access.log`.