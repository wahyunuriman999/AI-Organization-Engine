# ==========================================
# AEGIS COGNITIVE RUNTIME PLATFORM
# PROPRIETARY AND CONFIDENTIAL
# Copyright (c) 2024-2026 Wahyu Nur Iman. 
# All rights reserved.
# ==========================================

import json
import re
from pathlib import Path

import typer

from .roles.catalogue import get_all_roles
from .skills.catalogue import get_all_skills
from .core.workforce_optimizer import WorkforceOptimizer

app = typer.Typer(name="ai-org", help="Plan a workforce using the local role catalogue.")
STORE = Path.home() / ".ai-org" / "plans"


@app.command()
def run(objective: str, capability: list[str] = typer.Option(None, "--capability", "-c")):
    """Build and save a local staffing plan. Repeat -c to specify capabilities."""
    from uuid import uuid4
    roles = get_all_roles()
    terms = set(re.findall(r"[a-z0-9]+", objective.lower()))
    available = {cap for role in roles for cap in role.capabilities}
    required = capability or sorted(
        cap for cap in available if set(re.findall(r"[a-z0-9]+", cap.lower())) <= terms
    )
    if not required:
        raise typer.BadParameter("No matching capability. Try -c system_design or see ai-org roles.")
    result = WorkforceOptimizer().optimize(required, roles)
    project_id = uuid4().hex
    plan = dict(project_id=project_id, objective=objective, status="planned",
                capabilities=required, coverage=result.coverage_score,
                selected=[r.id for r in result.selected_roles],
                reasons=result.selection_reasons, missing=result.uncovered_capabilities,
                authority_gaps=result.authority_gaps, risk_gaps=result.risk_gaps)
    STORE.mkdir(mode=0o700, parents=True, exist_ok=True)
    payload = json.dumps(plan, indent=2, ensure_ascii=False)
    with (STORE / (project_id + ".json")).open("x", encoding="utf8") as out:
        out.write(payload)
    typer.echo(payload)


@app.command()
def status(project_id: str):
    """Show a saved local staffing plan."""
    path = STORE / (project_id + ".json")
    if not re.fullmatch("[a-f0-9]{32}", project_id) or not path.is_file():
        raise typer.BadParameter("Unknown plan ID")
    typer.echo(path.read_text(encoding="utf8"))


@app.command()
def serve(port: int = 8000, host: str = "127.0.0.1"):
    import uvicorn
    uvicorn.run("ai_org_engine.main:app", host=host, port=port)


def browse(rows, action, query, group):
    if action not in ("list", "search") or (action == "search" and not query):
        raise typer.BadParameter("Use list or search QUERY")
    for key, name, section, caps in rows:
        line = "\t".join([key, name, section, ", ".join(caps)])
        if group and group.casefold() != section.casefold():
            continue
        if not query or query.casefold() in line.casefold():
            typer.echo(line)


@app.command()
def roles(action: str = typer.Argument("list"), query: str = typer.Argument(None), department: str = None):
    browse(((r.id, r.title, r.department, r.capabilities) for r in get_all_roles()), action, query, department)


@app.command()
def skills(action: str = typer.Argument("list"), query: str = typer.Argument(None), category: str = None):
    browse(((s.id, s.name, s.category, s.capabilities_provided) for s in get_all_skills()), action, query, category)


@app.command()
def seed():
    """Load and validate both startup registries in this process."""
    from .roles.role_registry import RoleRegistry
    from .skills.skill_registry import SkillRegistry
    for registry, entries in [(RoleRegistry(), get_all_roles()), (SkillRegistry(), get_all_skills())]:
        for entry in entries:
            registry.register(entry)
        typer.echo(f"{type(registry).__name__}: {len(entries)}")


@app.command()
def version():
    from importlib.metadata import version as installed_version
    typer.echo(installed_version("ai-org-engine"))


if __name__ == "__main__":
    app()
