"""
This code is the main workflow controller of your LangGraph project.

It connects multiple AI agents into a step-by-step process.
In this example, we have 4 agents:
1. Intent Agent: Detects what the user wants.       
2. Retriever Agent: Finds relevant information from the document.
3. Eligibility Agent: Checks if the user's request is covered by the policy.
4. Escalation Agent: If the request is not covered, it escalates to a human agent.  
The graph defines how these agents interact with each other, passing information along the way to arrive at a final answer for the user.
"""

from langgraph.graph import StateGraph, END
from schemas.state import HealthState

from agents.intent_agent import detect_intent
from agents.retriever_agent import retrieve_docs
from agents.eligibility_agent import eligibility_node
from agents.escalation_agent import escalation_node

builder = StateGraph(HealthState)

builder.add_node("intent", detect_intent)
builder.add_node("retrieve", retrieve_docs)
builder.add_node("eligibility", eligibility_node)
builder.add_node("escalate", escalation_node)

builder.set_entry_point("intent")

builder.add_edge("intent", "retrieve")
builder.add_edge("retrieve", "eligibility")
builder.add_edge("eligibility", "escalate")
builder.add_edge("escalate", END)

graph = builder.compile()