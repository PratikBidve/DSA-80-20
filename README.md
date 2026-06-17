<div align="center">
  <h1>🏋️ DSA-80-20 Gym</h1>
  <p><i>Production-grade backend engineering training ground — built to sharpen system design, algorithmic thinking, and infrastructure skills for high-scale environments.</i></p>

  [![Python](https://img.shields.io/badge/Python-3.11+-blue.svg?style=flat-square&logo=python&logoColor=white)](https://www.python.org/)
  [![FastAPI](https://img.shields.io/badge/FastAPI-005571?style=flat-square&logo=fastapi)](https://fastapi.tiangolo.com/)
  [![License](https://img.shields.io/badge/License-MIT-green.svg?style=flat-square)](#)

</div>

---

## 📑 Table of Contents

- [🧠 DSA Training Ground](#-dsa-training-ground)
  - [Problem Map](#problem-map)
- [🛡️ Rate Limiter Service](#️-rate-limiter-service)
  - [Architecture & Design](#architecture--design)
  - [API Endpoints](#api-endpoints)
  - [Quick Start](#quick-start)
- [📂 Project Structure](#-project-structure)
- [🛠️ Tech Stack](#️-tech-stack)

---

## 🧠 DSA Training Ground

12 curated problems across 4 core patterns — **the 80/20 of what appears in backend engineering interviews**. Each file includes real-world context, complexity analysis, progressive hints, and a complete test harness.

> **💡 Pro Tip:** Solve in your terminal with zero AI assist!
> ```bash
> python3 dsa/pattern_1_sliding_window/p1_longest_substring.py
> ```

### Problem Map

<details open>
<summary><b>Pattern 1: Sliding Window & Two Pointers</b></summary>

*Data streams, real-time metrics, chunked telemetry — `O(n)` instead of `O(n²)`*

| # | Problem | Difficulty | Source File |
|---|---|:---:|---|
| 1 | Longest Substring Without Repeating Characters | 🟡 Medium | [`p1_longest_substring.py`](dsa/pattern_1_sliding_window/p1_longest_substring.py) |
| 2 | Minimum Size Subarray Sum | 🟡 Medium | [`p2_min_subarray_sum.py`](dsa/pattern_1_sliding_window/p2_min_subarray_sum.py) |
| 3 | Container With Most Water | 🟡 Medium | [`p3_container_most_water.py`](dsa/pattern_1_sliding_window/p3_container_most_water.py) |
</details>

<details open>
<summary><b>Pattern 2: Hashing & Frequency Tracking</b></summary>

*Caching, DB index lookups, deduplication, request identity validation — `O(1)` amortized*

| # | Problem | Difficulty | Source File |
|---|---|:---:|---|
| 4 | Two Sum | 🟢 Easy | [`p4_two_sum.py`](dsa/pattern_2_hashing/p4_two_sum.py) |
| 5 | Group Anagrams | 🟡 Medium | [`p5_group_anagrams.py`](dsa/pattern_2_hashing/p5_group_anagrams.py) |
| 6 | Subarray Sum Equals K | 🟡 Medium | [`p6_subarray_sum_k.py`](dsa/pattern_2_hashing/p6_subarray_sum_k.py) |
</details>

<details open>
<summary><b>Pattern 3: Heaps & Priority Queues</b></summary>

*Task scheduling, message broker routing, sliding-window rate limiters — min/max heap semantics*

| # | Problem | Difficulty | Source File |
|---|---|:---:|---|
| 7 | Top K Frequent Elements | 🟡 Medium | [`p7_top_k_frequent.py`](dsa/pattern_3_heaps/p7_top_k_frequent.py) |
| 8 | Merge K Sorted Lists | 🔴 Hard | [`p8_merge_k_sorted.py`](dsa/pattern_3_heaps/p8_merge_k_sorted.py) |
| 9 | Find Median from Data Stream | 🔴 Hard | [`p9_median_data_stream.py`](dsa/pattern_3_heaps/p9_median_data_stream.py) |
</details>

<details open>
<summary><b>Pattern 4: BFS / DFS</b></summary>

*Agentic routing graphs, microservice dependency maps, relational validation hierarchies*

| # | Problem | Difficulty | Source File |
|---|---|:---:|---|
| 10 | Number of Islands | 🟡 Medium | [`p10_number_of_islands.py`](dsa/pattern_4_bfs_dfs/p10_number_of_islands.py) |
| 11 | Course Schedule | 🟡 Medium | [`p11_course_schedule.py`](dsa/pattern_4_bfs_dfs/p11_course_schedule.py) |
| 12 | Binary Tree Level Order Traversal | 🟡 Medium | [`p12_level_order_traversal.py`](dsa/pattern_4_bfs_dfs/p12_level_order_traversal.py) |
</details>

---

## 🛡️ Rate Limiter Service

A **Sliding Window Log** rate limiter built with FastAPI, designed to demonstrate real-world API throttling patterns used in medical data platforms.

### Architecture & Design

| Layer | Implementation | Design Rationale |
|---|---|---|
| ⚙️ **Algorithm** | Sliding Window Log | Eliminates burst-at-boundary vulnerability of fixed windows — tracks individual request timestamps. |
| 🔄 **Concurrency**| `asyncio.Lock` | Prevents race conditions on concurrent state mutations without multiprocessing overhead. |
| ⏱️ **Time Source**| `time.monotonic()` | Immune to NTP drift and wall-clock adjustments; anchored to wall-clock at startup for human-readable resets. |
| 📝 **Logging** | Structured `logging` | Machine-parseable, level-filtered — replaces ad-hoc `print()` statements. |
| 🗄️ **Storage** | In-memory `defaultdict`| Swappable to Redis/PostgreSQL for distributed deployments. |

#### Complexity Profile

```yaml
POST /check  : O(k) per request (k = requests in current window, bounded by max_requests)
POST /limits : O(1) dict insertion
GET  /limits : O(1) dict lookup
Space        : O(u × k) (u = unique users, k = max requests per window)
```

### API Endpoints

| Method | Path | Description |
|:---:|---|---|
| `GET` | `/` | Service identity |
| `GET` | `/health` | Liveness probe for container orchestrators |
| `GET` | `/metrics` | Operational counters (checks, allows, denials, tracked users) |
| `POST` | `/limits` | Register a rate limit config for an endpoint |
| `GET` | `/limits/{endpoint}` | Retrieve rate limit config |
| `POST` | `/check` | Check if a request is allowed under the rate limit |

### Quick Start

```bash
# 1. Install dependencies
pip install fastapi uvicorn pydantic

# 2. Run the service
uvicorn main:app --reload --port 8000

# 3. Configure a rate limit
curl -X POST http://localhost:8000/limits \
  -H "Content-Type: application/json" \
  -d '{"endpoint": "/api/scans", "max_requests": 10, "window_seconds": 60}'

# 4. Check a request against the limit
curl -X POST http://localhost:8000/check \
  -H "Content-Type: application/json" \
  -d '{"user_id": "user_123", "endpoint": "/api/scans"}'
```

**Example Response (`POST /check`)**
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

## 📂 Project Structure

```text
.
├── main.py                          # Rate Limiter Service (FastAPI)
├── pyproject.toml                   # Project metadata & dependencies
├── README.md                        # Documentation
└── dsa/                             # DSA Training Ground
    ├── pattern_1_sliding_window/    # 3 problems
    ├── pattern_2_hashing/           # 3 problems
    ├── pattern_3_heaps/             # 3 problems
    ├── pattern_4_bfs_dfs/           # 3 problems
    └── solutions/                   # Reference solutions
```

---

## 🛠️ Tech Stack

- **[Python 3.11+](https://www.python.org/)** — Core language
- **[FastAPI](https://fastapi.tiangolo.com/)** — Async web framework
- **[Pydantic](https://docs.pydantic.dev/)** — Request/response validation
- **[Uvicorn](https://www.uvicorn.org/)** — ASGI server

---

<div align="center">
  <i>Built with 💡 by Prateek A. Bidve</i>
</div>
