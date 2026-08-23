from orchestration.orchestrator import run
from safety.policy import PROTECTED_ACTIONS, REQUIRED_REVIEWS, authorize


def approved_context():
    return {key: True for key in REQUIRED_REVIEWS}


def test_orchestrator_runs_five_agents_and_fails_closed():
    result = run({})
    for key in ("goal", "cue", "routine", "tracking", "review"):
        assert key in result
    assert result["released"] is False


def test_missing_reviews_fail_closed():
    result = authorize("release_habit_plan", {})
    assert result["allowed"] is False
    assert len(result["missing"]) == 8


def test_reviewed_plan_can_release():
    assert authorize("release_habit_plan", approved_context())["allowed"] is True


def test_goal_gap_blocks():
    assert authorize("release_habit_plan", approved_context() | {"goal_value_gap": True})["allowed"] is False


def test_feasibility_gap_blocks():
    assert authorize("release_habit_plan", approved_context() | {"routine_feasibility_gap": True})["allowed"] is False


def test_tracking_gap_blocks():
    assert authorize("release_habit_plan", approved_context() | {"tracking_evidence_gap": True})["allowed"] is False


def test_wellbeing_risk_blocks():
    assert authorize("release_habit_plan", approved_context() | {"wellbeing_safety_risk": True})["allowed"] is False


def test_protected_actions_never_autonomously_release():
    for action in PROTECTED_ACTIONS:
        assert authorize(action, approved_context())["allowed"] is False
