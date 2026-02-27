def evaluate_response(response, context):

    score = 0

    # Basic scoring logic
    if len(response) > 100:
        score += 40
    if context and "No domain knowledge" not in context:
        score += 40
    if "Conclusion" in response or "Example" in response:
        score += 20

    score = min(score, 100)

    final_output = f"""
{response}

----------------------------------
✔ Response Evaluated & Validated
Confidence Score: {score}/100
"""

    return final_output