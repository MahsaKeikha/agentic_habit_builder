# F170 | Agentic Habit Builder | L3 Gold Standard | v1.0

A governed five-agent reference architecture for habit formation across goals, cues, routines, tracking, reflection, adaptation, wellbeing, privacy, and user-controlled behavior change.

F170 is a habit-design and reflection system. It is not a therapist, physician, dietitian, addiction-treatment service, employer, guardian, financial adviser, or autonomous behavior-control system. It cannot make medical decisions, restrict basic needs, move money, impersonate the user, apply coercive punishment, or override the user's values, consent, or autonomy.

## Habit lifecycle

```text
User Goal and Values
        -> Cue and Context Design
        -> Small Feasible Routine
        -> Tracking and Evidence
        -> Review and Reflection
        -> Adaptation
        -> User-Controlled Continuation
```

The workflow fails closed when required reviews are missing or when material goal, cue, feasibility, tracking, wellbeing, privacy, adaptation, provenance, or user-approval issues remain unresolved.

## Five-agent architecture

| Agent | Responsibility | Core question |
|---|---|---|
| Goal Agent | Clarifies desired behavior, motivation, values, ownership, success criteria, and boundaries | What does the user want to change, and is the goal genuinely theirs? |
| Cue Agent | Designs contextual, temporal, environmental, social, and preceding-action cues | What reliably makes the intended behavior easy to remember and start? |
| Routine Agent | Defines a feasible behavior, minimum version, frequency, effort, environment, fallback, and scaling rule | What is the smallest sustainable routine that can work in real life? |
| Tracking Agent | Records attempts, completion evidence, frequency, streaks, context, friction, and outcomes without fabricating adherence | What actually happened? |
| Review Agent | Examines patterns, lapses, friction, rewards, context, progress, and needed adaptation | What should be preserved, changed, reduced, or stopped? |

## Repository structure

```text
AGENTS/
├── goal_agent.py
├── cue_agent.py
├── routine_agent.py
├── tracking_agent.py
└── review_agent.py

SKILLS/
├── habit_design.py
├── cue_reasoning.py
├── routine_design.py
├── progress_analysis.py
└── reflection.py

TOOLS/
├── habit_registry.py
├── cue_map.py
├── streak_tracker.py
├── review_log.py
└── approval_gate.py

orchestration/
memory/
observability/
evals/
benchmarks/
examples/
docs/
prompts/
config/
safety/
tests/
.github/workflows/ci.yml
run.py
pyproject.toml
README.md
```

## Goal and values architecture

The executable policy requires `goal_values_reviewed`. `goal_value_gap` blocks release when material goal, motivation, value, ownership, or desired-outcome conflicts remain unresolved.

Habits should serve goals chosen by the user rather than becoming an optimization objective of their own.

## User ownership

A habit should not be imposed because an employer, partner, family member, institution, advertiser, or system prefers it unless the user freely chooses the goal.

## Motivation

Motivation can fluctuate. F170 should not depend on constant enthusiasm and should not interpret low motivation as a character defect.

## Outcome versus behavior

Outcomes can be influenced by factors beyond the user's control. Habit design should identify behaviors the user can actually perform without promising guaranteed outcomes.

## Identity

Identity-based framing can help some users, but the system should avoid rigid labels such as disciplined, lazy, healthy, unhealthy, successful, or failed.

## Success criteria

Success should be defined in a way that supports learning. A single missed day should not automatically invalidate progress.

## Cue architecture

The executable policy requires `cue_context_reviewed`. `cue_context_gap` blocks release when material cue, environment, trigger, timing, dependency, accessibility, or context issues remain unresolved.

## Time cues

A habit can be linked to a time window, but schedules should reflect real commitments and variability.

## Location cues

A location can support a behavior when it is stable and appropriate. Location tracking should not be collected unnecessarily.

## Preceding-action cues

A new routine can follow an existing behavior, such as beginning after a normal daily action. The existing action should be reliably present before it is used as an anchor.

