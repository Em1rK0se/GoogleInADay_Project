# Google in a Day: Advanced Web Crawler & Search Engine

[cite_start]This project is a high-performance, functional web crawler and real-time search engine developed from scratch using **native Python functionality**[cite: 1, 68]. [cite_start]It was designed as part of the **AI Aided Computer Engineering** course at Istanbul Technical University to demonstrate architectural sensibility, concurrency management, and "Human-in-the-Loop" verification[cite: 45, 70, 72].

## 1. Project Overview & Philosophy
[cite_start]The core objective of this project was to transition from standard "coding" to **System Architecture**, steering AI agents to build complex, concurrent software[cite: 70]. The system performs two primary, simultaneous operations:
* [cite_start]**Recursive Indexing:** Discovering web content up to a specified depth $k$[cite: 4, 76].
* [cite_start]**Concurrent Searching:** Providing an interface to query the gathered data while the indexer is actively running[cite: 11, 88].

## 2. Technical Architecture & Implementation

### A. The Indexer (Web Crawler)
The indexer serves as the data acquisition layer, built with a focus on resource efficiency and compliance:
* [cite_start]**Recursive Discovery:** Implements a depth-first traversal strategy starting from a seed `origin_url` up to a maximum depth of $k$[cite: 5, 76].
* [cite_start]**Uniqueness Enforcement:** Utilizes a thread-safe `visited_urls` set to ensure no page is processed more than once, preventing infinite loops and redundant work[cite: 4, 78].
* [cite_start]**Native Fetching & Parsing:** Strictly uses the `urllib.request` module for networking and `re` (Regular Expressions) for lexical analysis, adhering to the constraint of avoiding high-level frameworks like Scrapy or BeautifulSoup[cite: 3, 82].

### B. Concurrency & Thread Safety
To handle simultaneous read/write operations, the architecture employs advanced concurrency patterns:
* [cite_start]**Background Indexing:** The crawler operates on a dedicated `threading.Thread`, allowing the search interface to remain interactive[cite: 88, 90].
* [cite_start]**Mutual Exclusion (Mutex):** A `threading.Lock` protects shared data structures (the inverted index and visited set), preventing race conditions and ensuring data integrity during live indexing[cite: 90, 116].

### C. Load Management (Back Pressure)
The system is designed to be a "good citizen" of the internet through integrated back-pressure mechanisms:
* [cite_start]**Adaptive Throttling:** Implements artificial latency via `time.sleep()` to manage CPU load and respect target server bandwidth[cite: 7, 80, 116].
* [cite_start]**Real-time Observability:** The system monitors and displays "Throttling Status" and "Queue Depth" to provide transparency into the internal load management logic[cite: 16, 110].

### D. Session Persistence (Bonus Feature)
To ensure reliability during long-running crawls, a persistence layer has been integrated:
* **State Serialization:** The current state of the `word_index` and `visited_urls` is periodically serialized into a `crawl_data.json` file using the native `json` module.
* [cite_start]**Automatic Recovery:** Upon startup, the engine detects existing local data and resumes the crawl, satisfying the requirement for the system to be resilient to interruptions[cite: 17, 112].

### E. Search Engine & Relevancy
* [cite_start]**Search Triple Format:** Results are returned exactly as specified: `(relevant_url, origin_url, depth)`[cite: 9, 86].
* [cite_start]**Keyword Heuristic:** The searcher matches queries against an inverted index constructed during the crawl, ensuring real-time data availability[cite: 11, 92].

## 3. System Visibility (CLI Dashboard)
The command-line interface acts as a real-time monitoring dashboard, fulfilling visibility requirements:
* [cite_start]**Processed Count:** Total unique pages successfully indexed[cite: 16, 108].
* [cite_start]**Queue Depth:** Live count of discovered links currently awaiting processing[cite: 16, 109].
* [cite_start]**Back Pressure Status:** A visual indicator of whether the system is currently active or being throttled to manage load[cite: 110].

## 4. How to Run
1.  **Requirement:** Ensure Python 3.x is installed on your local machine.
2.  **Execution:** Run the core script:
    ```bash
    python crawler.py
    ```
3.  **Interaction:** Use the CLI to enter search queries. Type `exit` to trigger a secure shutdown and persist the current indexing state.