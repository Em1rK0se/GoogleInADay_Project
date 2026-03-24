# Google in a Day: Advanced Web Crawler & Search Engine

This project is a high-performance, functional web crawler and real-time search engine architecture developed using Python. It was designed as part of the AI Aided Computer Engineering course at Istanbul Technical University to demonstrate system design, concurrency management, and the integration of RESTful services into data retrieval systems.

## 1. Project Overview & Evolution
The core objective of this project was to transition from basic script execution to a structured System Architecture. The system has evolved through multiple engineering phases:
* Phase 1: Recursive Indexing and unique URL discovery.
* Phase 2: Implementation of a Persistence Layer for session continuity.
* Phase 3: Transition from binary indexing to Frequency-Based Lexical Analysis.
* Phase 4: Integration of a Flask-based RESTful API for remote querying and Relevance Ranking.

## 2. Technical Architecture & Implementation

### A. The Indexing Engine (Crawler)
The indexer serves as the data acquisition layer, built with a focus on resource efficiency and strict compliance:
* Recursive Discovery: Implements a depth-first traversal strategy starting from a seed URL up to a maximum depth of k.
* Native Parsing: Uses the urllib.request module for networking and regular expressions (re) for lexical analysis, avoiding high-level frameworks to ensure architectural control.
* Frequency Analysis: Integrates the collections.Counter module to calculate the precise occurrence of each token per page, enabling advanced ranking capabilities.

### B. Inverted Index & Persistence
To ensure reliability and high-speed retrieval, the architecture employs a structured storage model:
* Quadruple Format: The inverted index maps keywords to a comprehensive data structure containing (Target URL, Origin URL, Depth, Frequency).
* Atomic Persistence: A thread-safe JSON storage mechanism (p.data) preserves the indexing state. This ensures that the engine can restore its entire knowledge base across multiple sessions.
* Concurrency Control: A threading.Lock mechanism protects shared data structures, preventing race conditions during simultaneous crawling and API querying.

### C. RESTful API & Search Interface
The system has been transitioned from a CLI-based tool to a full-scale web service:
* Flask Integration: The search engine is exposed via a REST API on Port 3600.
* Relevance Ranking: The system supports server-side sorting. When the sortBy=relevance parameter is utilized, results are ranked in descending order based on keyword frequency and hierarchical depth.
* JSON Interfacing: Results are delivered in a structured JSON format, facilitating integration with modern web frontends or external analytical tools.

## 3. Ranking Logic & Relevance Scoring
The engine utilizes a weighted scoring formula to determine the priority of search results:
* Score Calculation: Score = (Frequency * 10) + 1000 (Exact Match Bonus) - (Depth * 5).
* Hierarchy Awareness: By applying a depth penalty, the system prioritizes root-level pages over deeply nested sub-directories when word densities are comparable.
* Verification: The ranking logic has been manually verified through a multi-step calculation process to ensure the API output aligns with theoretical Information Retrieval (IR) models.

## 4. System Operation

### A. Prerequisites
* Python 3.11 or higher.
* Flask library (pip install flask).

### B. Execution
1. Run the core engine to initiate the crawler and the API server:
   python crawler.py
2. The system will restore any existing local state from p.data and begin background indexing.

### C. Querying the API
Access the search interface through a web browser or API client using the following format:
http://localhost:3600/search?query=[keyword]&sortBy=relevance

## 5. Engineering Conclusion
This project demonstrates a complete end-to-end Information Retrieval pipeline. By integrating Task 3's Frequency Analysis into the Task 4 API Layer, the system satisfies all requirements for data persistence, indexed retrieval, and relevance-based ranking. It serves as a foundation for understanding semantic search and automated reasoning in modern search engine architectures.

Developed as part of the "Google In A Day" Engineering Challenge.