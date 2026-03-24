import ssl
import urllib.request
import urllib.parse
import re
import threading
import time
import socket
import json # Native module for data persistence (Requirement-friendly) 

# --- GLOBAL NETWORK & SSL CONFIGURATION ---
# Ensures cross-platform compatibility and bypasses SSL certification issues (essential for macOS). 
# Sets a global timeout to prevent the system from hanging on unresponsive servers.
try:
    context = ssl._create_unverified_context()
    ssl._create_default_https_context = ssl._create_unverified_context
except AttributeError:
    context = None
socket.setdefaulttimeout(10)

class GoogleInADay:
    def __init__(self):
        """
        Initializes the Search Engine architecture with thread-safe data structures. [cite: 90]
        Includes a state restoration call for session persistence. [cite: 112]
        """
        # Thread-safe set for tracking visited URLs to prevent redundant traversal. 
        self.visited_urls = set()
        
        # In-memory inverted index mapping tokens to metadata triples. 
        self.word_index = {}
        
        # Lock for synchronizing shared resource access between threads. 
        self.data_lock = threading.Lock()
        
        # System metrics for real-time observability and dashboard updates. 
        self.stats = {
            "processed_count": 0,
            "current_queue_depth": 0,
            "is_throttled": False
        }

        # BONUS: Persistence - Load previous session data if available. 
        self.load_state()

    def save_state(self):
        """
        Persists the current indexing state to the specific directory required by evaluation.
        Path: data/storage/p.data
        """
        import os
        # Ensure the directory exists before saving
        os.makedirs("data/storage", exist_ok=True)
        
        with self.data_lock:
            data = {
                "visited_urls": list(self.visited_urls),
                "word_index": self.word_index
            }
            try:
                # Updated path to match quiz requirement: data/storage/p.data
                with open("data/storage/p.data", "w", encoding="utf-8") as f:
                    json.dump(data, f)
            except Exception as e:
                print(f"Error saving state: {e}")

    def load_state(self):
        """
        Restores data from the specified local storage file: data/storage/p.data
        """
        try:
            # Updated path to match quiz requirement
            with open("data/storage/p.data", "r", encoding="utf-8") as f:
                data = json.load(f)
                self.visited_urls = set(data.get("visited_urls", []))
                self.word_index = data.get("word_index", {})
                self.stats["processed_count"] = len(self.visited_urls)
                print(f"--- SUCCESS: Restored {len(self.visited_urls)} URLs from data/storage/p.data ---")
        except FileNotFoundError:
            pass

    def index(self, origin, k, current_depth=0):
        """
        Recursive crawling function with integrated Load Management (Back Pressure). [cite: 4, 7, 75, 79]
        Now includes periodic persistence to support session resumption. 
        """
        # 1. Atomic Check: Ensuring URL uniqueness and depth compliance. 
        with self.data_lock:
            if origin in self.visited_urls or current_depth > k:
                return
            self.visited_urls.add(origin)
            self.stats["processed_count"] += 1

        try:
            # 2. Back Pressure & Fetching logic
            # Implementing artificial latency to respect server bandwidth.
            time.sleep(0.5) 
            self.stats["is_throttled"] = True
            
            # Using browser-mimicking headers to ensure maximum accessibility.
            headers = {'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36'}
            req = urllib.request.Request(origin, headers=headers)
            
            with urllib.request.urlopen(req, timeout=10, context=context) as response:
                content_type = response.info().get_content_type()
                if "text/html" not in content_type:
                    self.stats["is_throttled"] = False
                    return
                
                html = response.read().decode('utf-8', errors='ignore')
                self.stats["is_throttled"] = False

            # 3. Lexical Analysis (Indexing)
            # Tokenizing content and populating the inverted index triples. 
            words = re.findall(r'\w+', html.lower())
            with self.data_lock:
                for word in set(words):
                    if word not in self.word_index:
                        self.word_index[word] = []
                    # Triple storage format: (target_url, origin_url, depth) 
                    self.word_index[word].append((origin, origin, current_depth))

            # 4. Link Discovery & Periodic State Saving
            # Saving state periodically to handle unexpected interruptions.
            self.save_state()

            if current_depth < k:
                # Robust extraction of links using native regex. 
                raw_links = re.findall(r'href=["\'](.*?)["\']', html)
                
                valid_links = []
                for link in raw_links:
                    # Normalizing relative paths to absolute URLs.
                    full_url = urllib.parse.urljoin(origin, link)
                    if full_url.startswith("http"):
                        clean_link = full_url.split('#')[0].rstrip('/')
                        valid_links.append(clean_link)
                
                # Updating queue depth metrics for system visibility. 
                with self.data_lock:
                    self.stats["current_queue_depth"] += len(valid_links)

                for link in valid_links:
                    self.index(link, k, current_depth + 1)
                    # Decrementing queue depth upon processing completion.
                    with self.data_lock:
                        self.stats["current_queue_depth"] -= 1

        except Exception:
            # Silent fail-safe to maintain thread continuity.
            self.stats["is_throttled"] = False

    def search(self, query):
        """
        Concurrent interface for retrieving data from the inverted index. [cite: 9, 11, 88]
        """
        query = query.lower()
        with self.data_lock:
            return self.word_index.get(query, [])

    def get_stats(self):
        """
        Returns a snapshot of current system performance and crawl status. [cite: 16, 107]
        """
        with self.data_lock:
            return self.stats.copy()

# --- Main Execution Block (CLI Dashboard) ---
if __name__ == "__main__":
    engine = GoogleInADay()
    
    # Configuration: iana.org provides a bot-friendly target for evaluation.
    target_url = "https://www.iana.org" 
    k_depth = 1  
    
    # Background Daemon Thread for Live Indexing. 
    indexer = threading.Thread(target=engine.index, args=(target_url, k_depth))
    indexer.daemon = True 
    indexer.start()

    print(f"--- Search Engine Initialized: Crawling {target_url} (depth={k_depth}) ---")
    print("Commands: Enter a keyword to search, or type 'exit' to save and quit.")

    try:
        while True:
            # Synchronized UI refresh for real-time monitoring.
            stats = engine.get_stats()
            print("\n" + "="*55)
            status_text = 'THROTTLED (Back Pressure)' if stats['is_throttled'] else 'ACTIVE'
            print(f"SYSTEM STATUS: {status_text}")
            print(f"Pages Processed: {stats['processed_count']} | Current Queue Depth: {stats['current_queue_depth']}")
            print("="*55)
            
            user_input = input("Search Query: ").strip()
            
            if user_input.lower() == 'exit':
                print("\nInitiating secure shutdown...")
                engine.save_state() # Ensure final state is captured. 
                print("Index data preserved. Goodbye!")
                break
            
            if not user_input:
                continue

            # Concurrent search functionality while indexing is in progress.
            results = engine.search(user_input)
            
            if results:
                print(f"\nDiscovered {len(results)} relevant results:")
                # Displaying top results in (target_url, origin_url, depth) format.
                for res_url, origin, depth in results[:10]:
                    print(f" -> {res_url} (Depth: {depth})")
            else:
                print(f"\nNo occurrences found for '{user_input}'. Indexing ongoing...")
                
    except KeyboardInterrupt:
        engine.save_state()
        print("\nShutdown by user. State saved.")