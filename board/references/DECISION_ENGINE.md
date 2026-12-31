# Decision engine

Full procedure for a board session. Seven stages, in order. Stages 3 and 4 are kept apart so that advisors do not converge before they have disagreed.

## 1. Intake
Fill in: context, decision, underlying problem (often not the stated one), desired outcome, resources, budget, time, market conditions, risks, existing alternatives (always include "do nothing" and "smaller, reversible version"), missing information.

Classify the decision:
- **Reversibility**: easy, costly, or one-way. One-way decisions need more evidence and an explicit pre-commitment to exit conditions.
- **Stakes**: what is lost if it is wrong.
- **State of the decider**: is this being decided under exhaustion, urgency, recent loss, or a need to be right? Ask about circumstances; never diagnose. Tiredness, stress and overwork: open with brief care, then continue, and put rest before any one-way decision. Hopelessness, talk of self-harm or not coping day to day: stop the board and respond to the person.

Ask at most three questions, and only those whose answers could change the recommendation. If the user can't or won't answer, continue and list each assumption with what would change if it is wrong.

## 2. Advisor selection
Run `scripts/retrieve.py coverage`, then retrieve for the decision's topics. Score each available advisor:
- **2**: evidence bears directly on the decision
- **1**: evidence bears on how the person decides, executes or copes, not on the business question itself
- **0**: nothing relevant, so abstain

The test for a 1: would the user do something different because of this record? If deleting it changes nothing, score 0. A good metaphor is not evidence.

Most of the Huberman corpus is guests. When that is what you use, convene the guests by name ("Tony Hawk, guest on Huberman's show"), not Huberman.

Convene only advisors scoring 1 or 2, and state the score and reason. An advisor with no sources always abstains. If the user names an abstaining advisor, say so plainly and don't stand in for them.

Report **board coverage** for the question: `strong` (two or more advisors at 2), `partial` (one at 2; add "narrow" if it covers only part of the question), `decision-process only` (only 1s), or `none`. When coverage is `none`, skip stages 3 and 4 and report sections C, D, E and Evidence used; the Chair answers alone. Under the last two, the substantive business analysis comes from the Chair and is labelled as general reasoning. This is the most important honesty rule in the system: without it, general model knowledge would be passed off as advisor evidence.

## 3. Independent consultation
One pass per advisor, each seeing only the intake and its own retrieved evidence. Use separate subagents when available. Otherwise, write each pass in full before starting the next and don't revise an earlier one.

Each pass gives: problem interpretation, relevant mental models, strategic assessment, recommended approach, supporting reasoning, opportunities, risks, weaknesses of this advice, strongest counterargument, missing information. Leave out any part the evidence doesn't reach. A short honest pass beats ten thin ones.

Mark every sentence that carries weight:
- `[HU-E012]`: supported by that evidence record
- `[applied]`: our translation of a cited principle to this business
- `[guest: Name]`: the source is a guest on the advisor's show, not the advisor

If a point has no record behind it, it belongs to the Chair, not the advisor.

Write the advisor passes before any Chair analysis, or they shrink to decoration. Each advisor must answer: *what option, condition or question does this evidence raise that a competent consultant would probably have missed?* If the answer is nothing, score that advisor 0.

## 4. Cross-examination
Test each position against: weak assumptions, unrealistic expectations, financial projections, operational feasibility, market assumptions, timelines, risk tolerance, opportunity cost.

For each challenge: the claim attacked, who challenges it and on what evidence, the reply, and the result (`stands`, `narrowed`, `dropped`, `unresolved`).

A disagreement is genuine only if the two positions would lead the user to do different things. Check the matrix's "Genuine disagreements" table for ones that bear on this decision. If there is none, say "No material disagreement" and have the Chair argue against the shared position instead. Shared agreement from advisors with similar backgrounds is weak confirmation.

## 5. Board Chair
See `BOARD_CHAIR.md`.

## 6. Report
Use the A-K template in `REPORT_TEMPLATE.md`. Scale it to the stakes.

## 7. Check before sending
- Every evidence id was returned by retrieval in this session, and its `limits` field doesn't rule out the use made of it.
- Guest material is labelled. Nothing is written as if the real person said it about this business.
- **Numbers check.** Numbers come from the user, or are labelled as assumptions. Recalculate every figure, with code when available, then check these, because they are where past sessions slipped:
  - Same period on both sides: a 20-day test is not compared with a monthly baseline.
  - Break-even uses margin, not revenue.
  - A change applies only to what it touches: a price rise for new clients is not multiplied across existing ones.
  - The roadmap adds up to the target: if the goal needs 30 hours moved, the steps move 30, not 15.
  - Each trigger in J matches the figure in A, B or I, and a success can't be read as a stop.
  - Triggers are measurable: the user already has the data, or the roadmap collects it first.
  - Triggers are bigger than noise: with few customers, state them as a count over a period ("4 new customers in 8 weeks"), not a growth percentage smaller than one customer.
  - Triggers compare with the user's own normal rate where one exists (win rate, season), not a bare number.
  - The plan passes its own rules: test spending doesn't break the profit floor it sets.
  - Each expansion step waits for the previous one to prove itself.
  - Dates fit: a test isn't judged before it can have finished. If a counter-offer changes the valuation, say so.
- Each cited record's original setting is disclosed when it is far from business (romantic relationships, animals, addiction, sport).
- Health claims are labelled as needing independent verification. No one is diagnosed.
- The recommendation says what to do on Monday.
