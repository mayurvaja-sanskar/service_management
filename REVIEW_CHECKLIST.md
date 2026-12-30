# T26 Security and Performance Review: service_management

| Check | Result |
|---|---|
| No N+1 queries in background job | Fixed: batch fetch with get_all |
| Closed requests excluded from SLA alerts | Fixed |
| Permission check in whitelisted methods | Fixed: get_status no longer allows guests |
| Field-level permissions in get_request | Fixed |
| IDOR | Fixed for get_status |
| XSS | Completion note is escaped |
| Indexes | Added on customer, status, sla_date |
| Parameterized SQL | No raw SQL found in app code (scratch excluded) |
| Caching | Request count cached in Redis for 60s |
| bulk_insert | Not used: it would skip Notification Log hooks |
| print() | Only in scratch practice file |
| Open point | Request count ignores per-user restrictions |
