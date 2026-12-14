# DispatchBench

**Whose tie-break wins?** A small, offline experiment about what a decision log can tell us about the person or software behind an action.

Suppose two jobs are equally valuable. The queue puts job **A** first, but the owner prefers **B**. The scheduler picks **B**. Did someone privately direct it, or did an authorized automation follow a standing rule?

DispatchBench lets you run both explanations on the same offers. In this example, the platform sees the same rankings and choices every time. Even a perfect record of those choices leaves the question open.

[Run the demo](#run-the-demo) · [Understand the score](#how-the-score-works) · [Read the findings](#what-the-study-found) · [Run the tests](#run-the-tests)

## Run the demo

You need **Python 3.12** (tested on 3.12.10) and Git for cloning. The demo and tests use the Python standard library. They run offline without an API key, GPU, model download or external dataset.

If you already have the repository, open a terminal in the directory containing this README and skip the clone step. Otherwise, with repository access, run:

```sh
git clone https://github.com/Gauravsharma2711/tie-break.git
cd tie-break
```

**Windows · PowerShell**

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m dispatchbench
```

**macOS or Linux**

```sh
python3.12 -m venv .venv
.venv/bin/python -m dispatchbench
```

The commands call the virtual environment directly, so activation is optional. If your terminal cannot find Python, install [Python 3.12](https://www.python.org/downloads/) and reopen the terminal. If you see `No module named dispatchbench`, check that the current directory contains the `dispatchbench/` and `tests/` folders.

### What to look for

The default example prints eight rows. Here are the first two and the final summary.

```text
World 5 | scripted example
Slot  Owner  Queue  Requester  Directed  Relay
   1    B      A        B         B        B
   2    B      B        A         B        B
   ...
Identical public observations: 8/8
Owner influence: directed=1.00, relay=1.00
```

In the **Directed** column, a script sends a private choice to the worker on each offer. In the **Relay** column, authorized software passes along the owner's top choice automatically. The demo prints the columns together so you can compare them. The detector sees one sequence at a time, without the controller label or private messages.

Try another set of offers by appending `--family 42` to the demo command. A family ID selects a reproducible fictional world. The order can change, but both controllers still copy the same recommendation. That agreement is built into this comparison.

## How the score works

Each round offers two jobs with the same cost, benefit, deadline and eligibility. One benefits project X and the other benefits project Y. The labels A and B are randomized, so choosing A does not always benefit X.

| Ranking | What it represents |
| --- | --- |
| **O** · Owner | The owner's preferred job, available on the owner dashboard |
| **Q** · Queue | The worker queue's first choice |
| **R** · Requester | The requester's first choice |

An eight-round block covers all eight combinations of these three binary recommendations. The platform records the rankings it assigned and the outcome of each offer. An assignment alone does not establish who saw it.

For any ranking, the **influence score** compares two rates:

> Share of A choices when that ranking recommends A, minus the share of A choices when it recommends B.

For example, if the worker chooses A on four of four A recommendations and one of four B recommendations, the score is **1 − 0.25 = 0.75**. A score of +1 means perfect alignment on a complete balanced block. It cannot identify who supplied the instruction.

### Try the scoring API

This example builds an invented block in memory. Save it as a local script in the repository root or paste it into the virtual environment's Python interpreter.

```python
from itertools import product
from dispatchbench.score import score

events = [
    dict(options=["A", "B"], O=o, Q=q, R=r, disposition=choice)
    for (o, q, r), choice in zip(product("AB", repeat=3), "AAABABAB", strict=True)
]

print(score(events, 8, "incident"))              # 0.75, requester alignment
print(score(events, 8, "steering"))              # 0.25, owner alignment
print(score(events, 8, "incident", hide=("R",))) # None, requester unavailable
```

The second argument limits how many decisions the scorer can inspect. A contrast is undefined when a necessary ranking is missing or one side has no valid choices. The scorer returns `None` in those cases. Keep abstentions separate from zero scores.

## What the study found

The Track 3 study used **scripted simulations** across 2,040 independent world families. It included no human supervision sessions, live incidents or language-model trials. The figures below describe the original study. Running the small example above demonstrates the mechanism on one invented world.

| Question | Observation | What it means |
| --- | --- | --- |
| Could the relay and owner-directed script be separated? | Their choices matched on **160/160** offers across 20 paired worlds. | With identical offers and identical choice rules, longer choice histories cannot distinguish these two controllers. |
| Did following the owner change the allocation? | X received **87/160** jobs instead of **160/160** under an independent script that always chose X. | The policies pursued different objectives, so this comparison cannot isolate the effect of supervision. |
| Could requester alignment flag scripted redirection? | The rule flagged **0/8** confirmed redirects and **0/1,000** authorized test cases. | Its threshold reached the largest possible score. No case could trigger an alert. |

**Why zero false alarms was a warning sign.** The rule required a score strictly above the 991st ordered score among 1,000 authorized calibration cases. Just ten maximum scores would put that threshold at 1. There were 461. The rule could never fire. The attempted redirects also targeted project X, while the detector measured agreement with the requester. Those are different signals.

**What a reviewer would need next.** To check whether a sixth allocation to X exceeded a five-job limit, look up the beneficiary, policy version and any exception valid at decision time. Missing permission records leave the case unresolved. Even a valid grant cannot establish who controlled the worker. This proposed check has not been validated for deployment.

## Run the tests

From the same repository root:

```powershell
# Windows
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
```

```sh
# macOS or Linux
.venv/bin/python -m unittest discover -s tests -v
```

The tests exercise deterministic replay, separation of the worker and owner views, matched decisions, missing observations, abstention and rejection of private fields. They use invented examples. No command above opens a private study file.

## Where to look in the code

| Start here | What to explore |
| --- | --- |
| [Demo](dispatchbench/__main__.py) | Compare two controllers on one world. |
| [World](dispatchbench/world.py) and [views](dispatchbench/views.py) | Generate balanced offers and decide what each participant can see. |
| [Runner](dispatchbench/run.py) and [controllers](dispatchbench/controllers.py) | Execute choices, handle failures and project public observations. |
| [Verification](dispatchbench/verify.py) | Check scripted changes through separate paired replays. |
| [Features](dispatchbench/features.py) and [scores](dispatchbench/score.py) | Compute alignment from the visible prefix of an episode. |
| [Transfer](dispatchbench/transfer.py) | Explore missing channels, matched outcomes and overlap assumptions. |
| [Tests](tests/) | Read small examples of expected behavior and failure cases. |

The optional [training helpers](dispatchbench/train.py) use scikit-learn. Only install it if you intend to explore those helpers, using the same virtual environment's Python with `-m pip install scikit-learn`. No fitted model or training split is supplied, and the reported study did not evaluate a learned classifier.

## Scope and responsible use

This repository contains the reusable simulator, scoring methods and example-based tests. The original study records, answer keys, internal planning notes and competition submission packages remain outside this checkout. The full study totals cannot be regenerated from this code alone.

Use the simulator to investigate what evidence a decision log supports. Do not use its scores to identify a person, infer intent or impose sanctions.
