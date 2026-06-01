def condense_query(history, latest_query, llm):
    """
    Given the chat history and latest query, uses the LLM to rewrite
    it into a standalone, context-aware search query.
    """
    if not history:
        return latest_query
        
    # Format the chat history into a readable string
    chat_history_str = ""
    # We only take the last 4 messages (2 turns) to keep context concise and fast
    for msg in history[-4:]:
        role = "User" if msg["role"] == "user" else "Assistant"
        chat_history_str += f"{role}: {msg['content']}\n"
        
    condense_prompt = (
        "Given the following conversation history and a follow-up question, "
        "rephrase the follow-up question to be a standalone question that can "
        "be answered independently of the history.\n"
        "Do NOT answer the question, just return the rephrased standalone question.\n\n"
        f"Chat History:\n{chat_history_str}\n"
        f"Follow-up Question: {latest_query}\n"
        "Standalone Question:"
    )
    
    try:
        response = llm.invoke(condense_prompt)
        standalone_query = response.content.strip().strip('"').strip("'")
        return standalone_query
    except Exception:
        # Fallback to the raw query if the LLM invocation fails
        return latest_query