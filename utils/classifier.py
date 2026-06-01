def classify_query(query):

    query = query.lower()

    if "compare" in query:
        return "comparative"

    elif "summary" in query:
        return "summarization"

    elif "why" in query:
        return "reasoning"

    elif "steps" in query:
        return "multi-hop"

    else:
        return "factual"