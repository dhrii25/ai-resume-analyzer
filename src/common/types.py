from dataclasses import dataclass
from typing import List


@dataclass
class AnalysisResult:
    overall_score: int
    strengths: List[str]
    opportunities: List[str]
    skills: List[str]
    recommendations: List[str]
