# Its job is to read the user's question and decide what the user wants.
# Think of it as a receptionist in a hospital who hears your request and sends you to the right department.
# Detects what user wants.
def detect_intent(state):
    query = state["query"].lower()

    if "claim" in query:
        intent = "claim_check"
    elif "covered" in query or "policy" in query:
        intent = "policy_search"
    else:
        intent = "general"

    state["intent"] = intent
    return state
