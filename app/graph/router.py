"""
===============================================================================
File: router.py

Purpose
-------
This module is responsible for routing execution inside the LangGraph workflow.

Unlike traditional workflow engines where routing logic is hardcoded,
VoyageAI uses an AI-powered Supervisor Agent to decide which agent should
execute next.

The Supervisor analyzes the current TravelState and updates the
`next_agent` field.

This router simply reads that decision and returns the corresponding node
name to LangGraph.

Responsibilities
----------------
1. Read the next agent selected by the Supervisor.
2. Return the appropriate node name.
3. Provide a fallback route when no valid agent is available.

This module contains no AI reasoning.

The Supervisor Agent is solely responsible for intelligent routing.
===============================================================================
"""

from app.models.state import TravelState


class GraphRouter:
    """
    Routes execution to the next LangGraph node based on the decision made
    by the Supervisor Agent.
    """

    @staticmethod
    def get_next_node(state: TravelState) -> str:
        """
        Returns the next node that should execute.

        Parameters
        ----------
        state : TravelState
            Shared workflow state.

        Returns
        -------
        str
            Name of the next LangGraph node.
        """

        if state.next_agent is None:
            return "END"

        return state.next_agent