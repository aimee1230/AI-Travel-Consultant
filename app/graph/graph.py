"""
===============================================================================
File: graph.py

Purpose:
--------
This file defines the LangGraph workflow used by VoyageAI.

The graph is responsible for orchestrating the execution of all AI agents.
It does not contain any business logic or AI reasoning. Instead, it acts as
the workflow engine that determines how information flows through the system.

Responsibilities
----------------
1. Initialize the LangGraph StateGraph.
2. Register all AI agents (nodes).
3. Define the workflow entry point.
4. Connect agents using edges.
5. Compile the graph into an executable workflow.

Workflow Overview
-----------------

                    User
                      │
                      ▼
              Supervisor Agent
                      │
                      ▼
           Travel Interview Agent
                      │
          ┌───────────┴────────────┐
          │                        │
     Need More Info?          Information Complete?
          │                        │
          ▼                        ▼
  Continue Interview      Destination Agent
                                   │
                                   ▼
                           Budget Agent
                                   │
                                   ▼
                            Visa Agent
                                   │
                                   ▼
                          Country Agent
                                   │
                                   ▼
                           Planner Agent
                                   │
                                   ▼
                        Final Advisor Agent
                                   │
                                   ▼
                              Final Report

NOTE
----
This class only defines the graph structure.

Individual agents are implemented separately inside the `agents/`
package. As new agents are completed, they will be registered inside
the methods below.

This separation keeps the workflow orchestration independent from the
agent implementations.
===============================================================================
"""

from langgraph.graph import StateGraph

from app.models.state import TravelState


class VoyageAIGraph:
    """
    Creates and manages the LangGraph workflow.
    """

    def __init__(self):
        """
        Initialize the workflow graph.
        """
        self.graph = StateGraph(TravelState)

    def add_nodes(self):
        """
        Register all workflow nodes.

        This method will be updated as each AI agent is implemented.

        Future Nodes
        ------------
        - Supervisor Agent
        - Interview Agent
        - Destination Agent
        - Budget Agent
        - Visa Agent
        - Country Agent
        - Planner Agent
        - Advisor Agent
        """
        pass

    def add_edges(self):
        """
        Connect all workflow nodes.

        This method will define the workflow execution path once
        all agents have been implemented.
        """
        pass

    def build(self):
        """
        Build and compile the LangGraph workflow.
        """

        self.add_nodes()
        self.add_edges()

        return self.graph.compile()