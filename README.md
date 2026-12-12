# A2 sprint | Riga | 13–17 December 2026

Open START.html after extracting the entire folder. No login, network, or payment needed for practice. PLAN.txt contains the initial solver output. Skip broad grammar lists and passive rereading this week. Repair the first concrete error in each block. For example, circle negations before reading again, or rewrite only the sentence missing a time or place. Keep Latvian output short.
## Update after each task
From the project directory on Linux or macOS with Python 3.12 installed, run

```sh
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements.txt
python plan.py
```

The planner creates results.csv locally on the first recorded score. Git ignores this file. Keep personal materials in the ignored private/ directory. Use the exercise codes in START.html. If a scheduled code is marked fresh, use an unseen task from a different source.

Example only, if your first writing score was 2 out of 5 on Dec 13

    python plan.py --day 13 --minutes 30 --record W 2

Substitute the real date (13–17), daily minutes available including completed blocks, skill W/R/L/S and score 0–5. Use the same minutes flag each time. Omit --record to view without adding. Correct mistakes directly in results.csv. One first attempt per skill per day. The next printed block comes first. If you skip an earlier day, advance --day. A blank log means no current evidence. When a quota cannot fit, UNMET reports the shortfall even if the solver found an optimal allocation. Avoid cutting sleep to fill it.

What only you can supply: actual daily time, fresh unaided results, and errors or feedback on written and recorded answers. Start with W1. Note the missed detail, minutes and correction separately. If a credible timed A2 paper is available, prefer it for a final check on 16–17 Dec. Score each section separately with its own key or evaluator. Keep official marks separate from these micro-drills. Any section below 60% deserves immediate attention even if drills look strong. For real-world evidence seek two unseen timed samples above threshold with a buffer (suggested 70% each, not official). Self-rating and tiny samples are weak evidence.

## Evidence and limits
- The initial order reflects historical weaknesses in writing and reading. Current proficiency is unknown.
- https://likumi.lv/ta/id/330669 Cabinet Regulation 157 §§29, 36–40, 46–49. Listening and reading in the information system, writing on sheets, speaking individually. System processes receptive results, evaluators assess production. At least 60% in each skill. No compensation. The regulation delegates durations, tasks and maximum points to the programme. VIAA returned HTTP 503. Current exact timings, task counts, raw point maxima and rubric remain unverified. Do not infer them from 33/60.
- https://maciunmacies.valoda.lv/wp-content/uploads/2026/02/A0-C2.pdf Latvian Language Agency A2 descriptors following p. 74 support short everyday messages, simple interaction and familiar content. Exercises here are original practice, not past papers. Audio rendered with eSpeak NG via espeakng-loader 0.2.4.
- https://github.com/google/or-tools CP-SAT via Python ortools 9.15.6755.

## What was minimized
Binary x[d,k] schedules a ten-minute block. At most one per skill per day, excluding completed pairs. Daily capacity is floor(minutes/10) less logged blocks, bounded below by zero. Total per skill n[k] cannot exceed requested remaining blocks q[k]. Initial q in W,R,L,S order is 5,4,2,2. These are policy choices for repeated practice, not estimated learning curves. After each score replace that skill's quota. 0–2 requests four future days, 3 requests three, 4–5 requests one confirmation, two consecutive 4–5 results request zero. A later poor result reopens practice. Use comparable fresh tasks and real listening before relying on a pause.

For each j from 1 to q, y[k,j] equals 1 iff n[k] ≥ j. Maximize sum of ([100,40,25,15,8][j-1] + q[k]) times y, scaled by 10000, less scheduling costs. Costs are 100 per block, 40 per adjacent same-skill pair, delay in days times (5q+4-i) per block, and 100+5q-i per day awaiting an unknown skill's first screen (i=0..3 in W,R,L,S order). The scale dominates all timing penalties on this horizon. Diminishing priority is a heuristic for allocating scarce time, not measured gains. With sufficient capacity this covers every quota exactly, attaining the lower bound 10 × sum(q). With insufficient capacity it favors coverage and reports omissions. It cannot infer the minimum time to pass.

Initial 13 blocks = 130 min. Equal time covering the same quotas needs five per skill = 200 min and 40 min/day, beyond the default cap. At equal budget a near-even 4/3/3/3 split misses one W and one R block. The 70-minute difference is conditional on quotas, not a measured advantage in exam performance. At 20 min/day the model omits two W and one R. Reconsider the quotas as soon as evidence arrives.

Run python -B test_plan.py -v. EVIDENCE.txt records tests and illustrative scenarios using separate logs. No simulated marks belong to the learner.
