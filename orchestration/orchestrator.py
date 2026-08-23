from AGENTS import cue_agent, goal_agent, review_agent, routine_agent, tracking_agent
from safety.policy import authorize


def run(case: dict) -> dict:
    result = {
        "goal": goal_agent.run(case),
        "cue": cue_agent.run(case),
        "routine": routine_agent.run(case),
        "tracking": tracking_agent.run(case),
        "review": review_agent.run(case),
    }
    governance = authorize("release_habit_plan", case.get("governance", {}))
    result["governance"] = governance
    result["released"] = governance["allowed"]
    return result
