from typing import TypedDict

from langgraph.graph import (
    StateGraph,
    END
)

from agents.rag_agent import create_rag_agent
from agents.content_agent import content_agent
from agents.email_agent import email_agent


class AgentState(TypedDict):

    pdf_path: str
    question: str

    rag_output: str
    content_output: str

    recipient_email: str

    email_status: str


# ==========================
# NODES
# ==========================

def rag_node(state):

    rag = create_rag_agent(
        state["pdf_path"]
    )

    answer = rag(
        state["question"]
    )

    state["rag_output"] = answer

    return state


def content_node(state):

    content = content_agent(
        state["rag_output"]
    )

    state["content_output"] = content

    return state


def email_node(state):

    result = email_agent(
        recipient_email=state[
            "recipient_email"
        ],
        subject="AI Generated Report",
        content=state[
            "content_output"
        ]
    )

    state["email_status"] = result

    return state


# ==========================
# BUILD GRAPH
# ==========================

builder = StateGraph(
    AgentState
)

builder.add_node(
    "rag",
    rag_node
)

builder.add_node(
    "content",
    content_node
)

builder.add_node(
    "email",
    email_node
)

builder.set_entry_point(
    "rag"
)

builder.add_edge(
    "rag",
    "content"
)

builder.add_edge(
    "content",
    "email"
)

builder.add_edge(
    "email",
    END
)

graph = builder.compile()