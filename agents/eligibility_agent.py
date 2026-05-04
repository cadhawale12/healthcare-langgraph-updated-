from tools.policy_rules import check_eligibility

def eligibility_node(state):
    result = check_eligibility(state["query"])
    state["eligibility"] = result
    return state