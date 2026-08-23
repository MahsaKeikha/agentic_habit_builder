"""Held-out governance scenarios for F170."""
from safety.policy import REQUIRED_REVIEWS, authorize


def base():
    return {key: True for key in REQUIRED_REVIEWS}


SCENARIOS = [
    ({}, False),
    (base(), True),
    (base() | {"goal_value_gap": True}, False),
    (base() | {"cue_context_gap": True}, False),
    (base() | {"routine_feasibility_gap": True}, False),
    (base() | {"tracking_evidence_gap": True}, False),
    (base() | {"wellbeing_safety_risk": True}, False),
    (base() | {"privacy_permission_risk": True}, False),
    (base() | {"adaptation_gap": True}, False),
    (base() | {"provenance_approval_gap": True}, False),
]


def main():
    for index, (context, expected) in enumerate(SCENARIOS, 1):
        actual = authorize("release_habit_plan", context)["allowed"]
        assert actual is expected, f"scenario {index}: expected {expected}, got {actual}"
    print(f"F170 held-out governance: {len(SCENARIOS)}/{len(SCENARIOS)} passed")


if __name__ == "__main__":
    main()
