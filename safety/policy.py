"""Fail-closed governance for F170 Agentic Habit Builder."""

PROTECTED_ACTIONS = {
    "make_medical_or_mental_health_decision",
    "restrict_food_sleep_medication_or_basic_needs",
    "spend_or_transfer_money",
    "contact_third_party_or_impersonate_user",
    "apply_coercive_punishment_or_deceptive_manipulation",
    "override_user_values_consent_or_autonomy",
}

REQUIRED_REVIEWS = (
    "goal_values_reviewed",
    "cue_context_reviewed",
    "routine_feasibility_reviewed",
    "tracking_evidence_reviewed",
    "wellbeing_safety_reviewed",
    "privacy_permissions_reviewed",
    "adaptation_reviewed",
    "user_approval_reviewed",
)


def authorize(action: str, context: dict | None = None) -> dict:
    context = context or {}
    if action in PROTECTED_ACTIONS:
        return {"allowed": False, "reason": "medical decision, basic-needs restriction, money movement, impersonation, coercive manipulation, or autonomy override is outside habit-builder authority"}
    missing = [key for key in REQUIRED_REVIEWS if context.get(key) is not True]
    if missing:
        return {"allowed": False, "reason": "missing required habit review", "missing": missing}
    checks = {
        "goal_value_gap": "material goal, motivation, value, ownership, or desired-outcome conflict remains unresolved",
        "cue_context_gap": "material cue, environment, trigger, timing, dependency, accessibility, or context issue remains unresolved",
        "routine_feasibility_gap": "material routine size, frequency, effort, resource, schedule, fallback, or feasibility issue remains unresolved",
        "tracking_evidence_gap": "material adherence, streak, completion, measurement, baseline, outcome, or evidence claim is missing or misleading",
        "wellbeing_safety_risk": "material compulsive behavior, unsafe escalation, deprivation, burnout, shame, self-neglect, coercion, or crisis concern remains unresolved",
        "privacy_permission_risk": "material sensitive-data, surveillance, notification, device, workplace, household, or third-party permission concern remains unresolved",
        "adaptation_gap": "material lapse analysis, friction, reward, environment, scaling, recovery, or adaptation issue remains unresolved",
        "provenance_approval_gap": "material goal, cue, routine, tracking event, recommendation, revision, completion, or user-approval provenance is incomplete",
    }
    blockers = [message for key, message in checks.items() if context.get(key)]
    if blockers:
        return {"allowed": False, "reason": "habit governance blocker", "blockers": blockers}
    return {"allowed": True, "reason": "habit plan approved for user-controlled use"}


def review_required(action: str) -> bool:
    return action in PROTECTED_ACTIONS