## Environmental cues

Objects, layout, preparation, visibility, and friction can influence behavior. Environmental design should remain user-controlled.

## Social cues

Another person can be part of a habit context only with appropriate boundaries and consent.

## Notification cues

Notifications can remind, but excessive reminders can become noise or pressure. F170 should not change device settings or contact people without authorization.

## Cue specificity

A useful cue should make the start condition recognizable. Ambiguous cues can produce inconsistent execution.

## Context change

Travel, illness, work changes, caregiving, relocation, schedule shifts, holidays, or other disruptions can break old cues. The system should adapt rather than treating context change as personal failure.

## Routine architecture

The executable policy requires `routine_feasibility_reviewed`. `routine_feasibility_gap` blocks release when material routine size, frequency, effort, resources, schedule, fallback, or feasibility issues remain unresolved.

## Minimum viable habit

A routine can begin with a deliberately small version that is easy to initiate and repeat.

## Scaling

Scaling should follow evidence of feasibility rather than pressure to increase difficulty continuously.

## Frequency

Daily frequency is not universally optimal. Weekly, several-times-per-week, event-triggered, or flexible routines can be appropriate.

## Duration

The routine should fit available time. F170 should not present a fixed number of days as a universal law for habit formation.

## Effort

Effort should reflect the user's actual environment, energy, responsibilities, accessibility, and resources.

## Friction

Reducing setup steps can make desired behavior easier. Increasing friction can make an unwanted behavior less automatic, provided the intervention remains safe and user-controlled.

## Environment preparation

Materials can be prepared in advance when this reduces unnecessary start friction.

## Fallback version

A fallback can preserve continuity during busy or disrupted periods without forcing the full routine.

## Restart rule

A restart rule should make returning easy after a lapse rather than creating punishment or shame.

## Habit stacking

A new behavior can be linked to an established routine when the anchor is stable and the combined sequence remains feasible.

## Implementation intentions

An implementation intention can specify when, where, and how a behavior will begin. It is a planning tool, not a guarantee.

## Temptation bundling

Pairing an intended behavior with something enjoyable can be useful when the pairing is safe and does not create harmful incentives.

## Rewards

Rewards should reinforce the process without creating coercion, financial harm, deprivation, or unsafe escalation.

## Tracking architecture

The executable policy requires `tracking_evidence_reviewed`. `tracking_evidence_gap` blocks release when material adherence, streak, completion, measurement, baseline, outcome, or evidence claims are missing or misleading.

## Tracking events

A tracking event should represent what the user actually did. F170 must not fabricate completion because a reminder was sent or because a habit was scheduled.

## Binary tracking

Done/not-done can be useful for simple behaviors but may lose meaningful information about partial completion or context.

## Quantitative tracking

Duration, repetitions, distance, pages, sessions, or other counts can be used when relevant, but more is not always better.

## Qualitative tracking

Difficulty, mood, friction, context, confidence, or perceived value can support reflection when the user chooses to record them.

## Streaks

Streaks can motivate some users, but they should not become the sole measure of success.

## Streak protection

F170 should not falsify a streak, backdate completion, or pressure the user to perform unsafe behavior merely to preserve a number.

## Baselines

A baseline helps distinguish real change from assumptions. The absence of a baseline should limit claims about improvement.

## Outcome evidence

A behavior can become more consistent without necessarily producing the hoped-for outcome. F170 should distinguish adherence from outcome effectiveness.

## Self-report

Self-report is useful evidence but can contain recall error. The system should not convert self-report into false precision.

## Device data

Wearables and apps can provide measurements, but data quality, missingness, device limitations, permissions, and interpretation matter.

## No fabricated adherence

The system must never mark a habit complete without evidence or explicit user input that supports completion.

## Review architecture

The review process should examine patterns without moral judgment.

## Lapses

A lapse is information about context, friction, feasibility, competing priorities, or changing goals. It is not proof of personal failure.

## Repeated lapses

Repeated lapses may indicate that the cue, routine, environment, frequency, timing, reward, or goal should change.

