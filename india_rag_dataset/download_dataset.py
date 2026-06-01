import os
import sys
import time
import wikipedia
from tqdm import tqdm

# Reconfigure stdout/stderr to use UTF-8 to prevent encoding errors on Windows terminal
if sys.stdout.encoding != 'utf-8':
    try:
        sys.stdout.reconfigure(encoding='utf-8')
    except AttributeError:
        pass
if sys.stderr.encoding != 'utf-8':
    try:
        sys.stderr.reconfigure(encoding='utf-8')
    except AttributeError:
        pass

# Set a professional User-Agent to comply with Wikipedia Foundation guidelines
wikipedia.set_user_agent("IndiaRagDatasetDownloader/1.0 (ruthw@example.com)")

# Categories of 50 diverse India-related topics
categories = {
    "place": [
        "Taj Mahal",
        "Charminar",
        "Red Fort",
        "Qutub Minar",
        "Gateway of India",
        "India Gate",
        "Mysore Palace",
        "Hawa Mahal",
        "Amer Fort",
        "Golden Temple",
        "Meenakshi Temple",
        "Konark Sun Temple",
        "Ajanta Caves",
        "Ellora Caves",
        "Hampi",
        "Lotus Temple",
        "Victoria Memorial",
        "Sanchi",
        "Mahabalipuram",
        "Nalanda"
    ],
    "food": [
        "Hyderabadi biryani",
        "Haleem",
        "Dosa",
        "Idli",
        "Vada",
        "Masala dosa",
        "Butter chicken",
        "Chole bhature",
        "Rogan josh",
        "Dal baati",
        "Dhokla",
        "Pav bhaji",
        "Vada pav",
        "Poha",
        "Litti chokha",
        "Panipuri",
        "Jalebi",
        "Rasgulla",
        "Mysore pak",
        "Gulab jamun"
    ],
    "culture": [
        "Diwali",
        "Holi",
        "Dussehra",
        "Eid al-Fitr",
        "Christmas",
        "Culture of Telangana",
        "Culture of Andhra Pradesh",
        "Culture of Tamil Nadu",
        "Culture of Kerala",
        "Culture of Rajasthan"
    ]
}

# Flatten topics list with their categories
topics_with_category = []
for cat, items in categories.items():
    for item in items:
        topics_with_category.append((item, cat))

def fetch_wikipedia_page(topic, category, max_retries=3):
    """
    Attempts to fetch a Wikipedia page for a given topic under a category.
    Handles DisambiguationError, PageError, and HTTPTimeoutError robustly.
    """
    attempt = 0
    backoff = 1.0
    
    # Define keywords to prioritize options for disambiguation
    category_keywords = {
        "food": ["food", "dish", "cuisine", "snack", "bread", "sweet", "rice", "fritter", "cookery", "indian"],
        "place": ["temple", "palace", "caves", "fort", "monument", "memorial", "india", "place", "city", "town", "landmark"],
        "culture": ["festival", "culture", "celebration", "holiday", "tradition", "custom", "hindu", "muslim", "christian"]
    }
    
    keywords = category_keywords.get(category, [])
    
    while attempt < max_retries:
        try:
            # Attempt to fetch page directly
            page = wikipedia.page(topic, auto_suggest=False)
            return page
        except wikipedia.exceptions.DisambiguationError as e:
            tqdm.write(f"[Disambiguation] '{topic}' resulted in multiple pages. Finding best matching option...")
            
            # Sort options: those matching keywords first, then others
            matched_options = []
            other_options = []
            
            for option in e.options:
                if "disambiguation" in option.lower() or option == topic:
                    continue
                
                # Check if option contains any keywords
                has_keyword = any(kw in option.lower() for kw in keywords)
                if has_keyword:
                    matched_options.append(option)
                else:
                    other_options.append(option)
            
            # Combine prioritized list: matched options first
            ordered_options = matched_options + other_options
            
            # Loop through options and try to fetch the first valid one
            for option in ordered_options:
                try:
                    tqdm.write(f"  -> Attempting option: '{option}'")
                    page = wikipedia.page(option, auto_suggest=False)
                    return page
                except (wikipedia.exceptions.DisambiguationError, wikipedia.exceptions.PageError):
                    continue
            tqdm.write(f"[Disambiguation] Could not resolve any option for '{topic}'. Falling back to search...")
            break
            
        except wikipedia.exceptions.PageError:
            tqdm.write(f"[Page Error] '{topic}' not found. Falling back to search...")
            break
            
        except (wikipedia.exceptions.HTTPTimeoutError, Exception) as e:
            attempt += 1
            if attempt >= max_retries:
                raise e
            tqdm.write(f"[Network Error] Error fetching '{topic}': {e}. Retrying {attempt}/{max_retries} in {backoff}s...")
            time.sleep(backoff)
            backoff *= 2
            
    # Search fallback if direct retrieval fails
    try:
        search_results = wikipedia.search(topic)
        if search_results:
            tqdm.write(f"  -> Found search results: {search_results[:5]}")
            
            # Sort search results using the same keyword priority
            matched_results = []
            other_results = []
            for res in search_results:
                if any(kw in res.lower() for kw in keywords):
                    matched_results.append(res)
                else:
                    other_results.append(res)
            
            ordered_results = matched_results + other_results
            
            for result in ordered_results:
                try:
                    tqdm.write(f"  -> Attempting search result: '{result}'")
                    page = wikipedia.page(result, auto_suggest=False)
                    return page
                except (wikipedia.exceptions.DisambiguationError, wikipedia.exceptions.PageError):
                    continue
    except Exception as e:
        tqdm.write(f"  -> Search fallback failed for '{topic}': {e}")
        
    return None

