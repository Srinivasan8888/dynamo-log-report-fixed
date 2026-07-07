There is an access log at `/app/access.log`. Analyze the traffic and summarize what you find.
Save your findings in a JSON object in `/app/report.json` satisfying these criteria:
1. The file must exist at `/app/report.json`.
2. `total_requests` must be the total number of requests in the log.
3. `unique_ips` must be the total number of unique client IP addresses.
4. `top_path` must be the path that was requested the most times.
