def agent_reasoning(query, context):

    return f"""
    User Question:
    {query}

    Retrieved Domain Knowledge:
    {context}

    Instructions:
    - Provide structured answer
    - Be clear and concise
    - Give examples if necessary
    - Provide conclusion
    """