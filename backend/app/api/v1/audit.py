"""Skill Audit Engine API endpoints."""
from pathlib import Path
from fastapi import APIRouter, HTTPException, Path as PathParam
from fastapi.responses import JSONResponse
from pydantic import BaseModel

from ...services.audit import audit_skill, SkillAuditResult

router = APIRouter(prefix="/audit", tags=["skill-audit"])


class AuditRequest(BaseModel):
    skill_name: str | None = None
    skill_path: str | None = None


@router.post("/", response_model=SkillAuditResult, summary="Audit a skill directory")
async def audit_skill_endpoint(
    request: AuditRequest,
) -> SkillAuditResult:
    """Audit a skill directory for frontmatter, missing files, and description quality.

    Accepts a skill directory name under the configured skills root,
    or a path relative to the project root. Returns structured findings
    including context cost estimates, missing file references,
    overlapping/vague descriptions, and tool allowance gaps.
    """
    # Determine skill directory path
    skill_dir: Path

    if request.skill_path:
        skill_dir = Path(request.skill_path).resolve()
    elif request.skill_name:
        # Look under a default skills directory
        skills_root = Path("/var/lib/alan-portfolio/workspaces/alan/beacon-studio-alan-vo/skills")
        skill_dir = (skills_root / request.skill_name) if skills_root.exists() else Path(request.skill_name)
    else:
        raise HTTPException(
            status_code=400,
            detail="Either skill_name or skill_path must be provided",
        )

    if not skill_dir.exists():
        raise HTTPException(
            status_code=404,
            detail=f"Skill directory not found: {skill_dir}",
        )

    if not skill_dir.is_dir():
        raise HTTPException(
            status_code=400,
            detail=f"Path is not a directory: {skill_dir}",
        )

    result: SkillAuditResult = audit_skill(skill_dir)
    return result
