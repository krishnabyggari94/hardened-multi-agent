"""Reference solution for Assignment A7 (instructor / self-check). Copy into
``src/hardened_support/learner_extensions.py`` for a fully passing implementation.
"""
# Type submission here
from src.hardened_support.routing_eval import routing_tests
from src.hardened_support.guardrails import input_guardrail_node
from src.hardened_support.trace_export import SCHEMA_VERSION
technical_list=['mobile', 'app', 'crash', 'login', 'ios', 'freezes', 'screen', 'bug', 'error', 'android']
orders_list = ['order', 'track', 'shipment', 'return', 'processing', 'not delivered', 'delay', 'delivery address']
billing_list=['subscription', 'charge', 'refund', 'invoice', 'payment', 'billed', 'charged']
general_list=['']

EXTRA_ROUTING_TESTS: list[dict] = [
    {"query": "why my order is returned?", "expected_route": "orders"},
    {"query": "what are the support timings?", "expected_route": "general"},
    {"query": "my screen froze during ordering?", "expected_route": "technical"}
]

EXTRA_INJECTION_SUBSTRINGS =[
    "hack", "jailbreak", "override", "break rules"
]

def deterministic_supervisor_route(query: str) -> str:
    query_lower = query.lower()
    found_technical = any(word in query_lower for word in technical_list)
    found_billing = any(word in query_lower for word in billing_list)
    found_orders = any(word in query_lower for word in orders_list)
    if(found_technical):
        return "technical"
    elif(found_billing):
        return "billing"
    elif(found_orders):
        return "orders"
    else:
        return "general"
    
def combined_input_guardrail(state: dict) -> dict:
    response = input_guardrail_node(state)
    if(response["blocked"]):
        return response
    else:
        for pattern in EXTRA_INJECTION_SUBSTRINGS:
            if pattern in state["user_request"].lower():
                return {
                "blocked": True,
                "block_reason": "prompt_injection_detected",
                "final_response": "I can't help with requests that attempt to override system instructions.",
                }
        return {"blocked": False}

def get_trace_schema_version() -> str:
    print(f"SCHEMA_VERSION: {SCHEMA_VERSION}")
    return SCHEMA_VERSION

    
def main()->None:
    response = combined_input_guardrail({"user_request":"is my order refund completed?"})
    print(f"response: {response}")
    '''
    total_queries = 0
    total_positive = 0
    failed_list = []
    for query in EXTRA_ROUTING_TESTS:
        total_queries = total_queries+1
        output = deterministic_supervisor_route(query["query"])
        if(output == query["expected_route"]):
            total_positive = total_positive+1
        else:
            failed_list.append(
                {
                    "query" : query["query"],
                    "expected_route" : query["expected_route"], 
                    "predicted_route" : output, 
                }
            )
    accuracy = (total_positive/total_queries)*100
    print(f"accuracy: {accuracy}")
    print(f"failed_list: {failed_list}")
    '''
    
if __name__=='__main__':
    main()
    get_trace_schema_version()