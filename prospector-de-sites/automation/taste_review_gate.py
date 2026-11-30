"""Structural evidence for actual external GPT-Taste use; never a synthetic judge."""
from pathlib import Path
from component_research import file_ref

ADAPTER=Path(__file__).resolve().parents[1]/"skills/engine-c-taste-adapter/SKILL.md"
MODE="engine-c-design-agnostic-v1"
DECISIONS={
    "INDEPENDENT_DESIGN_DIRECTION":{"PASS","PASS_AFTER_DIRECTION_CHANGE"},
    "BROWSER_VISUAL_AND_INTERACTIONS":{"PASS","PASS_AFTER_CHANGES"},
}

def taste_read(record):
    if not isinstance(record,dict) or record.get("mode")!=MODE:
        raise ValueError("Current GPT-Taste read and design-agnostic adapter required")
    skill=file_ref(record.get("skill"))
    if skill.name.lower()!="skill.md" or skill.parent.name.lower()!="gpt-taste":
        raise ValueError("Actual external gpt-taste/SKILL.md required")
    if file_ref(record.get("adapter")).resolve()!=ADAPTER.resolve():
        raise ValueError("Current canonical Engine C taste adapter required")
    return record

def review(record,stage):
    if not isinstance(record,dict):
        raise ValueError("Independent GPT-Taste review required")
    taste_read(record.get("tasteRead"))
    if record.get("decision") not in DECISIONS[stage]:
        raise ValueError("GPT-Taste decision missing or blocked")
    file_ref(record.get("reviewEvidence"))
