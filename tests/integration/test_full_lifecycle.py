def test_plan_is_independent_of_catalog_order(workforce_optimizer, all_roles):
    required = ["technical_strategy", "code_review", "team_management"]
    first = workforce_optimizer.optimize(required, all_roles)
    second = workforce_optimizer.optimize(required, list(reversed(all_roles)))
    assert first.coverage_score == second.coverage_score == 1
    assert [r.id for r in first.selected_roles] == [r.id for r in second.selected_roles]
    assert first.selection_reasons == second.selection_reasons
