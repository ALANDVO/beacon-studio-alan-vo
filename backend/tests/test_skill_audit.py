"""Skill Audit Engine tests."""
import pytest
from pathlib import Path
import tempfile

from app.services.audit import (
    parse_skill_frontmatter,
    estimate_context_cost,
    check_missing_files,
    _detect_overlapping_descriptions,
    audit_skill,
    SkillFinding,
    SkillAuditResult,
)


@pytest.mark.asyncio
async def test_parse_skill_frontmatter():
    """Test YAML frontmatter parsing from SKILL.md."""
    content = """---
name: python-developer
description: A Python developer skill
allowed-tools: python pip flake8
---
Body text here"""
    result = parse_skill_frontmatter(content)
    assert result == {
        "name": "python-developer",
        "description": "A Python developer skill",
        "allowed-tools": "python pip flake8",
    }


@pytest.mark.asyncio
async def test_parse_skill_frontmatter_no_frontmatter():
    """Test parsing when no frontmatter present."""
    content = "Just plain text, no YAML frontmatter"
    result = parse_skill_frontmatter(content)
    assert result == {}


@pytest.mark.asyncio
async def test_parse_skill_frontmatter_empty():
    """Test parsing empty frontmatter."""
    content = "---\n---\nBody text"
    result = parse_skill_frontmatter(content)
    assert result == {}


@pytest.mark.asyncio
async def test_estimate_context_cost():
    """Test context cost estimation."""
    fm = {"description": "A Python developer skill", "allowed-tools": "python pip flake8"}
    body = "This is the body of the skill description."
    cost = estimate_context_cost(fm, body)
    # Verify it's a positive integer
    assert isinstance(cost, int)
    assert cost > 0


@pytest.mark.asyncio
async def test_check_missing_files():
    """Test checking for referenced files that don't exist."""
    with tempfile.TemporaryDirectory() as tmpdir:
        skill_dir = Path(tmpdir) / "test-skill"
        skill_dir.mkdir()

        # Test with existing script
        (skill_dir / "script1.py").write_text("# exists")
        fm = {"scripts": ["script1.py"]}
        missing = check_missing_files(skill_dir, fm)
        assert missing == []

        # Test with missing script - function returns full paths
        fm2 = {"scripts": ["nonexistent.py"]}
        missing2 = check_missing_files(skill_dir, fm2)
        assert len(missing2) == 1
        assert missing2[0].endswith("nonexistent.py")


@pytest.mark.asyncio
async def test_detect_overlapping_descriptions_filler():
    """Test detection of filler phrases in descriptions."""
    fm = {"description": "a tool that provides the ability to use python"}
    body = "body text"
    issues = _detect_overlapping_descriptions(fm, body)
    assert len(issues) > 0
    assert any("Filler phrase detected" in issue for issue in issues)


@pytest.mark.asyncio
async def test_detect_overlapping_descriptions_tool_overlap():
    """Test detection when description overlaps with allowed-tools."""
    fm = {"description": "python pip flake8 are the tools I use", "allowed-tools": "python pip flake8"}
    body = "body text"
    issues = _detect_overlapping_descriptions(fm, body)
    # Should detect high overlap since almost all description words are tool names
    assert len(issues) > 0


@pytest.mark.asyncio
async def test_audit_skill_missing_skill_md():
    """Test auditing a skill directory without SKILL.md."""
    with tempfile.TemporaryDirectory() as tmpdir:
        skill_dir = Path(tmpdir) / "test-skill"
        skill_dir.mkdir()
        # No SKILL.md file

        result = audit_skill(skill_dir)
        assert result.skill_name == "test-skill"
        assert result.skill_path == str(skill_dir)
        assert result.context_cost_estimate == 0
        assert len(result.missing_files) > 0
        assert "SKILL.md" in result.missing_files[0]


@pytest.mark.asyncio
async def test_audit_skill_with_valid_skill():
    """Test auditing a skill directory with valid SKILL.md."""
    with tempfile.TemporaryDirectory() as tmpdir:
        skill_dir = Path(tmpdir) / "test-skill"
        skill_dir.mkdir()
        (skill_dir / "SKILL.md").write_text(
            "---name: python-developer\ndescription: A Python developer skill\nallowed-tools: python pip flake8\n---\n"
            "This is the body of the skill. It demonstrates Python development skills."
        )

        result = audit_skill(skill_dir)
        assert result.skill_name == "python-developer"
        assert result.context_cost_estimate > 0
        assert isinstance(result.findings, list)
        assert isinstance(result.overlapping_descriptions, list)
        assert isinstance(result.vague_descriptions, list)


@pytest.mark.asyncio
async def test_audit_skill_finds_no_allowed_tools():
    """Test that missing allowed-tools produces a finding."""
    with tempfile.TemporaryDirectory() as tmpdir:
        skill_dir = Path(tmpdir) / "test-skill2"
        skill_dir.mkdir()
        (skill_dir / "SKILL.md").write_text(
            "---name: test-skill\ndescription: A test skill\n---\n"
            "This is a test skill body."
        )

        result = audit_skill(skill_dir)
        assert len(result.findings) > 0
        # Should have a finding about missing allowed-tools
        finding_codes = [f.code for f in result.findings]
        assert "SKILL-001" in finding_codes


@pytest.mark.asyncio
async def test_audit_skill_short_description():
    """Test that too-short description produces a vague finding."""
    with tempfile.TemporaryDirectory() as tmpdir:
        skill_dir = Path(tmpdir) / "test-skill3"
        skill_dir.mkdir()
        (skill_dir / "SKILL.md").write_text(
            "---name: test-skill\ndescription: short\nallowed-tools: python\n---\n"
            "Body text."
        )

        result = audit_skill(skill_dir)
        # Description is "short" which is < 50 chars, should be flagged as vague
        assert any("too short or missing" in v for v in result.vague_descriptions)
