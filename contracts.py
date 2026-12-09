
from typing import TypedDict, List, Dict, Any


class ResearchBundle(TypedDict):
    company_id: str
    financial_data: Dict[str, Any]
    price_history: List[Dict[str, Any]]
    news_items: List[Dict[str, Any]]
    evidence: List[Dict[str, Any]]
    security_flags: List[Dict[str, Any]]


class ForecastReport(TypedDict):
    company_id: str
    direction: str
    probability: float
    horizon_days: int
    agent_reports: List[Dict[str, Any]]
    judge_reasoning: str
    evidence_ids: List[str]


class VerificationReport(TypedDict):
    company_id: str
    verified_claims: List[Dict[str, Any]]
    unsupported_claims: List[Dict[str, Any]]
    manipulation_flags: List[Dict[str, Any]]
    prompt_injection_flags: List[Dict[str, Any]]
    verification_status: str