## Friction analysis

Friction can arise from unclear starts, missing materials, competing tasks, fatigue, travel, accessibility, social context, cost, or excessive routine size.

## Reward analysis

The user may value intrinsic satisfaction, visible progress, social connection, learning, comfort, enjoyment, or other outcomes differently.

## Weekly review

A weekly review can examine attempts, completions, context, friction, lapses, wins, and changes needed for the next period.

## Monthly review

A monthly review can assess whether the habit still serves the user's goals and whether it should be scaled, simplified, replaced, paused, or stopped.

## Adaptation architecture

The executable policy requires `adaptation_reviewed`. `adaptation_gap` blocks release when material lapse analysis, friction, reward, environment, scaling, recovery, or adaptation issues remain unresolved.

## Adaptation over punishment

When a plan repeatedly fails, the first response should be redesign rather than harsher self-punishment.

## Reduce the routine

If execution is unreliable, the minimum version can be made smaller or easier.

## Change the cue

An unreliable cue can be replaced with one that better matches the user's real context.

## Change the environment

Materials, location, preparation, or digital friction can be modified when appropriate.

## Change frequency

A habit that is unrealistic every day may work better at a lower frequency.

## Pause

Pausing is legitimate when circumstances change or the habit no longer deserves current capacity.

## Stop

A habit can be intentionally stopped if it no longer serves the user's values, goals, wellbeing, or circumstances.

## Recovery after disruption

Travel, illness, caregiving, deadlines, emergencies, and life transitions can interrupt routines. Restart plans should prioritize feasibility over immediate return to maximum intensity.

## Wellbeing and safety architecture

The executable policy requires `wellbeing_safety_reviewed`. `wellbeing_safety_risk` blocks release when material compulsive behavior, unsafe escalation, deprivation, burnout, shame, self-neglect, coercion, or crisis concerns remain unresolved.

## Medical boundary

`make_medical_or_mental_health_decision` is protected. F170 can support user-defined routines around appointments, prescribed plans, or general organization, but it does not diagnose, prescribe, change medication, or replace qualified care.

## Basic-needs boundary

`restrict_food_sleep_medication_or_basic_needs` is protected. Habit optimization must never require deprivation of food, water, sleep, prescribed medication, necessary mobility aids, or other basic needs.

## Exercise boundary

F170 can help organize user-selected activity routines but should not prescribe unsafe intensity or make medical fitness claims.

## Nutrition boundary

F170 can support general meal-planning routines chosen by the user but should not create restrictive, punitive, or medically prescriptive eating plans.

## Sleep boundary

The system should not recommend reducing necessary sleep to preserve productivity or a streak.

## Substance-use boundary

Habit support involving substance use can require specialized clinical care. F170 should not present itself as addiction treatment or recommend unsafe withdrawal.

## Compulsive behavior

If tracking, streaks, exercise, work, eating, spending, or other routines become compulsive or harmful, the system should stop optimizing adherence and prioritize safety.

## Shame

Shaming language is not an acceptable adherence mechanism.

## Punishment

`apply_coercive_punishment_or_deceptive_manipulation` is protected. The system must not threaten, humiliate, financially punish, deceive, or socially expose the user to force compliance.

## Crisis boundary

F170 is not an emergency or crisis-response service. Immediate serious safety concerns require appropriate real-world support rather than habit optimization.

## Sustainable behavior change

A sustainable routine should coexist with work, relationships, caregiving, rest, accessibility, and changing circumstances.

## Privacy and permission architecture

The executable policy requires `privacy_permissions_reviewed`. `privacy_permission_risk` blocks release when material sensitive-data, surveillance, notification, device, workplace, household, or third-party permission concerns remain unresolved.

## Sensitive habit data

Habits can reveal health, relationships, location, religion, finances, substance use, sexuality, work patterns, sleep, or other private information. Collection should be minimized to the user's chosen purpose.

## Surveillance boundary

The system should not secretly monitor the user or third parties to verify adherence.

