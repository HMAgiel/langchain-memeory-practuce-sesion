from langgraph.graph import StateGraph, START, END
from graph.nodes import filter_agent, product_agent, promo_agent, basic_agent, classify_flow
from graph.graph import State



# 1. Inisialisasi graph dengan State class
workflow = StateGraph(State)

# 2. Daftarkan semua node
workflow.add_node("filter_agent",  filter_agent)
workflow.add_node("product_agent", product_agent)
workflow.add_node("promo_agent",   promo_agent)
workflow.add_node("basic_agent",   basic_agent)

# 3. Hubungkan START ke filter_agent (selalu masuk sini dulu)
workflow.add_edge(START, "filter_agent")

# 4. Dari filter_agent, routing kondisional
workflow.add_conditional_edges("filter_agent", classify_flow)

# 5. Semua specialized agent langsung ke END
workflow.add_edge("product_agent", END)
workflow.add_edge("promo_agent",   END)
workflow.add_edge("basic_agent",   END)

# 6. Compile!
graph_app = workflow.compile()
