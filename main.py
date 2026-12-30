from typing import TypedDict
from langgraph.graph import StateGraph, START, END
from langchain_groq import ChatGroq
import os
from dotenv import load_dotenv
load_dotenv()

if not os.getenv("GROQ_API_KEY"):
    raise ValueError("GROQ_API_KEY is missing from .env")

groq_api_key = os.getenv("GROQ_API_KEY")

llm = ChatGroq(model = "openai/gpt-oss-20b",
               temperature= 0.7,
               api_key= groq_api_key)


## Define Graph State
class ResearchState(TypedDict):
    topic: str
    research_notes: str
    analysis: str
    final_summary: str

## Define Graph Node
def research_topic(state: ResearchState):

    print("\nResearching topic using Groq...")

    topic = state["topic"]

    prompt = f"""
    You are an AI research assistant.

    Research the following topic:

    {topic}

    Provide:
    1. Introduction
    2. Key applications
    3. Important examples
    4. Potential business impact

    Use clear and simple language.
    Do not invent statistics or citations.
    """

    response = llm.invoke(prompt)

    return {
        "research_notes": response.content
    }


def analyze_research(state: ResearchState):

    print("\nAnalyzing research using Groq...")

    notes = state["research_notes"]

    prompt = f"""
    You are a research analyst.

    Analyze the following research findings:

    {notes}

    Explain:
    1. Key observations
    2. Business opportunities
    3. Challenges
    4. Future possibilities

    Keep the analysis structured and concise.
    """

    response = llm.invoke(prompt)

    return {
        "analysis": response.content
    }

def generate_summary(state: ResearchState):

    print("\nGenerating final summary using Groq...")

    prompt = f"""
    You are a professional research report writer.

    Research topic:
    {state["topic"]}

    Research findings:
    {state["research_notes"]}

    Analysis:
    {state["analysis"]}

    Generate a final research report containing:

    1. Research Topic
    2. Introduction
    3. Key Findings
    4. Business Opportunities
    5. Challenges
    6. Conclusion

    Use clear headings and professional language.
    """

    response = llm.invoke(prompt)

    return {
        "final_summary": response.content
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

user_keywords = ["good bye", "exit", "bye bye"]

while True:

    user_topic = input("\nProvide the research topic (or type exit): ")

    # Check exit condition
    if user_topic.lower().strip() in user_keywords:
        print("Exiting Research Agent. Goodbye!")
        break

    initial_state = {
        "topic": user_topic,
        "research_notes": "",
        "analysis": "",
        "final_summary": ""
    }

    # Execute LangGraph
    result = graph.invoke(initial_state)

    print("\n========== FINAL RESEARCH REPORT ==========")
    print(result["final_summary"])