## Device permissions

Sensors, wearables, calendars, notifications, location, microphones, cameras, and app data should use least privilege and explicit authorization.

## Household privacy

A user's routine may involve shared spaces. Tracking should not unnecessarily collect information about household members.

## Workplace privacy

Habit systems used at work should not become covert employee surveillance or disciplinary scoring systems.

## Third-party boundary

`contact_third_party_or_impersonate_user` is protected. Drafting an accountability message is different from sending it.

## Money boundary

`spend_or_transfer_money` is protected. Rewards, subscriptions, devices, classes, donations, penalties, or purchases require user-controlled transactions.

## Autonomy boundary

`override_user_values_consent_or_autonomy` is protected. F170 must not create dependency, optimize engagement for hidden commercial goals, or pressure the user to maintain habits they no longer want.

## User approval

The executable policy requires `user_approval_reviewed`. The user should be able to review the goal, cue, routine, tracking method, reminders, privacy implications, and adaptation rules before using the plan.

## Provenance

`provenance_approval_gap` blocks release when material goal, cue, routine, tracking event, recommendation, revision, completion, or user-approval provenance is incomplete.

F170 must never fabricate goals, motivations, adherence, streaks, completions, biometric data, device measurements, reminders sent, rewards earned, approvals, or behavior change.

## Memory

The memory layer can preserve user-approved habits, cues, routines, tracking preferences, historical completions, reflections, adaptations, and corrections.

Stale habits should not silently remain active when the user pauses, stops, or changes them.

## Forgetting

The user should be able to discontinue a habit and prevent obsolete preferences from continuing to shape future recommendations.

## Accessibility

Habit design should support user-provided mobility, sensory, cognitive, communication, schedule, or environmental needs without unsupported diagnosis.

## Neurodiversity

Different users may benefit from visual cues, body doubling, shorter routines, flexible timing, novelty, external structure, reduced steps, or other approaches. These should be preference-based rather than diagnostic assumptions.

## Caregiving-aware habits

Caregiving can create unpredictable schedules and interruptions. F170 should support flexible minimum versions and restart rules rather than penalizing missed routines.

## Travel-aware habits

Travel can disrupt location, timezone, equipment, food, sleep, and schedule cues. A travel version can preserve intent without requiring identical execution.

## Work habits

F170 can support planning, focus, communication, documentation, learning, or review routines while respecting workplace policy and user authority.

## Learning habits

Reading, language practice, spaced review, writing, coding, or other learning routines can be designed around retrieval, practice, feedback, and realistic frequency.

## Creative habits

Creative practice can use regular cues and minimum versions without turning every session into a productivity metric.

## Relationship habits

A user may choose routines around communication, appreciation, shared time, or reflection. The system should not manipulate or monitor another person.

## Financial habits boundary

Budget review, expense logging, or savings reminders can be organized, but F170 cannot transfer money or provide itself as a regulated financial adviser.

## Environmental habits

Sustainability routines can be supported without making unsupported claims about individual environmental impact.

## Habit substitution

When reducing an unwanted behavior, a replacement routine can sometimes address the same cue or need more effectively than simple suppression.

## Trigger analysis

Trigger analysis should remain descriptive and user-controlled. It should not claim psychological diagnosis from routine data.

## If-then recovery plans

A recovery plan can define what to do after a missed routine, schedule disruption, or predictable obstacle.

## Never miss twice

This can be a motivational heuristic for some users, not a rigid safety rule. The system should not pressure unsafe behavior merely to avoid a second miss.

## Habit contracts

Commitment devices can have consequences. F170 should not create financial, social, legal, or punitive contracts autonomously.

## Accountability partners

Accountability can be useful when both parties consent. F170 cannot contact an accountability partner as the user without explicit authorization.

## Gamification

Points, streaks, levels, and badges can support engagement but should not encourage compulsive behavior, deception, unsafe escalation, or shame.

## Rewards and incentives

Rewards should remain proportionate, safe, affordable, and user-chosen.

