from typing import IO

from common.config import Settings
from common.types import AnalysisResult
from models.openai_client import OpenAIClient
from pipeline.resume_parser import extract_text_from_resume


class ResumeProcessor:
    def __init__(self, settings: Settings) -> None:
        self.settings = settings
        self.ai_client = OpenAIClient(settings=settings)

    def analyze_resume(self, resume_file: IO[bytes]) -> AnalysisResult:
        resume_text = extract_text_from_resume(resume_file, filename=getattr(resume_file, 'name', 'resume'))
        return self.ai_client.analyze_resume_text(resume_text)
