"""Tests for LangGraph agent graph."""

import pytest
from src.agent.graph import create_agent_graph
from src.agent.state import AgentState


def test_create_agent_graph():
    """Test that agent graph can be created."""
    graph = create_agent_graph()
    assert graph is not None


def test_graph_has_entry_point():
    """Test that graph has an entry point."""
    graph = create_agent_graph()
    # Graph should be compilable
    compiled = graph.compile()
    assert compiled is not None


def test_initial_state():
    """Test initial state structure."""
    state = AgentState(
        messages=[],
        tools_to_use=[],
        current_task="",
        context={}
    )
    assert state["messages"] == []
    assert state["tools_to_use"] == []
    assert state["current_task"] == ""
    assert state["context"] == {}
