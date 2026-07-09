"""
===============================================================================
File: requests.py

Purpose:
--------
This file contains all request models used throughout the VoyageAI system.

Request models define the information entering the application from the user,
frontend, or API. They represent the traveler's input before any AI agent
begins processing.

These models are intentionally designed with optional fields because VoyageAI
collects information through a conversation rather than requiring users to fill
out a complete form at once.

As the Travel Interview Agent interacts with the user, these models are
gradually populated until enough information is available for the remaining
agents to generate a travel plan.

This file contains only data models.

No business logic, API calls, or AI reasoning should be implemented here.
===============================================================================
"""

from enum import Enum
from typing import List, Optional

from pydantic import BaseModel, Field


# ---------------------------------------------------------------------------
# ENUMS
# ---------------------------------------------------------------------------

class TravelStyle(str, Enum):
    """Preferred travel style."""

    BUDGET = "budget"
    MID_RANGE = "mid_range"
    LUXURY = "luxury"
    ADVENTURE = "adventure"
    FAMILY = "family"
    BUSINESS = "business"
    SOLO = "solo"


class WeatherPreference(str, Enum):
    """Preferred weather conditions."""

    COLD = "cold"
    WARM = "warm"
    HOT = "hot"
    SNOW = "snow"
    RAINY = "rainy"
    MILD = "mild"
    NO_PREFERENCE = "no_preference"


class MessageRole(str, Enum):
    """Role of a message inside the conversation."""

    USER = "user"
    ASSISTANT = "assistant"
    SYSTEM = "system"


# ---------------------------------------------------------------------------
# CONVERSATION
# ---------------------------------------------------------------------------

class ConversationMessage(BaseModel):
    """
    Represents a single message exchanged during the conversation.
    """

    role: MessageRole
    content: str


# ---------------------------------------------------------------------------
# TRAVELER INFORMATION
# ---------------------------------------------------------------------------

class TravelerInformation(BaseModel):
    """
    Basic information about the traveler.

    These values are collected gradually by the Interview Agent.
    """

    departure_country: Optional[str] = None
    departure_city: Optional[str] = None

    destination_country: Optional[str] = None
    destination_city: Optional[str] = None

    number_of_travelers: Optional[int] = Field(
        default=None,
        ge=1,
        description="Number of people traveling."
    )

    travel_duration_days: Optional[int] = Field(
        default=None,
        ge=1,
        description="Total number of travel days."
    )

    travel_month: Optional[str] = None


# ---------------------------------------------------------------------------
# USER PREFERENCES
# ---------------------------------------------------------------------------

class TravelPreferences(BaseModel):
    """
    Stores user travel preferences.
    """

    budget: Optional[float] = Field(
        default=None,
        ge=0,
        description="Maximum travel budget."
    )

    budget_currency: Optional[str] = "USD"

    weather_preference: Optional[WeatherPreference] = None

    travel_style: Optional[TravelStyle] = None

    interests: List[str] = Field(
        default_factory=list,
        description="Examples: beaches, hiking, museums, food, shopping."
    )

    preferred_hotel_rating: Optional[int] = Field(
        default=None,
        ge=1,
        le=5
    )


# ---------------------------------------------------------------------------
# MAIN REQUEST MODEL
# ---------------------------------------------------------------------------

class TravelRequest(BaseModel):
    """
    Complete request entering the VoyageAI workflow.

    This model is passed into the LangGraph workflow and is progressively
    enriched as more information is collected.
    """

    session_id: str

    current_user_message: str

    traveler: TravelerInformation = Field(
        default_factory=TravelerInformation
    )

    preferences: TravelPreferences = Field(
        default_factory=TravelPreferences
    )

    conversation_history: List[ConversationMessage] = Field(
        default_factory=list
    )