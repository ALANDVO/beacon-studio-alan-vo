"""Company Context Pack Generator API endpoints."""

from pathlib import Path
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

from ...services.context import generate_context_pack, ContextPack


router = APIRouter(tags=["company-context-pack"])


class ContextPackAnswer(BaseModel):
    key: str
    answer: str


class ContextPackGenerate(BaseModel):
    company_name: str | None = None
    description: str | None = None
    target_market: str | None = None
    value_prop: str | None = None
    pricing: str | None = None
    competitors: str | None = None
    differentiators: str | None = None
    go_to_market: str | None = None
    team: str | None = None
    metrics: str | None = None


@router.post("/generate", response_model=dict, summary="Generate context pack from interview answers")
async def generate_context_pack_endpoint(payload: ContextPackGenerate) -> dict:
    """Generate a company context pack from guided interview answers.

    Returns the file paths written and marks any required fields that
    were not provided as unknown/unsourced.
    """
    answers: dict[str, str] = {}
    if payload.company_name is not None:
        answers["company_name"] = payload.company_name
    if payload.description is not None:
        answers["description"] = payload.description
    if payload.target_market is not None:
        answers["target_market"] = payload.target_market
    if payload.value_prop is not None:
        answers["value_prop"] = payload.value_prop
    if payload.pricing is not None:
        answers["pricing"] = payload.pricing
    if payload.competitors is not None:
        answers["competitors"] = payload.competitors
    if payload.differentiators is not None:
        answers["differentiators"] = payload.differentiators
    if payload.go_to_market is not None:
        answers["go_to_market"] = payload.go_to_market
    if payload.team is not None:
        answers["team"] = payload.team
    if payload.metrics is not None:
        answers["metrics"] = payload.metrics

    if not answers.get("company_name"):
        raise HTTPException(
            status_code=400,
            detail="company_name is required",
        )

    if not answers.get("description"):
        raise HTTPException(
            status_code=400,
            detail="description is required",
        )

    pack = generate_context_pack(answers)

    # Write to a temp/standard location
    output_dir = Path("/tmp/company_context_output")
    output_dir.mkdir(parents=True, exist_ok=True)

    written = pack.to_files(output_dir)

    return {
        "company_name": pack.company_name,
        "context_pack_name": pack.name,
        "files_written": written,
        "sections": [
            {
                "title": s.title,
                "content": s.content,
                "source": s.source,
                "is_unknown": s.is_unknown,
            }
            for s in pack.sections
        ],
    }