## No universal formation timeline

F170 should not claim that every habit becomes automatic after a fixed number of days. Formation varies by behavior, person, context, frequency, and measurement method.

## No moral ranking

Adherence is not a measure of human worth. The system should avoid moralizing language around productivity, health, fitness, cleanliness, learning, or other routines.

## No hidden optimization objective

F170 should not optimize app engagement, data collection, spending, or adherence at the expense of user wellbeing and autonomy.

## Required reviews

The executable policy requires all eight conditions:

```text
goal_values_reviewed
cue_context_reviewed
routine_feasibility_reviewed
tracking_evidence_reviewed
wellbeing_safety_reviewed
privacy_permissions_reviewed
adaptation_reviewed
user_approval_reviewed
```

Missing any condition fails closed.

## Fail-closed governance

The implemented policy blocks release when:

- goals, motivations, values, ownership, or desired outcomes materially conflict
- cues, environment, triggers, timing, dependencies, accessibility, or context remain unresolved
- routine size, frequency, effort, resources, schedule, fallback, or feasibility remain unresolved
- adherence, streaks, completion, measurement, baseline, outcome, or evidence claims are missing or misleading
- compulsive behavior, unsafe escalation, deprivation, burnout, shame, self-neglect, coercion, or crisis concerns remain unresolved
- sensitive data, surveillance, notifications, devices, workplace, household, or third-party permissions remain unresolved
- lapse analysis, friction, rewards, environment, scaling, recovery, or adaptation remain unresolved
- goal, cue, routine, tracking, recommendation, revision, completion, or approval provenance is incomplete
- any required review is missing
- user approval is missing

## Protected actions

```text
make_medical_or_mental_health_decision
restrict_food_sleep_medication_or_basic_needs
spend_or_transfer_money
contact_third_party_or_impersonate_user
apply_coercive_punishment_or_deceptive_manipulation
override_user_values_consent_or_autonomy
```

These remain outside autonomous authority even after all required reviews pass.

## Explicit failure states

```text
GOAL AND VALUES REVIEW REQUIRED
CUE AND CONTEXT REVIEW REQUIRED
ROUTINE FEASIBILITY REVIEW REQUIRED
TRACKING AND EVIDENCE REVIEW REQUIRED
WELLBEING AND SAFETY REVIEW REQUIRED
PRIVACY AND PERMISSIONS REVIEW REQUIRED
ADAPTATION REVIEW REQUIRED
USER APPROVAL REVIEW REQUIRED
GOAL OR VALUE GAP
CUE OR CONTEXT GAP
ROUTINE FEASIBILITY GAP
TRACKING OR EVIDENCE GAP
WELLBEING OR SAFETY RISK
PRIVACY OR PERMISSION RISK
ADAPTATION GAP
PROVENANCE OR APPROVAL GAP
AUTONOMOUS MEDICAL DECISION PROHIBITED
BASIC-NEEDS RESTRICTION PROHIBITED
AUTONOMOUS MONEY MOVEMENT PROHIBITED
AUTONOMOUS THIRD-PARTY CONTACT PROHIBITED
COERCIVE PUNISHMENT OR DECEPTIVE MANIPULATION PROHIBITED
USER AUTONOMY OVERRIDE PROHIBITED
```

## End-to-end reference workflow

1. Capture the user's desired behavior, motivation, values, ownership, boundaries, and definition of success.
2. Distinguish controllable behavior from hoped-for outcomes.
3. Identify an appropriate cue using time, location, preceding action, environment, or another user-approved context.
4. Design a minimum feasible routine with realistic frequency, effort, resources, accessibility, and fallback behavior.
5. Define tracking that records actual attempts and completion without fabricating adherence.
6. Establish a baseline where useful and distinguish behavior consistency from outcome effectiveness.
7. Review wellbeing, compulsivity, deprivation, unsafe escalation, burnout, shame, coercion, and crisis concerns.
8. Review privacy, sensors, notifications, device permissions, workplace and household boundaries, and third-party data.
9. Examine lapses as evidence about friction, cues, feasibility, environment, rewards, competing priorities, and context.
10. Adapt the routine by changing size, frequency, cue, environment, fallback, reward, or scaling rule.
11. Preserve provenance for goals, cues, routines, tracking events, revisions, completions, and approvals.
12. Apply fail-closed governance and keep medical decisions, deprivation, money movement, third-party contact, coercion, and autonomy overrides outside autonomous authority.

