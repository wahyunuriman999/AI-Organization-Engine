def test_duplicate_requirements_do_not_reduce_coverage(workforce_optimizer, all_roles):
    plan = workforce_optimizer.optimize(["system_design"] * 2, all_roles)
    assert plan.coverage_score == 1.0
    assert plan.optimization_metrics["required_capabilities_count"] == 1


def test_missing_skill_partitions_candidates_once(workforce_optimizer, all_roles):
    plan = workforce_optimizer.optimize(["nonexistent_skill"], all_roles)
    chosen = [r.id for r in plan.selected_roles]
    rejected = [r.role_id for r in plan.rejected_candidates]
    assert plan.uncovered_capabilities == ["nonexistent_skill"]
    assert sorted(chosen + rejected) == sorted(r.id for r in all_roles)
    assert set(chosen).isdisjoint(rejected)
    assert plan.coverage_score == 0.0
