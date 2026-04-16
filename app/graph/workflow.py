from langgraph.graph import StateGraph
from app.graph.state import ClaimState
from app.graph.nodes import (
    segregator_node,
    id_agent,
    discharge_agent,
    bill_agent,
    aggregator
)

def build_graph():
    builder = StateGraph(ClaimState)

    builder.add_node("segregator", segregator_node)
    builder.add_node("id_agent", id_agent)
    builder.add_node("discharge_agent", discharge_agent)
    builder.add_node("bill_agent", bill_agent)
    builder.add_node("aggregator", aggregator)

    builder.set_entry_point("segregator")

    builder.add_edge("segregator", "id_agent")
    builder.add_edge("segregator", "discharge_agent")
    builder.add_edge("segregator", "bill_agent")

    builder.add_edge("id_agent", "aggregator")
    builder.add_edge("discharge_agent", "aggregator")
    builder.add_edge("bill_agent", "aggregator")

    builder.set_finish_point("aggregator")

    return builder.compile()


graph = build_graph()