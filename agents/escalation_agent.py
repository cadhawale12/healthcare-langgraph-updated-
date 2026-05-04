def escalation_node(state):
    if "manual" in state["eligibility"].lower():
        state["final_answer"] = "Escalating to human claims expert."
    return state