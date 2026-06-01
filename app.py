import os
import sys
import glob
import streamlit as st
from dotenv import load_dotenv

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

# Load environment variables
load_dotenv()

# Page configuration
st.set_page_config(
    page_title="Adaptive RAG - India Knowledge Assistant",
    page_icon="🇮🇳",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom Premium CSS Injected
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;500;600;700&display=swap');

/* Global resets and body styling */
html, body, [class*="css"], .stApp {
    font-family: 'Outfit', sans-serif !important;
    background-color: #0a0c10 !important;
    color: #e2e8f0 !important;
}

/* Main title styling */
.gradient-title {
    background: linear-gradient(135deg, #007cf0, #00dfd8) !important;
    -webkit-background-clip: text !important;
    -webkit-text-fill-color: transparent !important;
    font-weight: 800 !important;
    font-size: 2.4rem !important;
    margin-bottom: 2px !important;
    margin-top: 0px !important;
}

.sub-title {
    color: #718096 !important;
    font-size: 0.95rem !important;
    margin-bottom: 24px !important;
}

/* Sidebar styling */
[data-testid="stSidebar"] {
    background-color: #0e121a !important;
    border-right: 1px solid rgba(255, 255, 255, 0.05) !important;
}

/* Sidebar Title & Layout Styling */
.sidebar-title {
    font-size: 1.35rem !important;
    font-weight: 800 !important;
    letter-spacing: -0.02em !important;
    background: linear-gradient(135deg, #007cf0, #00dfd8) !important;
    -webkit-background-clip: text !important;
    -webkit-text-fill-color: transparent !important;
    margin-bottom: 2px !important;
    display: block !important;
}

.sidebar-subtitle {
    font-size: 0.72rem !important;
    color: #718096 !important;
    text-transform: uppercase !important;
    font-weight: 600 !important;
    letter-spacing: 0.05em !important;
    display: block !important;
    margin-bottom: 20px !important;
}

.sidebar-section-header {
    font-size: 0.72rem !important;
    color: #4a5568 !important;
    text-transform: uppercase !important;
    font-weight: 700 !important;
    letter-spacing: 0.08em !important;
    display: block !important;
    margin-top: 20px !important;
    margin-bottom: 12px !important;
    padding-top: 14px !important;
    border-top: 1px solid rgba(255, 255, 255, 0.05) !important;
}

/* Sidebar button customizations */
[data-testid="stSidebar"] button[data-testid="baseButton-primary"] {
    background: linear-gradient(135deg, #007cf0, #00dfd8) !important;
    color: #ffffff !important;
    border: none !important;
    font-weight: 600 !important;
    border-radius: 8px !important;
    padding: 10px 14px !important;
    width: 100% !important;
    box-shadow: 0 4px 12px rgba(0, 223, 216, 0.15) !important;
    transition: all 0.2s ease !important;
}

[data-testid="stSidebar"] button[data-testid="baseButton-primary"]:hover {
    box-shadow: 0 4px 20px rgba(0, 223, 216, 0.35) !important;
    transform: translateY(-1px) !important;
}

[data-testid="stSidebar"] button[data-testid="baseButton-secondary"] {
    background: rgba(255, 255, 255, 0.02) !important;
    color: #94a3b8 !important;
    border: 1px solid rgba(255, 255, 255, 0.04) !important;
    border-radius: 8px !important;
    padding: 8px 12px !important;
    font-weight: 500 !important;
    font-size: 0.85rem !important;
    text-align: left !important;
    display: flex !important;
    align-items: center !important;
    justify-content: flex-start !important;
    transition: all 0.15s ease !important;
    width: 100% !important;
    margin-bottom: 6px !important;
    white-space: nowrap !important;
    overflow: hidden !important;
    text-overflow: ellipsis !important;
}

[data-testid="stSidebar"] button[data-testid="baseButton-secondary"]:hover {
    background: rgba(255, 255, 255, 0.06) !important;
    color: #ffffff !important;
    border-color: rgba(255, 255, 255, 0.1) !important;
}

[data-testid="stSidebar"] [data-testid="column"]:first-of-type button[data-testid="baseButton-secondary"] {
    text-align: left !important;
    justify-content: flex-start !important;
    height: 38px !important;
}

[data-testid="stSidebar"] [data-testid="column"]:last-of-type button[data-testid="baseButton-secondary"] {
    color: #4a5568 !important;
    display: flex !important;
    align-items: center !important;
    justify-content: center !important;
    background: transparent !important;
    border: none !important;
    padding: 0px !important;
    box-shadow: none !important;
    width: 100% !important;
    height: 38px !important;
    border-radius: 8px !important;
    transition: all 0.2s ease !important;
}

[data-testid="stSidebar"] [data-testid="column"]:last-of-type button[data-testid="baseButton-secondary"]:hover {
    color: #f87171 !important;
    background: rgba(239, 68, 68, 0.1) !important;
    border: none !important;
    border-color: transparent !important;
    box-shadow: none !important;
}

/* Vertically center the columns in the sidebar history row */
[data-testid="stSidebar"] [data-testid="stHorizontalBlock"] {
    align-items: center !important;
}

/* Chat bubble structures using Streamlit Chat Components */
.stChatMessage {
    background-color: transparent !important;
    padding: 10px 0px !important;
    border: none !important;
}

/* User Message Row (Row-Reverse to push to right side) */
.stChatMessage:has([data-testid="stChatMessageAvatarUser"]) {
    flex-direction: row-reverse !important;
    text-align: right !important;
}

/* User Bubble Customization */
.stChatMessage:has([data-testid="stChatMessageAvatarUser"]) [data-testid="stChatMessageContent"] {
    background: linear-gradient(135deg, #0052d4, #4364f7, #6fb1fc) !important;
    color: #ffffff !important;
    border-radius: 20px 20px 4px 20px !important;
    padding: 12px 18px !important;
    max-width: 75% !important;
    width: max-content !important;
    flex: 0 1 auto !important;
    flex-grow: 0 !important;
    margin-left: auto !important;
    margin-right: 12px !important;
    box-shadow: 0 4px 15px rgba(67, 100, 247, 0.25) !important;
    font-size: 0.95rem !important;
    border: none !important;
    text-align: left !important;
}

/* Assistant Message Row (Standard Row to keep on left side) */
.stChatMessage:has([data-testid="stChatMessageAvatarAssistant"]) {
    flex-direction: row !important;
    text-align: left !important;
}

/* Assistant Bubble Customization */
.stChatMessage:has([data-testid="stChatMessageAvatarAssistant"]) [data-testid="stChatMessageContent"] {
    background: rgba(22, 28, 41, 0.9) !important;
    color: #e2e8f0 !important;
    border-radius: 20px 20px 20px 4px !important;
    border: 1px solid rgba(255, 255, 255, 0.06) !important;
    padding: 16px 20px !important;
    max-width: 80% !important;
    margin-right: auto !important;
    margin-left: 12px !important;
    box-shadow: 0 4px 20px rgba(0, 0, 0, 0.3) !important;
    font-size: 0.95rem !important;
}

/* Custom styled avatars */
[data-testid="stChatMessageAvatarUser"] {
    background-color: #4364f7 !important;
    border-radius: 50% !important;
}

[data-testid="stChatMessageAvatarAssistant"] {
    background: linear-gradient(135deg, #007cf0, #00dfd8) !important;
    border-radius: 50% !important;
}


/* Metadata pill badges */
.badge {
    display: inline-flex;
    align-items: center;
    padding: 4px 10px;
    border-radius: 9999px;
    font-size: 0.72rem;
    font-weight: 600;
    margin-right: 6px;
    margin-bottom: 6px;
    text-transform: uppercase;
    letter-spacing: 0.05em;
}

.badge-factual { background-color: rgba(59, 130, 246, 0.12); color: #60a5fa; border: 1px solid rgba(59, 130, 246, 0.25); }
.badge-comparative { background-color: rgba(139, 92, 246, 0.12); color: #a78bfa; border: 1px solid rgba(139, 92, 246, 0.25); }
.badge-summarization { background-color: rgba(236, 72, 153, 0.12); color: #f472b6; border: 1px solid rgba(236, 72, 153, 0.25); }
.badge-reasoning { background-color: rgba(245, 158, 11, 0.12); color: #fbbf24; border: 1px solid rgba(245, 158, 11, 0.25); }
.badge-multihop { background-color: rgba(20, 184, 166, 0.12); color: #2dd4bf; border: 1px solid rgba(20, 184, 166, 0.25); }

.badge-high { background-color: rgba(16, 185, 129, 0.12); color: #34d399; border: 1px solid rgba(16, 185, 129, 0.25); }
.badge-low { background-color: rgba(239, 68, 68, 0.12); color: #f87171; border: 1px solid rgba(239, 68, 68, 0.25); }

/* Clickable RAG Citation Chips */
.source-chip {
    display: inline-flex;
    align-items: center;
    background-color: #1a202c !important;
    color: #94a3b8 !important;
    border: 1px solid rgba(255, 255, 255, 0.08) !important;
    padding: 3px 8px !important;
    border-radius: 6px !important;
    font-size: 0.72rem !important;
    margin-right: 6px !important;
    margin-bottom: 6px !important;
    transition: all 0.2s cubic-bezier(0.4, 0, 0.2, 1) !important;
}

.source-chip:hover {
    color: #ffffff !important;
    border-color: #00dfd8 !important;
    transform: scale(1.04) translateY(-1px) !important;
    box-shadow: 0 4px 10px rgba(0, 223, 216, 0.15) !important;
    cursor: default;
}

/* Metadata split line */
.meta-panel {
    margin-top: 14px;
    padding-top: 10px;
    border-top: 1px solid rgba(255, 255, 255, 0.06);
}

/* Custom buttons */
.stButton>button {
    background: linear-gradient(135deg, #007cf0, #00dfd8) !important;
    color: white !important;
    border: none !important;
    border-radius: 8px !important;
    padding: 6px 16px !important;
    font-weight: 600 !important;
    transition: all 0.2s ease !important;
}

.stButton>button:hover {
    box-shadow: 0 4px 15px rgba(0, 223, 216, 0.4) !important;
    transform: translateY(-1px) !important;
}

/* Hide streamlit default element spacing */
div[block-class="injected"] {
    margin-bottom: 0px;
}
</style>
""", unsafe_allow_html=True)

# Imports from utils
from utils.loader import load_document
from utils.chunking import split_documents
from utils.embeddings import load_embeddings
from utils.vectorstore import (
    create_vector_store,
    load_vector_store
)
from utils.retriever import retrieve_documents
from utils.hybrid_search import bm25_search
from utils.reranker import rerank
from utils.classifier import classify_query
from utils.query_rewriter import condense_query
from utils.reflection import evaluate_response
from utils.llm import load_llm
from prompts.adaptive_prompt import (
    ADAPTIVE_RAG_PROMPT
)

# Function to calculate directory size
def get_dir_size(folder):
    total_size = 0
    if not os.path.exists(folder):
        return 0
    for dirpath, dirnames, filenames in os.walk(folder):
        for f in filenames:
            fp = os.path.join(dirpath, f)
            if os.path.exists(fp):
                total_size += os.path.getsize(fp)
    return total_size

# Bootstrapping logic
@st.cache_resource
def get_embeddings_and_db():
    embeddings = load_embeddings()
    persist_dir = "vectordb"
    
    if os.path.exists(persist_dir) and len(os.listdir(persist_dir)) > 0:
        db = load_vector_store(embeddings)
        return embeddings, db
        
    # Auto-bootstrap from dataset folder if empty
    script_dir = os.path.dirname(os.path.abspath(__file__))
    dataset_dir = os.path.join(script_dir, "india_rag_dataset")
    if not os.path.exists(dataset_dir):
        dataset_dir = "india_rag_dataset"
        
    if not os.path.exists(dataset_dir):
        return embeddings, None
        
    txt_files = glob.glob(os.path.join(dataset_dir, "*.txt"))
    if not txt_files:
        return embeddings, None
        
    all_chunks = []
    for file_path in txt_files:
        try:
            if "download_dataset" in file_path:
                continue
            docs = load_document(file_path)
            chunks = split_documents(docs)
            all_chunks.extend(chunks)
        except Exception:
            pass
            
    if not all_chunks:
        return embeddings, None
        
    db = create_vector_store(all_chunks, embeddings)
    return embeddings, db

# Initialize embeddings and DB
embeddings, db = get_embeddings_and_db()

# Calculate stats for sidebar
total_articles = 0
script_dir = os.path.dirname(os.path.abspath(__file__))
dataset_dir = os.path.join(script_dir, "india_rag_dataset")
if os.path.exists(dataset_dir):
    total_articles = len(glob.glob(os.path.join(dataset_dir, "*.txt")))
    
db_size_bytes = get_dir_size("vectordb")
db_size_mb = db_size_bytes / (1024 * 1024)

# Load LLM
@st.cache_resource
def get_llm_resource():
    return load_llm()

try:
    llm = get_llm_resource()
    llm_type = type(llm).__name__
    llm_name = "Llama 3.3 (via Groq)" if "Groq" in llm_type else "Gemini Flash"
except Exception:
    llm = None
    llm_name = "Not Loaded"

# Initialize session state for multi-chat history and preserve existing session if any
if "chats" not in st.session_state:
    existing_messages = st.session_state.get("messages", [])
    initial_title = "Active Chat" if existing_messages else "New Chat"
    st.session_state.chats = {
        "default": { "title": initial_title, "messages": existing_messages }
    }
if "active_chat_id" not in st.session_state:
    st.session_state.active_chat_id = "default"

# Sync st.session_state.messages to the active chat session's messages
st.session_state.messages = st.session_state.chats[st.session_state.active_chat_id]["messages"]

# Sidebar building
st.sidebar.markdown("""
<div style="margin-bottom: 8px;">
    <span class="sidebar-title">India Knowledge Assistant</span>
    <span class="sidebar-subtitle">Adaptive RAG Platform</span>
</div>
""", unsafe_allow_html=True)

# New Chat Button
if st.sidebar.button("＋ New Chat", type="primary", use_container_width=True):
    # Check if there is already an empty unused chat in the history
    has_empty_chat = False
    empty_chat_id = None
    for chat_id, chat_data in st.session_state.chats.items():
        if not chat_data["messages"]:
            has_empty_chat = True
            empty_chat_id = chat_id
            break
            
    if has_empty_chat:
        st.session_state.active_chat_id = empty_chat_id
    else:
        import time
        new_chat_id = f"chat_{int(time.time())}"
        st.session_state.chats[new_chat_id] = { "title": "New Chat", "messages": [] }
        st.session_state.active_chat_id = new_chat_id
    st.rerun()

# History Section
st.sidebar.markdown('<span class="sidebar-section-header">History</span>', unsafe_allow_html=True)

# List of past chats (reverse chronological order)
chats_list = list(st.session_state.chats.items())
for chat_id, chat_data in reversed(chats_list):
    title = chat_data["title"]
    is_active = (chat_id == st.session_state.active_chat_id)
    
    # Label prefix
    label = f"●  {title}" if is_active else f"💬  {title}"
    
    # Split each history item into columns: Title (88%) and Delete Button (12%)
    col1, col2 = st.sidebar.columns([0.88, 0.12])
    
    with col1:
        if st.button(label, key=f"hist_{chat_id}", type="secondary", use_container_width=True):
            # Clean up the previous active chat if it was empty when switching away
            prev_active_id = st.session_state.active_chat_id
            if prev_active_id != chat_id and prev_active_id in st.session_state.chats:
                if not st.session_state.chats[prev_active_id]["messages"]:
                    del st.session_state.chats[prev_active_id]
            st.session_state.active_chat_id = chat_id
            st.rerun()
            
    with col2:
        if st.button("🗑", key=f"del_{chat_id}", type="secondary", use_container_width=True):
            # Delete selected chat thread
            if chat_id in st.session_state.chats:
                del st.session_state.chats[chat_id]
                
            # If we deleted the active chat, find another to switch to
            if st.session_state.active_chat_id == chat_id:
                remaining_chats = list(st.session_state.chats.keys())
                if remaining_chats:
                    st.session_state.active_chat_id = remaining_chats[-1]
                else:
                    # Create a default blank one if history is completely empty
                    st.session_state.chats["default"] = { "title": "New Chat", "messages": [] }
                    st.session_state.active_chat_id = "default"
            st.rerun()

# Page Header
st.markdown('<h1 class="gradient-title">India Knowledge Assistant</h1>', unsafe_allow_html=True)
st.markdown('<p class="sub-title">Explore India\'s rich history, diverse culinary arts, and vibrant culture through an advanced Adaptive RAG system.</p>', unsafe_allow_html=True)

# Messages session state is managed and synced above

# Display message history using custom premium HTML blocks
# Display message history using custom styled Streamlit chat blocks
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])
        
        # Draw custom metadata tags below the assistant's response
        if msg["role"] == "assistant":
            q_type = msg.get("query_type", "factual").lower()
            badge_cls = f"badge-{q_type}" if q_type in ["factual", "comparative", "summarization", "reasoning", "multihop"] else "badge-factual"
            if q_type == "multi-hop":
                badge_cls = "badge-multihop"
                
            conf = msg.get("confidence", "HIGH_CONFIDENCE")
            conf_cls = "badge-high" if "high" in conf.lower() else "badge-low"
            
            metadata_html = (
                f'<div class="meta-panel">'
                f'<span class="badge {badge_cls}">🔍 Query: {msg.get("query_type", "Factual")}</span>'
                f'<span class="badge {conf_cls}">🛡️ {conf}</span>'
                f'</div>'
            )
            st.markdown(metadata_html, unsafe_allow_html=True)

# Chat Input field
query = st.chat_input("Ask about places, foods, or festivals...")

if query:
    # Update active chat title if it's currently the default
    active_chat = st.session_state.chats[st.session_state.active_chat_id]
    if active_chat["title"] in ["New Chat", "First Conversation", "Active Chat"]:
        # Clean title to first 28 characters
        title = query[:28] + "..." if len(query) > 28 else query
        active_chat["title"] = title

    st.session_state.messages.append({"role": "user", "content": query})
    
    if db is None:
        st.error("Error: Knowledge base could not be loaded. Please ensure india_rag_dataset/ has valid .txt files.")
    elif llm is None:
        st.error("Error: Language Model failed to load. Please verify your groq_api_key in the .env file.")
    else:
        # Create an assistant placeholder for a clean thinking flow
        with st.spinner("Analyzing query and searching articles..."):
            try:
                # Condense follow-up query using conversation history to make it a standalone search query
                history = st.session_state.messages[:-1]
                condensed_query = condense_query(history, query, llm)
                
                # Step 1: Classify Query
                query_type = classify_query(condensed_query)
                
                # Step 2: Retrieve Relevant Docs from Chroma DB
                retrieved_docs = retrieve_documents(db, condensed_query, k=30)
                
                # Step 3: BM25 Search Over Retrieved Docs
                bm25_docs = bm25_search(condensed_query, retrieved_docs, top_k=5)
                
                # Step 4: Rerank Results using Cross-Encoder
                ranked_docs = rerank(condensed_query, bm25_docs)
                
                if not ranked_docs:
                    answer = "I'm sorry, I could not find any matching context in my knowledge base."
                    query_type = "UNKNOWN"
                    confidence = "LOW_CONFIDENCE"
                    sources = []
                else:
                    # Step 5: Format Context and Prompt
                    formatting_instruction = ""
                    lower_query = condensed_query.lower()
                    
                    if "compare" in lower_query or "difference" in lower_query or "differentiat" in lower_query or "versus" in lower_query or "vs" in lower_query or query_type.lower() == "comparative":
                        formatting_instruction = (
                            "\n6. Formatting Instruction: Since the user asks to COMPARE or differentiate, you MUST first present a structured Markdown comparison table. "
                            "Followed by a concise explanatory paragraph highlighting the key differences and insights."
                        )
                    elif "what are" in lower_query or "prominent" in lower_query or "list" in lower_query or "features" in lower_query or "styles" in lower_query or "forms" in lower_query or "types" in lower_query:
                        formatting_instruction = (
                            "\n6. Formatting Instruction: Since the user asks for multiple prominent aspects, styles, or features, you MUST present the output as structured bullet points. "
                            "Group them logically under bold categories if applicable (e.g. Festivals, Clothing, Dance)."
                        )
                        
                    context = "\n\n".join([doc.page_content for doc in ranked_docs])
                    prompt = ADAPTIVE_RAG_PROMPT.format(
                        context=context,
                        question=condensed_query,
                        formatting_instruction=formatting_instruction
                    )
                    
                    # Step 6: Invoke LLM to generate response
                    response = llm.invoke(prompt)
                    answer = response.content
                    
                    # Step 7: Evaluate Response Confidence
                    confidence = evaluate_response(answer)
                    
                    # Deduplicate and gather source names
                    seen_sources = set()
                    sources = []
                    for doc in ranked_docs:
                        src = doc.metadata.get("source", "Unknown Document")
                        src_name = os.path.basename(src)
                        if src_name not in seen_sources:
                            seen_sources.add(src_name)
                            sources.append(src_name)
                
                # Append assistant message to session state
                st.session_state.messages.append({
                    "role": "assistant",
                    "content": answer.strip(),
                    "query_type": query_type,
                    "confidence": confidence,
                    "sources": sources
                })
                
                # Rerun page to draw the new message beautifully in historical flow
                st.rerun()
                
            except Exception as e:
                st.error(f"An error occurred during inference: {e}")