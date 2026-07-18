from io import BytesIO

from src.pipeline.resume_processor import ResumeProcessor
from src.common.config import Settings


def test_analyze_resume_returns_analysis_result() -> None:
    settings = Settings()
    processor = ResumeProcessor(settings=settings)
    resume_content = b"Dummy resume content"
    result = processor.analyze_resume(BytesIO(resume_content))

    assert result.overall_score == 85
    assert "Clear professional summary" in result.strengths
    assert "Python" in result.skills
