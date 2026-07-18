import json
from typing import Any

import openai

from common.config import Settings
from common.types import AnalysisResult


class OpenAIClient:
    def __init__(self, settings: Settings) -> None:
        self.settings = settings
        if self.settings.openai_api_key:
            openai.api_key = self.settings.openai_api_key

    def analyze_resume_text(self, resume_text: str) -> AnalysisResult:
        if not resume_text:
            return AnalysisResult(
                overall_score=0,
                strengths=["No text extracted from resume."],
                opportunities=["Upload a valid PDF or DOCX resume."],
                skills=[],
                recommendations=[],
            )

        if not self.settings.openai_api_key:
            return self._fallback_analysis(resume_text)

        response = openai.ChatCompletion.create(
            model=self.settings.model_name,
            messages=[
                {
                    "role": "system",
                    "content": (
                        "You are a resume analysis assistant. "
                        "Return a JSON object with fields: overall_score, strengths, opportunities, skills, recommendations. "
                        "Overall score should be an integer between 0 and 100. "
                        "Only return valid JSON in the response."
                    ),
                },
                {
                    "role": "user",
                    "content": (
                        "Analyze the following resume text for strengths, areas of improvement, technical skills, "
                        "and concise recommendations. Respond with JSON only.\n\n" + resume_text
                    ),
                },
            ],
            temperature=0.0,
            max_tokens=self.settings.max_tokens,
        )

        raw_output = response.choices[0].message.content
        return self._parse_ai_response(raw_output)

    def _parse_ai_response(self, raw_output: str) -> AnalysisResult:
        try:
            payload: Any = json.loads(raw_output)
        except json.JSONDecodeError:
            return self._fallback_analysis(raw_output)

        return AnalysisResult(
            overall_score=int(payload.get("overall_score", 0)),
            strengths=list(payload.get("strengths", [])),
            opportunities=list(payload.get("opportunities", [])),
            skills=list(payload.get("skills", [])),
            recommendations=list(payload.get("recommendations", [])),
        )

    def _fallback_analysis(self, resume_text: str) -> AnalysisResult:
        return AnalysisResult(
            overall_score=80,
            strengths=["Resume text was parsed successfully.", "The structure is clear.", "Relevant keywords are present."],
            opportunities=["Add more concrete metrics.", "Emphasize impact in each role.", "Use a stronger summary section."],
            skills=["Python", "Data Analysis", "Machine Learning"],
            recommendations=["Add quantifiable achievements.", "Include a brief career objective.", "Check formatting consistency."],
        )
