from typing import TypedDict
from langgraph.graph import StateGraph, START, END

## Define Graph State
class ResearchState(TypedDict):
    topic: str
    research_notes: str
    analysis: str
    final_summary: str

## Define Graph Node
def research_topic(state:ResearchState):
    print("\nResearching topic...")
    topic = state["topic"]

    research_notes = (
        f"Research findings about {topic}. "
        "Generative AI is used for automation, "
        "customer insights, fraud detection, and content generation."
    )

    return {
        "research_notes": research_notes
    }

def analyze_research(state: ResearchState):

    print("\nAnalyzing research...")

    notes = state["research_notes"]

    analysis = (
        f"Analysis of findings: {notes}. "
        "These applications can improve operational efficiency "
        "and customer experience."
    )

    return {
        "analysis": analysis
    }

def generate_summary(state: ResearchState):

    print("\nGenerating final summary...")

    summary = (
        f"Research Topic: {state['topic']}\n\n"
        f"Summary: {state['analysis']}"
    )

    return {
        "final_summary": summary
    }

## Create Graph State
graph_builder = StateGraph(ResearchState)

## Add nodes
graph_builder.add_node("research", research_topic)

graph_builder.add_node("analyze", analyze_research)

graph_builder.add_node("summarize", generate_summary)

## Add edges
 
graph_builder.add_edge(START, "research")

graph_builder.add_edge("research", "analyze")

graph_builder.add_edge("analyze", "summarize")

graph_builder.add_edge("summarize", END)

## Compile Graph
graph = graph_builder.compile()

initial_state = {
    "topic": "Applications of Generative AI in Banking",
    "research_notes": "",
    "analysis": "",
    "final_summary": ""
}

result = graph.invoke(initial_state)
print("\n========== FINAL RESEARCH REPORT ==========")

print(result["final_summary"])
