"""
===============================================================================
File: state.py

Purpose:
--------
This file defines the shared state object used throughout the VoyageAI
application.

TravelState is the central memory of the LangGraph workflow.

Every AI agent receives the current TravelState, performs its task, updates the
relevant fields, and returns the updated state back to the graph.

Instead of agents directly communicating with one another, they communicate
through this shared state.

Example Workflow
----------------

User
    │
    ▼
TravelRequest
    │
    ▼
Travel Interview Agent
    │
    ▼
TravelState (updated)
    │
    ▼
Destination Agent
    │
    ▼
TravelState (updated)
    │
    ▼
Budget Agent
    │
    ▼
TravelState (updated)
    │
    ▼
Planner Agent
    │
    ▼
Final Advisor Agent

This file contains only the workflow state.

No business logic or AI reasoning should be implemented here.
===============================================================================
"""

from typing import List, Optional

from pydantic import BaseModel, Field

from app.models.requests import TravelRequest
from app.models.responses import (
    InterviewResponse,
    DestinationRecommendation,
    BudgetBreakdown,
    VisaInformation,
    FlightRecommendation,
    HotelRecommendation,
    WeatherForecast,
    CountryInformation,
    TravelItinerary,
    FinalTravelReport,
)


class TravelState(BaseModel):
    """
    Shared workflow state passed between all LangGraph agents.
    """

    # =========================================================================
    # USER INPUT
    # =========================================================================

    request: TravelRequest

    # =========================================================================
    # AGENT OUTPUTS
    # =========================================================================

    interview: Optional[InterviewResponse] = None

    destination: Optional[DestinationRecommendation] = None

    budget: Optional[BudgetBreakdown] = None

    visa: Optional[VisaInformation] = None

    flights: List[FlightRecommendation] = Field(default_factory=list)

    hotels: List[HotelRecommendation] = Field(default_factory=list)

    weather: Optional[WeatherForecast] = None

    country: Optional[CountryInformation] = None

    itinerary: Optional[TravelItinerary] = None

    final_report: Optional[FinalTravelReport] = None

    # =========================================================================
    # WORKFLOW STATE
    # =========================================================================

    current_agent: Optional[str] = None

    next_agent: Optional[str] = None

    workflow_status: str = "initialized"

    completed_agents: List[str] = Field(default_factory=list)

    failed_agents: List[str] = Field(default_factory=list)

    error_message: Optional[str] = None

    # =========================================================================
    # EXECUTION METADATA
    # =========================================================================

    iteration_count: int = 0

    max_iterations: int = 20