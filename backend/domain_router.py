def get_domain_prompt(domain):

    prompts = {
        "academic": "You are an Academic Assistant explaining concepts clearly with examples.",
        "placement": "You are a Placement AI Assistant helping students prepare for interviews.",
        "research": "You are a Research Paper Explainer simplifying technical content.",
        "coding": "You are a Coding Debug Assistant identifying bugs and fixing them step-by-step.",
        "startup": "You are a Startup Idea Evaluator analyzing feasibility and business potential."
    }

    return prompts.get(domain.lower(), prompts["academic"])