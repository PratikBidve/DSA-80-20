# 🏋️ Gym

Production-grade backend engineering training ground — built to sharpen system design, algorithmic thinking, and infrastructure skills for high-scale MedTech SaaS environments.

---

## Rate Limiter Service

A **Sliding Window Log** rate limiter built with FastAPI, designed to demonstrate real-world API throttling patterns used in medical data platforms.

### Architecture

| Layer | Implementation | Design Rationale |
|---|---|---|
| **Algorithm** | Sliding Window Log | Eliminates burst-at-boundary vulnerability of fixed windows — tracks individual request timestamps |
| **Concurrency** | `asyncio.Lock` | Prevents race conditions on concurrent state mutations without multiprocessing overhead |
| **Time Source** | `time.monotonic()` | Immune to NTP drift and wall-clock adjustments; anchored to wall-clock at startup for human-readable resets |
| **Logging** | `logging` (structured) | Machine-parseable, level-filtered — replaces ad-hoc `print()` statements |
| **Storage** | In-memory `defaultdict` | Swappable to Redis/PostgreSQL for distributed deployments |

### Complexity

```
POST /check  → O(k)  per request, where k = requests in current window (bounded by max_requests)
POST /limits → O(1)  dict insertion
GET  /limits → O(1)  dict lookup
Space        → O(u × k)  where u = unique users, k = max requests per window
```

### Endpoints

| Method | Path | Description |
|---|---|---|
| `GET` | `/` | Service identity |
| `GET` | `/health` | Liveness probe for container orchestrators |
| `GET` | `/metrics` | Operational counters (checks, allows, denials, tracked users) |
| `POST` | `/limits` | Register a rate limit config for an endpoint |
| `GET` | `/limits/{endpoint}` | Retrieve rate limit config |
| `POST` | `/check` | Check if a request is allowed under the rate limit |

### Quick Start

```bash
# Install dependencies
pip install fastapi uvicorn pydantic

# Run the service
uvicorn main:app --reload --port 8000

# Configure a rate limit
curl -X POST http://localhost:8000/limits \
  -H "Content-Type: application/json" \
  -d '{"endpoint": "/api/scans", "max_requests": 10, "window_seconds": 60}'

# Check a request against the limit
curl -X POST http://localhost:8000/check \
  -H "Content-Type: application/json" \
  -d '{"user_id": "user_123", "endpoint": "/api/scans"}'

# Observe metrics
curl http://localhost:8000/metrics
```

### Example Response — `POST /check`

```json
{
  "allowed": true,
  "remaining": 9,
  "reset_at": "2026-06-06T13:15:00Z",
  "current_count": 1,
  "window_seconds": 60
}
```

---

## DSA Training Ground

12 curated problems across 4 core patterns — the 80/20 of what appears in backend engineering interviews. Each file includes real-world context, complexity analysis, progressive hints, and a complete test harness.

### Solve in your terminal, zero AI assist:

```bash
python3 dsa/pattern_1_sliding_window/p1_longest_substring.py
```

### Problem Map

#### Pattern 1 — Sliding Window & Two Pointers
> Data streams, real-time metrics, chunked telemetry — O(n) instead of O(n²)

| # | Problem | Difficulty | File |
|---|---|---|---|
| 1 | Longest Substring Without Repeating Characters | Medium | `dsa/pattern_1_sliding_window/p1_longest_substring.py` |
| 2 | Minimum Size Subarray Sum | Medium | `dsa/pattern_1_sliding_window/p2_min_subarray_sum.py` |
| 3 | Container With Most Water | Medium | `dsa/pattern_1_sliding_window/p3_container_most_water.py` |

#### Pattern 2 — Hashing & Frequency Tracking
> Caching, DB index lookups, deduplication, request identity validation — O(1) amortized

| # | Problem | Difficulty | File |
|---|---|---|---|
| 4 | Two Sum | Easy | `dsa/pattern_2_hashing/p4_two_sum.py` |
| 5 | Group Anagrams | Medium | `dsa/pattern_2_hashing/p5_group_anagrams.py` |
| 6 | Subarray Sum Equals K | Medium | `dsa/pattern_2_hashing/p6_subarray_sum_k.py` |

#### Pattern 3 — Heaps & Priority Queues
> Task scheduling, message broker routing, sliding-window rate limiters — min/max heap semantics

| # | Problem | Difficulty | File |
|---|---|---|---|
| 7 | Top K Frequent Elements | Medium | `dsa/pattern_3_heaps/p7_top_k_frequent.py` |
| 8 | Merge K Sorted Lists | Hard | `dsa/pattern_3_heaps/p8_merge_k_sorted.py` |
| 9 | Find Median from Data Stream | Hard | `dsa/pattern_3_heaps/p9_median_data_stream.py` |

#### Pattern 4 — BFS / DFS
> Agentic routing graphs, microservice dependency maps, relational validation hierarchies

| # | Problem | Difficulty | File |
|---|---|---|---|
| 10 | Number of Islands | Medium | `dsa/pattern_4_bfs_dfs/p10_number_of_islands.py` |
| 11 | Course Schedule | Medium | `dsa/pattern_4_bfs_dfs/p11_course_schedule.py` |
| 12 | Binary Tree Level Order Traversal | Medium | `dsa/pattern_4_bfs_dfs/p12_level_order_traversal.py` |

---

## Project Structure

```
.
├── main.py                          # Rate Limiter Service (FastAPI)
├── pyproject.toml
├── README.md
└── dsa/
    ├── pattern_1_sliding_window/    # 3 problems
    ├── pattern_2_hashing/           # 3 problems
    ├── pattern_3_heaps/             # 3 problems
    └── pattern_4_bfs_dfs/           # 3 problems
```

---

## Tech Stack

- **Python 3.11+**
- **FastAPI** — async web framework
- **Pydantic** — request/response validation
- **Uvicorn** — ASGI server

---

*Built by Prateek A. Bidve*
