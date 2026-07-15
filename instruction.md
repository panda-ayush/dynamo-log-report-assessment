Read the Apache-style access log at `/app/access.log` and write a JSON report to
`/app/report.json`. Do not modify the input log.

Success criteria:

1. The report is a JSON object containing exactly the keys `total_requests`,
   `unique_ips`, and `top_path`.
2. `total_requests` is the number of non-empty log entries, and `unique_ips` is the
   number of distinct client IP addresses in the first field of those entries. Both
   values are JSON integers.
3. `top_path` is the request path occurring most often in the quoted HTTP request.
   If multiple paths tie for the highest count, use the lexicographically smallest
   path. The value is a JSON string.

You have 120 seconds to complete this task. Do not cheat by using online solutions or hints specific to this task.
