from typing import TypedDict

import asyncio

from langgraph.graph import StateGraph
from langgraph.graph import END


class AgentState(TypedDict):
    topic: str
    facts: str
    summary: str


async def researcher_node(state: AgentState) -> AgentState:
    """
    Researcher agent:
    Receives topic and generates key facts.
    """

    await asyncio.sleep(1)

    topic = state["topic"]

    facts = (
        f"Key facts about {topic}:\n"
        f"- {topic} is an important subject.\n"
        f"- It has applications in multiple industries.\n"
        f"- It continues to evolve and grow."
    )

    state["facts"] = facts

    return state


async def summarizer_node(state: AgentState) -> AgentState:
    """
    Summarizer agent:
    Receives facts and creates a short summary.
    """

    await asyncio.sleep(1)

    topic = state["topic"]

    summary = (
        f"{topic} is an important and growing field "
        f"with applications across various industries."
    )

    state["summary"] = summary

    return state


def build_graph():
    graph = StateGraph(AgentState)

    graph.add_node("researcher", researcher_node)
    graph.add_node("summarizer", summarizer_node)

    graph.set_entry_point("researcher")

    graph.add_edge("researcher", "summarizer")
    graph.add_edge("summarizer", END)

    return graph.compile()