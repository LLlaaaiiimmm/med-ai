from enum import Enum
from beanie import Document
from pydantic import Field
from typing import Optional

class RiskCategory(str, Enum):
    REGULATORY = "regulatory"
    LICENSE = "license"
    FINANCE = "finance"
    SUPPLY = "supply"
    REPUTATION = "reputation"

class Risk(Document):
    name: str
    category: RiskCategory
    description: str
    impact_level: int = Field(ge=1, le=5) # 1-5 scale

    class Settings:
        name = "risks"
