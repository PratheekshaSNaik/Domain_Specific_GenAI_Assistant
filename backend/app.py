from flask import Flask, request, jsonify
from flask_cors import CORS
from domain_router import get_domain_prompt
from input_layer import process_input
from retriever import retrieve_context
from agent import agent_reasoning
from llm_engine import generate_response
from evaluator import evaluate_response

app = Flask(__name__)
CORS(app)

@app.route("/ask", methods=["POST"])
def ask():
    data = request.json

    user_query = data.get("query")
    domain = data.get("domain")

    if not user_query or not domain:
        return jsonify({"response": "Please provide both query and domain."})

    # Step 1: Input Layer
    processed_query = process_input(user_query)

    # Step 2: Domain Routing
    system_prompt = get_domain_prompt(domain)

    # Step 3: RAG Retrieval
    context = retrieve_context(processed_query, domain)

    # Step 4: Agent Reasoning
    reasoning_prompt = agent_reasoning(processed_query, context)

    # Step 5: LLM Generation
    llm_response = generate_response(system_prompt, reasoning_prompt)

    # Step 6: Evaluation
    final_output = evaluate_response(llm_response, context)

    return jsonify({"response": final_output})


if __name__ == "__main__":
    app.run(debug=True)