"""Tests for agent tools."""

import pytest
from src.agent.tools import create_tools


def test_create_tools():
    """Test that tools can be created."""
    tools = create_tools()
    assert isinstance(tools, list)
    assert len(tools) > 0


def test_tools_have_names():
    """Test that all tools have names."""
    tools = create_tools()
    for tool in tools:
        assert hasattr(tool, "name")
        assert isinstance(tool.name, str)
        assert len(tool.name) > 0


def test_tools_have_descriptions():
    """Test that all tools have descriptions."""
    tools = create_tools()
    for tool in tools:
        assert hasattr(tool, "description")
        assert isinstance(tool.description, str)
        assert len(tool.description) > 0
