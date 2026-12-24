import json
from typer.testing import CliRunner
from ai_org_engine import cli


def test_plan_round_trip(tmp_path, monkeypatch):
    monkeypatch.setattr(cli, "STORE", tmp_path)
    runner = CliRunner()
    result = runner.invoke(cli.app, ["run", "API", "-c", "system_design"])
    assert result.exit_code == 0, result.output
    plan = json.loads(result.stdout)
    assert plan["coverage"] == 1 and plan["selected"]
    saved = runner.invoke(cli.app, ["status", plan["project_id"]])
    assert json.loads(saved.stdout) == plan
    assert runner.invoke(cli.app, ["status", "../unknown"]).exit_code != 0
