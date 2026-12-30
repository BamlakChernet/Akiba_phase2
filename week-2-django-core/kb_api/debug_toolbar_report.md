# Django Debug Toolbar Report

| Measurement | Unoptimized | Optimized |
|---|---:|---:|
| Queries | 3001 | 2 |
| Execution Time | 1129.68 ms | 40.23 ms |

### Findings
- The unoptimized view had many repeated queries.
- The optimized view used `select_related()` and `prefetch_related()`.
- Query optimization reduced database queries and execution time.
- The N+1 problem was visible in the unoptimized view.

### Screenshots
- Unoptimized SQL panel
- Optimized SQL panel