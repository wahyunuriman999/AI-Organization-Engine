# ==========================================
# AEGIS COGNITIVE RUNTIME PLATFORM
# PROPRIETARY AND CONFIDENTIAL
# Copyright (c) 2024-2026 Wahyu Nur Iman. 
# All rights reserved.
# ==========================================

import typer
import asyncio
from rich.console import Console
from rich.table import Table

app = typer.Typer(name='ai-org', help='AI Organization Engine CLI')
console = Console()

@app.command()
def run(objective: str = typer.Argument(..., help='Project objective')):
    '''Start a project: ai-org run "Build a REST API for todo app"'''
    console.print(f"[bold green]Starting project with objective:[/bold green] {objective}")
    # TODO: Initialize engine, run project, display results with Rich

@app.command()
def serve(port: int = 8000, host: str = '0.0.0.0'):
    '''Start the API server'''
    import uvicorn
    console.print(f"[bold blue]Starting API server on {host}:{port}[/bold blue]")
    uvicorn.run('ai_org_engine.main:app', host=host, port=port, reload=True)

@app.command()
def roles(action: str = 'list', query: str = None, department: str = None):
    '''Browse role universe: ai-org roles list, ai-org roles search "engineer"'''
    console.print(f"[bold]Role Action:[/bold] {action}")
    if action == 'list':
        table = Table(title="Roles Catalogue")
        table.add_column("ID", style="cyan")
        table.add_column("Title", style="magenta")
        table.add_column("Department", style="green")
        table.add_row("R-1", "Software Engineer", "Engineering")
        console.print(table)

@app.command()
def skills(action: str = 'list', query: str = None, category: str = None):
    '''Browse skill universe'''
    console.print(f"[bold]Skill Action:[/bold] {action}")
    
@app.command()
def status(project_id: str = typer.Argument(...)):
    '''Check project status'''
    console.print(f"Checking status for project: {project_id}")

@app.command()
def seed():
    '''Seed initial roles and skills catalogue'''
    console.print("[bold green]Seeding initial catalogue...[/bold green]")

@app.command()
def version():
    '''Show version'''
    console.print("AI Organization Engine v0.1.0")

if __name__ == "__main__":
    app()
