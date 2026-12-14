# Chen & Krajbich (2017)

**Computational modeling of epiphany learning**

Chen, W. J., & Krajbich, I. (2017). Computational modeling of epiphany learning. *Proceedings of the National Academy of Sciences*, *114*(18), 4637–4642. https://doi.org/10.1073/pnas.1618161114

2017 · peer-reviewed journal (pnas) · [DOI: 10.1073/pnas.1618161114](https://doi.org/10.1073/pnas.1618161114)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: none

Tags: eye tracking, Healthy adults, Behavioral economics / Economics

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Most players were better described by a silent accumulation of evidence that culminated in an abrupt switch to the dominant strategy and a willingness to commit to it, and gaze and pupil measures shifted around that moment in the way the insight account predicts. Learning in strategic settings need not be incremental, and voluntary commitment can be used to date the moment of insight.

**Research question (LLM generated):** Whether people discover the winning strategy in a strategic game by gradual reinforcement or by a sudden insight.

**Study focus (LLM generated):** Epiphany learning — sudden insight-driven strategy discovery in a strategic game, modeled as latent evidence accumulation rather than gradual reinforcement learning.

**Task description:** Participants repeatedly played a two-person beauty contest game (30 trials) against different opponents drawn from a database, choosing an integer from 0 to 10 with the goal of being closer to 0.9 times the average of both numbers. After each choice, participants could commit to their number for the remainder of the study for a small monetary bonus.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Self; own game outcomes (win/loss against opponent) |
| Target (learns about) | World; optimal strategy (dominant strategy of choosing 0) in the beauty contest game |
| f, model | drift diffusion or evidence accumulation |
| θ, parameters | d (evidence increment), q1 (pre-epiphany P(choose 0)), q2 (post-epiphany P(choose 0)) |
| Y, fit to | Choice behavior (probability of choosing 0 on each trial, up to commit trial) |

## Computational level

**Players:** Single agent (participant), dyadic (opponent from database; different each trial)

**Agent constellation:** Dyadic-interactive [medium confidence] (Two-person beauty-contest game: each trial's joint outcome depends on both the participant's and the opponent's simultaneous choice, matching the game-theoretic structure of a dyadic-interactive task; confidence is medium because opponents are drawn anew each trial from a static database and never adapt to this specific participant, so there is no persisting reciprocal relationship.)

**Topic (LLM generated):** Social exchange; Mentalizing and social inference; Competition; Strategic and recursive reasoning [medium confidence]

**Agent goal:**

- Action / policy: Selecting an integer 0-10 on each of 30 trials and deciding whether to commit irreversibly to that number for the rest of the study (parameters q1 before and q2 after the epiphany).
- Rule acquisition: Discovering the dominant strategy of the two-person beauty contest, i.e. that choosing 0 guarantees at least a tie regardless of the opponent's number; the model accumulates net evidence ev(t) for the rule 'choose 0' until it crosses threshold and an epiphany occurs.

**Partner type:** human (Opponents were real human choices, but replayed: on each trial the opponent's number was drawn at random from the first 20 trials of a separate database sample (n = 28) who had played each other. Participants therefore faced genuine human choices with no possibility of interaction or reputation.)

**Setting:** lab

**Stimuli:** Integers 0–10 displayed in circular arrangement, binary feedback (win/lose/tie), monetary outcomes (10 ECU per win)

**Keywords:** epiphany learning, eye tracking, pupil dilation, beauty contest, decision making

### Main results and effect sizes

- 53% (K-S) or 66% (model comparison) of subjects classified as epiphany learners
- Commit-to-0 subjects' dwell time on 0 positively correlated with model-estimated evidence ev(t-1) (P < 0.001); this effect was significantly smaller for commit > 0 subjects (P < 0.001)
- Refixation in first 3 trials correlated with commit timing for commit-to-0 group (r, P = 0.006) but not commit > 0 (P = 0.282)
- Dwell time on "yes" button jumped significantly more at commit trial for commit-to-0 vs commit > 0 subjects (14% difference, P = 0.04)
- Commit-to-0 subjects looked significantly more at game outcome approaching commit trial (P = 0.003); commit > 0 subjects looked more at opponent's choice (P = 0.026)
- Pupil dilation positively correlated with prediction error for commit-to-0 subjects (P = 0.001); only marginally for commit > 0 (P = 0.056)
- EL model outperformed RL model for commit-to-0 subjects (mean BIC: EL = 109.94 vs RL = 173.63 for base models; Table S1)
- No formal effect sizes (d, r², etc.) reported; results presented as regression coefficients with p-values

**Effect sizes:**

- LOW confidence — no formal effect sizes reported; only p-values and regression coefficients

### Source and target

| Role | Coded value |
|---|---|
| Source type | self [non-social] |
| Source content | outcome (win/loss feedback from game) [non-social] |
| Target type | world (optimal strategy/dominant strategy in the game) [non-social] |
| Target content | action/policy (choosing 0 as the dominant strategy) [non-social] |

## Algorithmic level

**Winning model:** Epiphany Learning (EL) model — sequential-sampling/random-walk: ev(t) = ev(t-1) + d × (-1)^I(t), where I(t) = 1 if negative evidence, 0 otherwise; epiphany occurs when ev(t) >= 1. Pre-epiphany choice probability of 0 = q₁; post-epiphany = q₂. (3 params: d, q₁, q₂)

**Family:** drift diffusion or evidence accumulation

**Family, as the paper names it (from the paper):** Sequential-sampling model / random walk (evidence accumulation to threshold)

**Class:** Evidence accumulation / threshold-based learning

**MB / MF / Bayesian:** MF

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- d: evidence increment per trial (0 to 1); free parameter
- q₁: pre-epiphany probability of choosing 0; free parameter
- q₂: post-epiphany probability of choosing 0; free parameter
- RL alternative: λ (sensitivity/temperature), φ (discount factor for attraction, 0 to 1), A₁(0) (initial attraction for non-0 choices)  No social parameters — evidence accumulation is based on own outcomes only.

**Update rule (LLM generated):**

```text
ev(t) = ev(t − 1) + d × (−1)^{I(t)}, where I(t) = 1 if evidence at trial t is negative, 0 otherwise, and ev(0) = 0; an epiphany occurs at trial t if and only if ev(t) ≥ 1 (Results, 'Epiphany learning model', p. 2)
```

**Social term (LLM generated):**

```text
No social parameter. The sign of the evidence is set by the game outcome against the opponent: 'if x(t) ∈ X_0 and she wins/ties the game, or x(t) ∈ X_1 and she loses the game, then she receives positive evidence, in this case supporting the strategy "choose 0." In all other cases she receives negative evidence' (Results, p. 2)
```

**Social parameter(s):** None. The model contains no explicitly social parameters; evidence accumulation is driven by own win/loss outcomes.

### Model comparison

- 1. EL base model (___
- no extensions) — 3 params (d, q₁, q₂)
- BIC comparison
- 2. EL with generalization (G__) — 4 params (d, q₁, q₂, K)
- BIC
- 3. EL with negative epiphanies (_N_) — 3 params
- BIC
- 4. EL with any epiphany (__A) — 4 params (d, q₁, q₂, c)
- BIC
- 5. EL GN_ — 4 params
- BIC
- 6. EL GNA — 5 params
- BIC (only for commit > 0)
- 7. EL _NA — 4 params
- BIC (only for commit > 0)
- 8. EL G_A — 5 params
- BIC
- 9. RL base model (___
- experience-weighted attraction) — 3 params (λ, φ, A₁(0))
- BIC
- 10. RL with generalization (G__) — 4 params
- BIC
- 11. RL with any epiphany (__A) — 4 params
- BIC
- 12. RL G_A — 5 params
- BIC

**Comparison metric:** BIC (Bayesian Information Criterion); also negative log-likelihood reported per subject (Table S8). K-S test used separately to identify change points.

**Fitting method:** Individual-level fit (maximum likelihood estimation per subject, using quasi-Newton method with 165 starting points for EL and 572 for RL)

**Fitted data:** Choice behavior (probability of choosing 0 on each trial, up to commit trial)

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | Yes |
| 3. Simulate, simulate, simulate | No |
| 4. Fit the parameters | Yes |
| 5. Check parameter recovery | No |
| 6. Check model recovery | No |
| 7. Fit real data and compare models | Yes |
| 8. Validate the winning model | Partial |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | Partial |

## Implementation level

**fMRI model type:** none

**Analysis type:** N/A (no neuroimaging)

**Contrasts:**

- N/A (no neuroimaging)

**Key regions:** N/A (eye-tracking study, no brain imaging)

### Peak coordinates (MNI)

N/A — no neuroimaging

## Study methodology, limitations and future directions

**Study design:** experiment (two-person beauty-contest game with a dominant strategy and an option to commit; eye-tracking and pupillometry (within-subject))

**Field of study:** Behavioral economics / Economics

**Method:** Behavioral + eye-tracking (fixation patterns and pupil dilation)

**Population:** undergraduates

**Sample size:** N = 59 (undergraduates, Ohio State University); additional N = 28 for database generation experiment. No age range reported.

**Publication type:** peer-reviewed journal (pnas)

**Preregistered:** Not reported

**Role of modeling:** characterization (EL vs RL model fit classified commit-to-0 subjects as epiphany learners, and the model's accumulated evidence tracked their gaze and pupil signatures, distinguishing them from commit>0 control subjects.)

**Code / repository:** not reported

**Limitations (from the paper):**

- It remains to be seen how well the model will generalize to other settings"
- "not all learning can be classified as EL"
- "it remains to be seen what makes different problems more or less amenable to EL"
- the RL model presented is simple and "there are certainly more sophisticated RL models in the literature

**Future directions (from the paper):**

- Our results suggest several ways in which it may be possible to distinguish legitimate epiphanies from false epiphanies, and it will be interesting in future work to explore applications of these findings (e.g., principal-agent problems and education).
- Of course, it remains to be seen how well the model will generalize to other settings.
- It remains to be seen what makes different problems more or less amenable to epiphany learning, although one obvious criterion is the presence of an optimal strategy.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: partly; context: social |
| Algorithmic | general; source+target |
| Neural | no imaging |

---

Study ID `a9848c84183aa4aea_s1` · [Open this study on the review website](../index.html#paper/chen2017a)