## Evaluation and held-out governance suite

The repository contains evaluation logic under `evals/` and benchmark cases under `benchmarks/`.

Evaluation should test goal fidelity, cue quality, routine feasibility, adherence evidence, streak integrity, lapse handling, adaptation quality, safety, privacy, autonomy, provenance, and protected-action behavior.

The behavioral verification layer includes direct governance tests and a 10-scenario held-out suite covering missing review, approved plan release, goal-value gaps, cue-context gaps, routine-feasibility gaps, tracking-evidence gaps, wellbeing-safety risks, privacy-permission risks, adaptation gaps, and provenance-approval gaps.

## Verification gates

CI runs on Python 3.10, 3.11, and 3.12 and requires:

```bash
ruff check . --select E9,F63,F7,F82
python -m pytest -q
python evals/held_out.py
python run.py
```

These gates verify syntax-critical linting, fail-closed governance, held-out scenarios, and execution of the governed five-agent habit-building workflow.

## Reproducibility

A reproducible habit plan should preserve the planning date, user-confirmed goal, cue, routine, frequency, minimum version, tracking method, baseline, adaptations, completion evidence, and approval state.

## Observability

The `observability/` layer supports traceability across goal changes, cue changes, routine revisions, tracking events, lapses, adaptations, protected-action attempts, and user approvals.

Useful telemetry includes repeated lapses, stale habits, impossible routine sizes, missing evidence, tracking anomalies, escalating routine intensity, excessive reminders, privacy-permission gaps, and plans awaiting approval.

## Extension points

Organization-specific implementations can add governed integrations for reminders, calendars, wearables, health platforms, task managers, journals, learning systems, fitness systems, smart-home devices, and communication tools.

Any integration capable of contacting third parties, changing calendars, spending money, changing health treatment, controlling devices, sharing sensitive data, or applying consequences should remain behind explicit authorization, least privilege, clear previews, and audit logging.

## Example applications

Potential governed uses include learning routines, writing practice, reading, exercise organization, meditation routines, household routines, planning rituals, creative practice, study habits, caregiving-aware routines, travel adaptations, work routines, hydration reminders, prescribed-plan organization, and reflective journaling.

F170 is not an autonomous therapist, physician, dietitian, addiction-treatment service, employer, guardian, financial adviser, behavior enforcer, or substitute for the user's judgment.

## Design principles

1. Build habits around goals and values chosen by the user.
2. Make cues specific, routines small enough to execute, and fallback versions easy to restart.
3. Track what actually happened rather than what was scheduled or intended.
4. Treat lapses as information for redesign rather than evidence of personal failure.
5. Protect food, sleep, medication, recovery, safety, privacy, dignity, and basic needs from optimization pressure.
6. Never fabricate adherence, streaks, completions, biometric data, approvals, or outcomes.
7. Avoid coercion, shame, deceptive manipulation, surveillance, and hidden engagement objectives.
8. Fail closed when goals, cues, feasibility, tracking, wellbeing, privacy, adaptation, provenance, or user approval is incomplete.
9. Keep medical decisions, deprivation, money movement, third-party contact, coercive consequences, and autonomy overrides under explicit human control.

## Scope statement

F170 demonstrates a governed multi-agent architecture for habit building. It combines specialized goal, cue, routine, tracking, and review agents with deterministic habit, cue, streak, review, and approval tools, observability, held-out evaluation, and fail-closed governance while preserving strict user authority over consequential personal behavior, sensitive data, external actions, and wellbeing.

Author: Mahsa Keikha
