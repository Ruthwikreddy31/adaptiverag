def evaluate_response(answer):

    if len(answer) < 20:
        return "LOW_CONFIDENCE"

    return "HIGH_CONFIDENCE"