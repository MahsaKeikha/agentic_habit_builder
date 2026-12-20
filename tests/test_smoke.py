from orchestration.orchestrator import run


def test_empty_case_does_not_release():
    result = run({})
    assert result["released"] is False
    assert result["governance"]["allowed"] is False


def test_goal_reach_the_specialist_before_review():
    sample = "Read daily"
    result = run({"goal": sample})
    assert result["goal"]["habit_goal"] == sample
    assert result["released"] is False
