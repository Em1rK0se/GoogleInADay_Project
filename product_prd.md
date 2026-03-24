# Product Requirement Document (PRD): Google in a Day

## 1. Project Goal
The objective is to architect and implement a fully functional web crawler and a real-time search engine from scratch. The system must demonstrate the ability to navigate complex web structures, index content dynamically, and provide search results concurrently without relying on high-level frameworks.

## 2. Technical Constraints (Strict)
* **Native Implementation Only:** To ensure a deep understanding of network protocols and data structures, the use of high-level scraping or crawling libraries (such as Scrapy, BeautifulSoup, or Selenium) is strictly prohibited.
* **Permitted Modules:** The project relies exclusively on Python’s standard library. Core modules used include `urllib.request` for networking, `threading` for concurrency, `re` for text parsing, and `json` for data persistence.
* **Environment:** The entire system, including data storage and indexing, is designed to run on `localhost`.

## 3. Component Breakdown

### A. Indexer (Web Crawler)
The indexer serves as the primary data acquisition layer with the following specifications:
* **Recursive Discovery:** Starting from a seed `origin_url`, the system traverses the web up to a maximum depth of `k`.
* **Uniqueness Enforcement:** A thread-safe "Visited" set is maintained to ensure the crawler never visits the same URL more than once, preventing infinite loops and redundant processing.
* **Back Pressure & Load Management:** To ensure system stability, the indexer implements back-pressure mechanisms. This includes artificial latency (throttling) and real-time monitoring of the crawl queue depth.
* **Thread-Safe Storage:** Since indexing and searching occur simultaneously, all shared data structures are protected by Mutexes (`threading.Lock`) to prevent data corruption and race conditions.

### B. Searcher (Query Engine)
The searcher provides a concurrent interface to query the gathered data:
* **Query Processing:** The engine accepts string-based user queries and parses them against a dynamically updated inverted index.
* **Result Format:** For every match, the system returns a triple in the format: `(relevant_url, origin_url, depth)`.
* **Live Search Capability:** The search engine is fully functional while the indexer is active, reflecting new results in real-time as they are discovered.
* **Ranking Heuristic:** A keyword-matching heuristic is used to identify and rank relevant content from the crawled dataset.

### C. System Visibility (CLI Dashboard)
A command-line interface provides a real-time "heartbeat" of the system's operational health:
* **Progress Tracking:** Real-time display of processed URLs versus currently queued links.
* **Operational Metrics:** Continuous updates on "Queue Depth" and "Back-pressure Status" (Throttling).

### D. Data Persistence & Recovery (Bonus Feature)
To ensure the system is resilient to interruptions, a persistence layer has been integrated:
* **State Serialization:** The system automatically serializes the current indexing state into a local JSON file.
* **Session Resumption:** The system is capable of being resumed after an interruption without starting the crawl from scratch, utilizing the saved state to restore the visited set and index.

## 4. Success Criteria & Evaluation
The project is evaluated based on three core pillars:
* **Functionality (40%):** Successful recursive crawling and the ability to perform concurrent searches.
* **Architectural Sensibility (40%):** Effective management of thread safety, resource allocation, and back-pressure logic.
* **AI Stewardship (20%):** The ability to justify design choices, maintain code clarity, and demonstrate effective oversight of the development process.