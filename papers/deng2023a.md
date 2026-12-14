# Deng et al. (2023)

**Dissociated modulations of intranasal vasopressin on prosocial learning between reward-seeking and punishment-avoidance**

Deng, G., Ai, H., Qin, L., Xu, J., Feng, C., & Xu, P. (2023). Dissociated modulations of intranasal vasopressin on prosocial learning between reward-seeking and punishment-avoidance. *Psychological Medicine, 53*, 5415–5427. https://doi.org/10.1017/S0033291722002483

2023 · peer-reviewed journal · [DOI: 10.1017/S0033291722002483](https://doi.org/10.1017/S0033291722002483)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 4

Tags: Wilson–Collins validated (simulation, parameter and model recovery, posterior predictive checks), EEG / pharmacological · neural, Healthy adults, Pharmacology, Neuroscience

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Without the drug, people learned less well to spare another person from losses than to spare themselves, and vasopressin removed this gap by making participants respond more strongly to bad outcomes befalling the other person, with matching changes in the anticipatory and feedback-locked electrophysiological responses. Prosocial learning is not one capacity but splits by motivational frame, and the neuropeptide acts specifically on learning to protect others rather than on learning to benefit them.

**Research question (LLM generated):** Whether vasopressin changes how people learn on behalf of someone else, and whether this depends on learning to gain rewards versus learning to avoid harm.

**Study focus (LLM generated):** Prosocial learning — how individuals learn to benefit themselves vs. others under reward-seeking and punishment-avoidance frameworks, and how intranasal vasopressin (AVP) modulates this learning.

**Task description:** In a probabilistic reversal learning task, participants chose between two options to either gain rewards (reward learning task) or avoid punishments (punishment learning task) for themselves or for another participant, with contingencies reversing after criterion performance.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Self; own choice outcomes (reward/punishment monetary feedback). |
| Target (learns about) | Self (proself conditions) / other (prosocial conditions); which option maximizes reward or minimizes punishment for the beneficiary. |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | η_pos, η_neg, β, ξ (per condition) |
| θ, social parameter | $\eta_{pos}$ and $\eta_{neg}$ |
| Y, fit to | Choice behavior |

## Computational level

**Players:** Single agent (participant), single target (next participant; anonymous other). Between-subjects drug manipulation (AVP vs. PBO).

**Agent constellation:** Individual [low confidence] (In the 'other' conditions, the participant makes reward-seeking/punishment-avoidance choices on behalf of a single anonymous other ('the next participant'), who is never shown or observed acting during the task and does not act or respond back -- the other is a passive recipient of consequences rather than an observed demonstrator or a live interacting partner. None of the controlled categories cleanly describe a single passive, non-acting, unobserved social target; Dyadic-observation is used as the closest available fit (ruling out Individual, since a genuine social target is present and central to the design), but this is a genuine judgment call given the mismatch with the category's literal 'observes a demonstrator' definition.)

**Topic (LLM generated):** Affective, moral and prosocial learning; Modulators and contexts of learning; Prosocial and altruistic learning; Harm and harm avoidance; Pharmacological intervention

**Agent goal:**

- Prediction: Predicting which of two visual options currently carries the high probability (70%) of winning 5 cents, or of avoiding a 5-cent loss, for the current beneficiary, across probabilistic reversals.
- Evaluation: Updating option values separately from positive and negative outcomes (positive-negative extension of Rescorla-Wagner, learning rates eta_pos and eta_neg) for self-directed versus other-directed learning.

**Partner type:** human (An anonymous absent beneficiary, described to participants as 'the next participant'; no interaction, observation or feedback from that person at any point.)

**Setting:** lab

**Stimuli:** Abstract visual stimuli (two options), monetary outcomes (win 5 cents / 0 cents in RLT; lose 0 cents / lose 5 cents in PLT), with 400 cents initial funding in PLT.

**Keywords:** arginine vasopressin (AVP), brain oscillations, computational modeling, event-related potential (ERP), prosocial learning, punishment-avoidance, reward-seeking

### Main results and effect sizes

- Self-bias in punishment learning: accuracy higher for self than other in PLT in PBO group (F(1,102) = 5.311, p = .023, $\eta^2_P$ = 0.049)- Three-way Context x Target x Drug interaction on accuracy (F(1,102) = 5.231, p = .024, $\eta^2_P$ = 0.049)- AVP increased OP accuracy relative to OR (F(1,102) = 5.765, p = .018, $\eta^2_P$ = 0.053) and SR accuracy relative to OR (F(1,102) = 4.983, p = .028, $\eta^2_P$ = 0.047)- P-N model winning model across all four conditions (LOOIC comparison)- Four-way interaction on learning rates (F(1,100) = 78.122, p < .001, $\eta^2_P$ = 0.439)- Three-way interaction on $\eta_{neg}$: Context x Target x Drug (F(1,100) = 6.999, p = .009, $\eta^2_P$ = 0.065)- AVP increased $\eta_{neg}$ in OP condition relative to PBO (F(1,100) = 7.872, p = .006, $\eta^2_P$ = 0.073)- SPN three-way interaction (F(1,93) = 5.651, p = .019, $\eta^2_P$ = 0.057): AVP increased SPN for OP relative to OR- FRN three-way interaction (F(1,96) = 7.811, p = .006, $\eta^2_P$ = 0.075): AVP increased FRN difference wave for OP; PBO larger FRN for SP- P300 three-way interaction (F(1,96) = 5.332, p = .023, $\eta^2_P$ = 0.053): AVP increased P300 for SR- Theta four-way interaction (F(1,96) = 5.974, p = .016, $\eta^2_P$ = 0.059): AVP enhanced theta for OP and SR- AVP moderated SPN-$\eta_{neg}$ relationship in OP condition (b = 0.032, p = .005)- AVP moderated theta oscillation-($\eta_{neg}$ - $\eta_{pos}$) relationship in OP condition (b = -0.107, p = .036)

**Effect sizes:**

- All effect sizes reported as partial eta-squared ($\eta^2_P$) for ANOVAs and unstandardized b for moderation models. See main_result above.

### Source and target

| Role | Coded value |
|---|---|
| Source type | self (participant's own choices and received feedback) [non-social] |
| Source content | outcome (monetary reward or punishment feedback) [non-social] |
| Target type | other (next participant) — in prosocial conditions; self — in proself conditions [social] |
| Target content | outcome (which option yields reward / avoids punishment for the beneficiary) [social] |

## Algorithmic level

**Winning model:** Positive-Negative (P-N) model: RW with separate learning rates for positive ($\eta_{pos}$) and negative ($\eta_{neg}$) outcomes + softmax with bias ($\xi$) and inverse temperature ($\beta$). 4 parameters per condition.Formula: - V_{c, t} = V_{c, t-1} + $\eta_{pos}$(O_{t-1} - V_{c, t-1}), if O > 0 - V_{c, t} = V_{c, t-1} + $\eta_{neg}$(O_{t-1} - V_{c, t-1}), if O < 0 - Softmax: P(A) = 1 / (1 + exp(-$\beta$(V_A - V_B) - $\xi$))

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Rescorla-Wagner

**Class:** Prediction error learning

**MB / MF / Bayesian:** MF

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- $\eta_{pos}$: positive/reward learning rate [S — differs across self/other conditions]
- $\eta_{neg}$: negative/punishment learning rate [S — differs across self/other conditions; key social parameter]
- $\beta$: inverse temperature (computed via inverse logit)
- $\xi$: indecision point / response bias  Mean fitted values: not reported numerically (only shown in figures). (MEDIUM — fitted values not tabulated)

**Update rule (LLM generated):**

$$
V_{c,t} = V_{c,t-1} + \eta _{pos}(O_{t-1} - V_{c,t-1}), if O_{t-1} > 0; V_{c,t} = V_{c,t-1} + \eta _{neg}(O_{t-1} - V_{c,t-1}), if O_{t-1} < 0
$$

**Social parameter(s):** $\eta_{pos}$ and $\eta_{neg}$ — learning rates that differ between self-oriented and other-oriented (prosocial) conditions. The key finding is on $\eta_{neg}$: AVP increases negative learning rate specifically in the prosocial punishment-avoidance condition (OP).

**Social parameter, fitted value:** $\eta_{pos}$ and $\eta_{neg}$

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| Fictitious update model | Rescorla-Wagner (counterfactual) | 3 | LOOIC |
| Experience-weighted attraction (EWA) model | EWA / Rescorla-Wagner variant | 4 | LOOIC |
| Positive-Negative (P-N) model | Rescorla-Wagner | 4 | LOOIC |

**Comparison metric:** LOOIC (Leave-One-Out Information Criterion) via hierarchical Bayesian analysis (hBayesDM package)

**Fitting method:** Individual-level fit via hierarchical Bayesian analysis (MCMC, 4 chains, 2000 post-warmup iterations per chain = 8000 valid samples) using hBayesDM package in R/Stan.

**Fitted data:** Choice behavior

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | Yes |
| 3. Simulate, simulate, simulate | Partial |
| 4. Fit the parameters | Yes |
| 5. Check parameter recovery | Yes |
| 6. Check model recovery | No |
| 7. Fit real data and compare models | Yes |
| 8. Validate the winning model | Partial |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | No |

## Implementation level

**fMRI model type:** none (EEG study, not fMRI)

**Analysis type:** N/A (no neuroimaging; EEG with predefined electrode sites based on a priori hypotheses).

**Contrasts:**

- SPN: anticipation stage, -200 to 0 ms at bilateral F5/F6, FC5/FC6
- Context x Target x Drug interaction ($\eta^2_P$ = 0.057)
- FRN: outcome evaluation, peak-to-peak difference wave (negative - positive feedback) at FCz, 220-320 ms
- Context x Target x Drug interaction ($\eta^2_P$ = 0.075)
- P300: outcome evaluation, mean voltage difference wave at CPz, 320-420 ms
- Context x Target x Drug interaction ($\eta^2_P$ = 0.053)
- Theta oscillation: 4-7 Hz at FCz, 100-300 ms post-feedback
- four-way Frequency x Context x Target x Drug interaction ($\eta^2_P$ = 0.059)
- Delta oscillation: <4 Hz at Cz, 320-420 ms post-feedback

**Key regions:** AI, parietal

### Peak coordinates (MNI)

N/A — EEG study; no MNI/Talairach coordinates reported. Electrode sites used: FCz, CPz, F5/F6, FC5/FC6, Cz.

## Study methodology, limitations and future directions

**Study design:** experiment (reward vs punishment context x self vs other target (within-subject); AVP vs placebo (between-subject))

**Intervention:** intranasal arginine vasopressin (AVP, 20 IU), randomized double-blind placebo-controlled

**Field of study:** Pharmacology, Neuroscience

**Method:** EEG + behavioral + pharmacological (intranasal vasopressin vs. placebo)

**Population:** healthy adults (18–26)

**Sample size:** N = 104 (54 AVP group [27 females], 50 PBO group [24 females]); ages 18-26. For EEG analyses: N reduced to 94-98 depending on component (6 excluded for incomplete EEG data, 2 for no trials available, 2 for left-handedness in SPN analysis). Two additional participants excluded from computational modeling (accuracy < 45%).

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Role of modeling:** outcome / biomarker (AVP increased the negative-feedback learning rate eta_neg for others in punishment-avoidance and for self in reward-seeking versus placebo (significant learning-rate x context x target x drug interaction).)

**Code / repository:** not reported

**Limitations (from the paper):**

- Authors do not have an explicit limitations section. From the discussion: consideration without tradeoffs between economic benefits and feelings of others may explain absence of altruism in PBO group
- the nonsignificant difference toward learning performances and neural responses between PBO and AVP groups (only conditional three-way interaction significant, not main effect of drug).

**Future directions (from the paper):**

- Acknowledging more about how we learn prosocial behavior in different social contexts may help us understand the atypical behaviors across psychiatric conditions such as antisocial behavior and autism spectrum disorders.
- We could measure the interaction effect between self/other-oriented biases and reward/punishment biases in social learning by our learning framework.
- Our work sheds light on the mechanisms of our prosocial behaviors and has important implications in the atypical social behaviors of psychiatry disorders.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: social; context: partly |
| Algorithmic | parametric; target |
| Neural | shared |

## Fields flagged low or medium confidence

- `model_params` (mean fitted values): MEDIUM — values not reported numerically, only in figure
- `limitations_reported`: MEDIUM — no dedicated limitations section; inferred from discussion
- `wc_3` (simulate): MEDIUM — brief mention of simulation for parameter recovery, but details sparse
- `wc_8` (validate winning model): MEDIUM — simulated choices mentioned but no formal posterior predictive check quantified

---

Study ID `a69f025cbcb4e3d3f_s1` · [Open this study on the review website](../index.html#paper/deng2023a)
