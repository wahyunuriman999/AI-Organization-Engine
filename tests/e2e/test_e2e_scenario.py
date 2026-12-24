from ai_org_engine.memory.institutional import InstitutionalMemory


def test_team_plan_survives_project_recall(workforce_optimizer, all_roles):
    plan = workforce_optimizer.optimize(["technical_strategy", "system_design"], all_roles)
    assert plan.coverage_score == 1
    assert plan.leadership_role in plan.selected_roles
    assert plan.uncovered_capabilities == []
    memory = InstitutionalMemory()
    outcome = "Cloud strategy assigned to " + plan.leadership_role.id
    memory.learn_from_project("proj_saas", {"strategic_patterns": [outcome]})
    matches = memory.get_relevant_for_objective("cloud strategy")
    assert [(m.project_id, m.content) for m in matches] == [("proj_saas", outcome)]