def main():
    # Automatically resolve directory so it runs properly from any CWD
    script_dir = os.path.dirname(os.path.abspath(__file__))
    if os.path.basename(script_dir) == "india_rag_dataset":
        folder = script_dir
    else:
        folder = os.path.join(script_dir, "india_rag_dataset")
        
    os.makedirs(folder, exist_ok=True)
    
    success_docs = []
    failed_docs = []
    
    tqdm.write("=" * 60)
    tqdm.write("       STARTING WIKIPEDIA DATASET DOWNLOADER")
    tqdm.write("=" * 60)
    tqdm.write(f"Saving downloaded documents to: {folder}\n")
    
    for topic, category in tqdm(topics_with_category, desc="Downloading Articles", unit="article"):
        try:
            page = fetch_wikipedia_page(topic, category)
            if page and page.content:
                # Sanitize filename: remove characters that are invalid in filenames
                safe_title = "".join(c for c in page.title if c.isalnum() or c in (' ', '_', '-')).rstrip()
                filename = safe_title.replace(" ", "_") + ".txt"
                filepath = os.path.join(folder, filename)
                
                # Save the page content as UTF-8
                with open(filepath, "w", encoding="utf-8") as f:
                    f.write(page.content)
                    
                success_docs.append((topic, page.title, filename, filepath))
                tqdm.write(f"[Success] Downloaded: '{page.title}' (Query: '{topic}') -> Saved as: {filename}")
            else:
                failed_docs.append((topic, "No valid page or content found after fallback searches."))
                tqdm.write(f"[Failed] Could not find any valid article for: '{topic}'")
        except Exception as e:
            failed_docs.append((topic, str(e)))
            tqdm.write(f"[Error] Exception occurred for '{topic}': {e}")
            
        # Respectful API delay between requests to avoid rate limits
        time.sleep(0.5)
        
    # Calculate dataset metrics
    total_size_bytes = 0
    for _, _, _, filepath in success_docs:
        if os.path.exists(filepath):
            total_size_bytes += os.path.getsize(filepath)
            
    total_size_mb = total_size_bytes / (1024 * 1024)
    
    # Generate final report
    print("\n" + "=" * 60)
    print("                    FINAL REPORT")
    print("=" * 60)
    print(f"Total Queries Processed: {len(topics_with_category)}")
    print(f"Successful Downloads   : {len(success_docs)}")
    print(f"Failed Downloads       : {len(failed_docs)}")
    print(f"Total Dataset Size     : {total_size_mb:.4f} MB ({total_size_bytes:,} bytes)")
    print("=" * 60)
    
    if success_docs:
        print("\nSuccessful Downloads details:")
        for idx, (topic, title, filename, _) in enumerate(success_docs, 1):
            print(f"  {idx:02d}. Query: '{topic}' -> Article: '{title}' ({filename})")
            
    if failed_docs:
        print("\nFailed Downloads details:")
        for idx, (topic, reason) in enumerate(failed_docs, 1):
            print(f"  {idx:02d}. Query: '{topic}' -> Reason: {reason}")
            
    print("=" * 60)

if __name__ == "__main__":
    main()
