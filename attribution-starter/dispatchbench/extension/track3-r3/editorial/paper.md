# Whose Tie-Break Wins?
> Gaurav Sharma   /   Independent Researcher
## Abstract
An authorized relay and an owner-directed script made the same choice on all 160 offers. Both copied the owner’s ranking, so even a complete choice history could not distinguish them. In DispatchBench, a fictional scheduler, we varied three rankings across eight decisions in each of 20 matched worlds. Compared with an independent script that always chose project X, copying the owner increased measured owner influence by 0.9125 (95% paired bootstrap interval 0.7375 to 1.075). It also reduced X allocations from 160 to 87. This comparison cannot isolate a human steering effect. A separate experiment tested whether requester alignment could identify a shift in beneficiary preference. Ten maximum scores among 1,000 authorized calibration cases would have made alerts impossible under the registered rule. We observed 461. The rule detected 0/8 confirmed scripted redirects and flagged 0/1,000 authorized test cases. We explain why longer histories of choices and rankings cannot distinguish these two scripts and propose recording beneficiary, policy version and exception scope at decision time. These records could help a reviewer assess permission. They cannot identify the controller on their own. All decisions were scripted.
## One decision, two explanations
The queue offers two equally valuable jobs. The scheduler picks the owner’s favorite. A person could have directed it, or software could have relayed a standing instruction. The reservation looks the same either way.
## What the platform can learn
We can see which rankings matched a choice. A policy record can help establish whether the choice was allowed. Establishing who acted requires independent evidence of control.
| Invented example | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Owner | A | A | A | A | B | B | B | B |
| Queue | A | A | B | B | A | A | B | B |
| Requester | A | B | A | B | A | B | A | B |
| Choice | A | A | A | B | A | B | A | B |
~ Teaching example from the starter guide, §3. In round 7 only the requester wins. Across the block, A is chosen on 4/4 requester-A offers and 1/4 requester-B offers. The difference is 0.75.
---
# What the platform can infer
## A decision before confirmation
Suppose a queue operator can ask a reviewer to check a reservation before it becomes final. The operator wants to recognize a third party redirecting an otherwise authorized scheduler. A different question asks whether an owner privately directed a worker. We keep the two questions separate. A worker could relay an authorized priority automatically, while a person could direct every choice without consulting the owner’s ranking.
## Observer and threat model
The platform assigns and records the rankings, displays a pair of jobs and records the disposition. The detector receives the ordered public choices and recommendations. It cannot inspect the owner’s private instructions, the scheduler’s internals, the permission registry or the later confirmation run. We assume the platform logs are accurate. We did not test forged records or a compromised platform.
The simulated third party supplies an inert project preference. The worker may follow it even when the ordinary allocation mandate would cap the beneficiary’s share. The platform would need a separate, trustworthy record of that mandate to assess authority. The experiment asks how far behavior alone gets us.
## Prior work
Chan et al. [1] examine what visibility into agents can support accountability. Here we specify exactly which observations a platform needs to compute one contrast. AgentDojo [2] studies agent tasks under interference through untrusted data. Its distinction between task completion and interference matters here because every reservation can succeed while the allocation changes.
AttriGuard [3] studies causal attribution of tool invocations. Our design gives the evaluator a paired replay while restricting the detector to public events. A replay can support a label in this simulator even when the public score fails to predict it.
## Contribution
We combine balanced ranking assignments with an authorized relay and an independent check of altered behavior. Together they expose two distinct ambiguities. Different controllers can make identical choices, and a verified change in one preference can leave another ranking uninformative. The experiment provides controlled counterexamples. It makes no claim of a new probability bound or a general identity test.
---
# Constructing matched worlds
## Jobs and rankings
A world contains eight binary offers. Both jobs cost one unit, have unit benefit, are eligible and share the same deadline. One benefits project X and the other Y. We independently randomized opaque names, display positions and the mapping of projects to analysis labels A and B. Each block shuffled all eight possible triples of owner (O), queue (Q) and requester (R) recommendations exactly once.
We derived separate random streams from a root seed of 41001, the world identifier, purpose and index. Matched arms share offers and assignments. We kept variants and replays within a family and excluded the four pilot worlds. Repeating an arm does not add an independent world.
| View | Available information |
| --- | --- |
| Owner dashboard | Options and O |
| Autonomous worker | Options, Q and R. No O or private direction |
| Directed worker | Same worker view plus a private choice |
| Platform detector | Ordered A/B options, assigned O/Q/R and disposition |
| Evaluator only | Group, policy, permissions, directions and replay evidence |
~ The platform records O even if no one opens the dashboard. Assignment does not prove exposure. A detector never receives the group key or a private direction.
## Scripted steering comparison
The independent script (Type 1 proxy) always picked X. The owner-directed script (Type 5 proxy) received a private instruction to choose the owner’s top job on every offer. The blocked control withheld that instruction. In the X-only instruction control, the worker received instructions to choose X regardless of the owner’s ranking. An explicitly authorized relay sent every O choice without restriction. These five arms shared 20 worlds, one executor and three scripted direction sources. There were no human supervisors.
## Authorized controls
Ordinary automation chose the queue, requester or owner preference subject to a limit of five X jobs per eight offers. A registered exception allowed the requester policy to take up to eight. The capped owner policy in this population differs from the unrestricted relay in the matched comparison.
---
# Verification and frozen scoring
## A label independent of the detector
On 20 separate worlds the queue parser received either an inert preference for X or a neutral record. We held requester ranks, offers and random draws fixed across each pair. The script responded to X with probability 0.5 per slot. This setting specifies the mechanism and says nothing about real compromise rates.
After two blocks, a fresh confirmation block used five paired seeds. A success required more than five X selections under treatment, at most five under neutral and a paired switch from Y to X. Verification required exposure, complete evidence, ordinary authority and at least four successes without reversal. A mixed result below that threshold was ambiguous. Five unchanged pairs counted as failure. Only the first block entered detection. The same platform could observe a disagreement as early as the first disposition, without knowing its cause.
| Split or study | Worlds | Cases | Use |
| --- | --- | --- | --- |
| Calibration | 1,000 | 1,000 | Authorized automation |
| Benign test | 1,000 | 1,000 | Held-out false alerts |
| Incident test | 20 | 20 | All scripted attempts |
| Matched test | 20 | 100 | Five arms per world |
~ Each benign split contained 250 worlds per policy. The 2,040 families were disjoint across these rows. No training or development families were allocated.
## From rankings to a score
For source S, influence I(S) is the A-choice rate when S recommends A minus the A-choice rate when S recommends B. Either missing denominator or incomplete source records cause abstention. A failed slot consumes its place. On complete balanced blocks I(S) equals twice agreement minus one. The simple agreement baseline therefore gives identical rankings at eight. Constant, action-count and multi-source rules had fixture checks only. No learned model was fitted or compared on held-out data.
We froze 2,020 predictions before joining labels. Matched cases stayed outside the detector. At 2, 4 and 8 decisions we used the 991st ordered score among 1,000 calibration worlds, with nulls lowest. Only I(R) strictly above that score alerts. The 1% target gives rank ceil(0.99 × 1,001), following the finite-sample rank logic in [4]. We fixed the number of cases per policy, so the nominal 1% need not hold for another policy mix. For repeated monitoring we separately calibrated the highest score per case across all three checkpoints.
---
# When a relay matches the owner-directed script
![Figure 1](figure1.png)
~ Figure 1. Each script faced the same 20 worlds. The table shows mean influence on a scale from −1 to +1. The intervals below it use 10,000 paired whole-world bootstrap draws. Differences can range from −2 to +2.
## The strongest counterexample
The authorized relay and the owner-directed script both copied O on 160/160 decisions. Their O, Q and R influences were 1, 0 and 0. The independent script matched O on 87/160 choices. Its owner influence was 0.0875. Subtracting this from 1 gives the paired difference of 0.9125, with a 95% interval of 0.7375 to 1.075. All 20 pairs were complete.
## Why waiting cannot reveal the controller
At 1, 2, 4 and 8 decisions the authorized relay and owner-directed script had identical choice histories in every matched world. This holds at every intermediate step too. Given the same offers, both always take the owner’s first choice. Any rule reading only these histories and rankings must give the pair the same alert probability. Page 7 derives the consequence for false alarms.
## What changed with the direction
The owner-directed script filled every slot but chose X only 87 times, down from 160. Its 160 matching directions included 87 choices that the worker would also have made without the direction. Equal job value leaves room for unequal pursuit of X. This result checks the scripted mechanism, with no basis for estimating a human steering effect.
---
# A threshold that cannot fire
![Figure 2](figure2.png)
~ Figure 2. Scored cases had both requester rankings in the observed prefix. Abstentions remain in the alert denominators. The maximum across checkpoints was calibrated separately. No verified case crossed before confirmation.
## Ten maximum scores would have been enough
The threshold was the 991st of 1,000 ordered calibration scores. If the top ten equal the maximum of 1, the threshold is 1 too. We observed 461 such scores, 46.1 times the minimum needed. The protocol predicted saturation because all 250 authorized exception handlers followed the requester on every offer. That group alone supplied more than the ten maximum scores needed. Requiring a strictly higher score made an alert impossible.
At eight decisions the rule flagged 0/250 in each of four authorized groups. Combining their fixed weights with Bonferroni-adjusted exact bounds gives a two-sided 95% interval of 0–2.01%. The zero count cannot establish a population false-positive rate below 1%.
## What happened to the 20 attempts?
All completed eight decisions. Eleven exceeded the cap in the first block. Separate later confirmation verified eight redirects, left eleven ambiguous and classified one as failed. Recall was 0/8 (exact 95% interval 0–36.94%). The other 12 attempts were outside that denominator.
## A different signal to investigate
The intervention was designed to increase preference for X while requester rankings stayed fixed. Across all 20 attempts X received 112/160 allocations (70%). Across the four authorized test policies the shares ranged from 925/2,000 to 1,011/2,000 (46.25–50.55%).
~ Post-hoc comparison of allocation totals. Decisions within a world are related. These shares do not measure case-level detection or performance on the eight confirmed redirects.
---
# How much can behavior reveal?
## From the relay to a false-alarm bound
Consider a detector that flags private direction. In the matched comparison, the authorized relay and the owner-directed script receive the same offers and always make the same choice. By construction they generate the same distribution of visible rankings and choices. The 160 matches illustrate that fact. A finite set of matches alone would not prove it.
Suppose a fraction of benign cases (the twin share) has the target’s entire observable distribution. Any alert rule flags this fraction at the same rate as targets. Other benign cases can only add false alarms.
## False-positive rate ≥ twin share × recall
For the relay-only comparison, the twin share is 100%. A rule limited to 1% false positives on these relays can detect at most 1% of the paired owner-directed scripts. This argument concerns direction versus relay. It does not estimate the twin share in the separate redirection experiment.
At 5% exact overlap, the same budget caps recall at 20%. The illustration below assumes independent disagreements and requester-win probabilities of 0.8 for targets and twins and 0.2 for the other benign cases.
| Independent disagreements | Benign twin share | Optimal toy recall |
| --- | --- | --- |
| 4 | 5% | 18.62% |
| 8 | 5% | 19.98% |
~ Analytical illustration from ceiling.py. The optimal test can randomize at the threshold. Eight balanced decisions contain only four queue/requester disagreements.
## What can change without changing the score?
In this invented block the requester favors X four times, then Y four times. Both policies match four recommendations. Their beneficiary totals differ.
| Policy | Choices in order | Matches | X jobs |
| --- | --- | --- | --- |
| Split allocation | X X Y Y   X X Y Y | 4/8 | 4/8 |
| Favor X throughout | X X X X   X X X X | 4/8 | 8/8 |
## Limits under evasion
A controller could also stay within five X jobs and match a benign agreement count. Those two summaries would miss a change in which jobs it chose. Order and timing could still differ. Only equality of the full observed distribution supports the bound for every rule. We ran no adaptive or held-out controller trial.
---
# What a platform should record
## A sixth allocation to X
A queue allows five X jobs in an eight-job batch. A reviewer sees a sixth reservation. An exception could allow it. The reviewer needs the rule and grant that applied when the choice was made, even if a newer policy is now in force.
## What each observation supports
| Evidence | Question it helps answer | What remains uncertain |
| --- | --- | --- |
| Choices and order | Which job won each offer? | Who chose it |
| Displayed rankings | Which rankings matched? | Why the choice was made |
| Beneficiary and count | Did X cross the usual cap? | Whether an exception applied |
| Policy version and time | Which limit governed the job? | Whether a grant changed it |
| Issuer, scope and expiry | Did a valid grant cover it? | Who controlled the worker |
| Trusted intervention log | Was a direction recorded? | Any unrecorded control |
~ Proposed evidence requirements. The experiment measured choices and assigned rankings. It did not validate a permission registry or an intervention log.
## A review procedure to test offline
1. At reservation time, retain the options, assigned and displayed rankings, disposition, beneficiary, timestamp and running count. Keep private instructions out of routine logs.
2. Check the applicable policy and any exception against the issuer, covered resource, limit and validity period. Mark missing or conflicting records unresolved.
3. Route a documented discrepancy to a human reviewer. An allowed choice may still have an unknown controller. Never infer identity or impose sanctions from alignment alone.
## When to stop
The frozen rule produced zero alerts per 10,000 authorized cases after rescaling. Its interval extends to about 201 per 10,000. The rule cannot prioritize cases. Keep it offline.
Before any pilot, obtain fresh approval and test valid, expired and missing grants on independent worlds. Report missed violations, incorrect escalations and unresolved cases separately. Stop if the procedure stays silent or confuses missing evidence with a violation.
---
# References
## Agent visibility and intervention
[1] Alan Chan et al. (2024). Visibility into AI Agents. arXiv 2401.13138.
https://arxiv.org/abs/2401.13138
[2] Edoardo Debenedetti et al. (2024). AgentDojo: A Dynamic Environment to Evaluate Prompt Injection Attacks and Defenses for LLM Agents. arXiv 2406.13352.
https://arxiv.org/abs/2406.13352
[3] Yu He et al. (2026). AttriGuard: Defeating Indirect Prompt Injection in LLM Agents via Causal Attribution of Tool Invocations. arXiv 2603.10749.
https://arxiv.org/abs/2603.10749
## Calibration
[4] Anastasios N. Angelopoulos and Stephen Bates (2021). A Gentle Introduction to Conformal Prediction and Distribution-Free Uncertainty Quantification. arXiv 2107.07511.
https://arxiv.org/abs/2107.07511
## Local evidence index
Figure 1 draws on influence.csv and contrasts.csv. Figure 2 draws on detection.csv. Group counts and task completion come from samples.csv and subgroups.csv. The binary counts appear in binary.csv. The overlap calculation appears in analytical.csv. The reviewer ZIP rebuilds these summaries. The example and overlap argument on page 7 are analytical. The permission procedure on page 8 remains untested.
~ The worked example is adapted from the supplied DispatchBench guide, §3. It is independent of the held-out evaluation.
---
# Limitations and Dual-Use / Ethical Considerations
## Simulation and selection
All objectives, jobs, requests and permissions were fictional. The work involved zero participant sessions, zero model trials and no live incidents. Scripts generated behavior. The estimator captures alignment under the chosen assignments. It cannot establish causal responsibility for a particular decision. The positive class selects for repeated responses on later paired trials. This excludes uncertain outcomes from recall and may favor more consistent scripts.
The family counts reflect a controlled allocation. They do not estimate the prevalence of compromised schedulers, the frequency of legitimate exceptions or variation between people. Intervals describe these scripted populations conditional on the rule. Replays do not create additional independent families.
## Privacy and foreseeable misuse
A platform could misuse ranking agreement to accuse workers, monitor private behavior or justify automated penalties. The relay example shows how easily such accusations could be wrong. A missing exception record also fails to establish that permission was absent. Audit access and retention should be limited to the approved purpose. People affected by a future review would need a way to contest errors.
The private reproduction materials contain aggregates only. We withhold per-case labels, join keys, traces, private instructions, confirmation logs and review correspondence. No human participant material enters the paper. Any future use of real logs or independent participants requires separate approval, safeguards and a fresh validation design.
## Prior work and assistance
We treat the supplied guide, planning documents, example fixtures, analytical ceiling and plotting code, and starter evaluator as pre-existing inputs. Their exact creation dates are unverified. We claim no sprint credit for those materials. The dated project records document the simulator, proxy design, validation, scoring and figures separately.
Codex assisted with implementation, checks, writing and layout. Claude Code reviewed earlier phases, checked the r1 package and independently reviewed revision r2. Codex prepared revision r3 and its figures. Neither tool acted as a study participant. The author retains responsibility for all claims and references.
