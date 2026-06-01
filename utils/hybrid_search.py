from rank_bm25 import BM25Okapi

def bm25_search(query, docs, top_k=5):

    if not docs:
        return []

    tokenized_docs = [
        doc.page_content.split()
        for doc in docs
    ]

    bm25 = BM25Okapi(tokenized_docs)

    tokenized_query = query.split()

    scores = bm25.get_scores(tokenized_query)

    ranked = sorted(
        zip(scores, docs),
        reverse=True,
        key=lambda x: x[0]
    )

    return [doc for score, doc in ranked[:top_k]]