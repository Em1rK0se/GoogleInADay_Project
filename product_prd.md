# Product Requirement Document (PRD): Advanced Search Engine Architecture

## 1. Project Goal
The primary objective is to architect and implement a high-performance, persistent web crawler and a real-time search engine from the ground up. The system must demonstrate advanced capabilities in recursive web navigation, dynamic indexing, and the exposure of data through a RESTful API. A critical focus is placed on the transition from simple keyword matching to relevance-based ranking using lexical frequency and hierarchical depth.

## 2. Technical Constraints & Frameworks
* **Native Implementation Architecture:** To ensure deep architectural control, core components such as networking and parsing must rely on Python’s standard library (urllib.request, re). 
* **Web Service Integration:** The system is mandated to use the Flask framework to expose internal data structures as a standardized web service on Port 3600.
* **Lexical Analysis:** The engine must move beyond binary presence/absence checks, utilizing the collections.Counter module for precise token frequency calculation.
* **Environment:** The entire ecosystem—including the crawler, the Flask API, and the persistent JSON storage—is designed for optimized execution on localhost.

## 3. Component Specifications

### A. High-Density Indexing Engine (Crawler)
The indexing layer serves as the data acquisition foundation with the following rigorous specifications:
* **Recursive Frequency Mapping:** The engine traverses web structures starting from a seed URL up to a maximum depth of k, simultaneously calculating word frequencies for every discovered page.
* **Inverted Index Quadruple Schema:** For every indexed token, the system maintains a structured record containing the Target URL, Origin URL, Depth, and Frequency.
* **Concurrency & Synchronization:** To facilitate simultaneous background indexing and foreground API querying, all shared resources (the inverted index and visited set) are protected by a threading.Lock (Mutex) mechanism.
* **Load Management:** The system implements back-pressure logic, including artificial latency (throttling), to manage CPU utilization and respect target server bandwidth.

### B. RESTful Search API & Ranking Layer
The searcher is no longer a CLI-bound tool but a structured web service:
* **Query Interface:** The engine accepts HTTP GET requests via a standardized /search endpoint, parsing string-based queries against the persistent inverted index.
* **Relevance Sorting Logic:** The system implements server-side sorting. When the sortBy=relevance parameter is invoked, results are ordered using a weighted formula: (Frequency * 10) + 1000 - (Depth * 5).
* **Data Interchange Format:** Results are delivered as a JSON object, providing transparency into the engine's hit count and result metadata (URL, Origin, Depth, Frequency).

### C. Architectural Resilience (Persistence)
To ensure system continuity and data integrity, a dedicated persistence layer is integrated:
* **Atomic State Serialization:** The engine periodically serializes the current global state (visited set and inverted index) into a local JSON-formatted database (p.data).
* **Session Restoration:** Upon initialization, the system automatically detects and restores the previous indexing state, allowing for seamless crawl resumption without data loss.

### D. System Observability
The architecture provides real-time insights into its internal operational health:
* **Telemetry Display:** Continuous monitoring of total processed URLs, the current depth of the crawl queue, and the active throttling status.
* **API Logging:** Real-time tracking of incoming HTTP requests and internal retrieval latency.

## 4. Success Criteria & Evaluation Metrics
The project is evaluated based on the following engineering pillars:
* **Functional Integration (40%):** Successful execution of recursive crawling coupled with a fully operational RESTful API.
* **Algorithmic Accuracy (40%):** The ability of the ranking algorithm to correctly prioritize content-dense pages and handle depth penalties as verified by manual calculations.
* **System Design & Stewardship (20%):** Demonstrated ability to manage concurrency, justify architectural trade-offs, and maintain a robust, scalable codebase.

Developed as the Final Engineering Specification for the "Google In A Day" Challenge.