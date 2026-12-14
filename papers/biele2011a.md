# Biele et al. (2011)

**The neural basis of following advice**

Biele, G., Rieskamp, J., Krugel, L. K., & Heekeren, H. R. (2011). The neural basis of following advice. *PLoS Biology*, *9*(6), e1001089. https://doi.org/10.1371/journal.pbio.1001089

2011 · peer-reviewed journal · [DOI: 10.1371/journal.pbio.1001089](https://doi.org/10.1371/journal.pbio.1001089)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 4

Tags: fMRI · neural, Healthy adults, Neuroscience

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Advice did not merely set a starting preference; it changed how outcomes obtained by following it were valued, so each confirming experience counted for more than it should. This explains why advice is durable and also why it can entrench a poor recommendation, since the learning process itself is biased toward vindicating the recommendation.

**Research question (LLM generated):** Why a single piece of advice continues to shape choices long after the person has accumulated their own experience.

**Study focus (LLM generated):** Learning from advice — how one-time advice modulates reinforcement learning through an outcome-bonus mechanism

**Task description:** Participants performed a 4-armed bandit task (168 trials) choosing among four card decks to maximize cumulative rewards, after receiving one-time advice from a prior participant indicating which deck to choose. Each trial provided binary gain/loss feedback of varying magnitudes.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Other (advisor's one-time recommendation) + self (reward outcomes from chosen decks) |
| Target (learns about) | World; expected reward values of card deck options |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | α (learning rate), τ (choice sensitivity), b_b (outcome bonus), b_p (prior) |
| θ, social parameter | \$b_b\$ |
| Y, fit to | choice behavior |

## Computational level

**Players:** Single agent (participant), single advisor (another participant who previously completed the task; advice given once before scanning)

**Agent constellation:** Dyadic-observation (One-time written advice received from a single prior advisor before scanning began; the advisor does not exchange further with the participant during the task itself (no live back-and-forth), so this is a one-directional dyadic exposure rather than an interactive dyad.)

**Topic (LLM generated):** Advice, instruction and communicated information; Learning strategies, modalities and selection; Advice taking; Social cue integration; Individual versus social learning trade-off

**Agent goal:**

- Prediction: Predicting the expected reward of each of the four card decks across 168 trials.
- Evaluation: Evaluating gain and loss feedback, with an added outcome-bonus that makes both good and bad outcomes from the recommended deck count as more positive than identical outcomes from non-recommended decks.
- Action / policy: Choosing which of the four decks to draw from on each trial, integrating the one-off recommendation with accumulating personal experience.

**Partner type:** human (Advice came from a real second group of participants who had performed the four-armed bandit task in the laboratory and were motivated to give good advice; 16 of 21 scanned participants happened to receive good advice.)

**Setting:** lab

**Stimuli:** Four card decks (abstract), monetary gains and losses as feedback, written advice form

### Main results and effect sizes

- Main Results:
- Sustained preference for recommended deck over non-recommended deck with identical payoff distribution (41.5% vs 21.5% of choices; p < .0001)
- Outcome-bonus model best explains sustained advice-following (Bayes factor ~30-40x over individual learning model)
- Effect of good vs bad advice on choosing good decks greater in first half (r = .39) than second half (r = .25)
- Neural outcome-bonus signal in septal area and left caudate head (max z = 3.49; MNI: x = 4, y = 2, z = 4)
- Correlation between individual outcome-bonus parameter and amygdala gain-signal difference after following vs not following advice (max z = 3.02)
- Attenuated standard reward signal in VMPFC and VST when following advice

**Effect sizes:**

- Effect of good vs bad advice on good-deck choice (first half): r = .39
- Effect of good vs bad advice on good-deck choice (second half): r = .25
- Bayes factor for outcome-bonus vs individual learning model: ~40
- Bayes factor for prior+outcome-bonus vs individual learning model: ~30
- Prior+outcome-bonus model better for 67.1% (AIC) / 47.5% (BIC) of participants vs alternatives
- Outcome-bonus model better for 62.3% (AIC) / 64.4% (BIC) of participants vs alternatives

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (advisor) [social] |
| Source content | action/policy (recommendation of which deck to choose) [social] |
| Target type | world [non-social] |
| Target content | state (expected reward values of card decks) [non-social] |

## Algorithmic level

**Winning model:** Prior+Outcome-Bonus RW model (3 free params: $\alpha$ learning rate, $\tau$ choice sensitivity, \$b_b\$ outcome-bonus; prior \$b_p\$ also free)  Formally: - Softmax choice: $p_i(t) = \exp[\tau \cdot q_i(t)] / \sum_j \exp[\tau \cdot q_j(t)]$ - Update with outcome-bonus: $q_i(t+1) = q_i(t) + \alpha[r_i(t) + g(i) \cdot m \cdot b_b - q_i(t)]$ - Prior: $q_i(1) = g(i) \cdot m \cdot b_p \cdot N$ - Where \$g(i)\$ = 1 if option \$i\$ is recommended, 0 otherwise; \$m\$ = expected payoff from random choice; \$N\$ = number of trials

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Rescorla-Wagner

**Class:** Prediction error learning

**MB / MF / Bayesian:** MF

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- $\alpha$: learning rate (impact of prediction error on updating)
- $\tau$: choice sensitivity (softmax temperature; how likely highest-expected-reward option is chosen)
- \$b_b\$: outcome-bonus parameter [S] — constant bonus added to outcomes from recommended options
- \$b_p\$: prior parameter [S] — higher initial reward expectation for recommended option
- Mean fitted values: referenced in Table S3 (supplement not separately accessible)

**Update rule (LLM generated):**

$$
q_i(t+1) = q_i(t) + \alpha [r_i(t) - q_i(t)]
$$

**Social term (LLM generated):**

```text
g(i) m b_b inside Eq. 3, q_i(t+1) = q_i(t) + α[r_i(t) + g(i) m b_b − q_i(t)], where g(i) = 1 if option i is recommended and 0 otherwise, b_b is the outcome-bonus parameter and m the expected payoff of random choice; prior: q_i(1) = g(i) m b_p N (Materials and Methods, p. 8–9)
```

**Social parameter(s):** \$b_b\$ (outcome-bonus) — a constant reward bonus added to both gains and losses from the recommended option, capturing the degree to which following advice is intrinsically rewarding. \$b_p\$ (prior) — higher initial expected value assigned to the recommended option based on advice.

**Social parameter, fitted value:** \$b_b\$

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| Individual learning (standard RL) | Rescorla-Wagner | 2 | BIC/AIC |
| Prior model | Rescorla-Wagner | 3 | BIC/AIC |
| Outcome-bonus model | Rescorla-Wagner | 3 | BIC/AIC |
| Prior+outcome-bonus model | Rescorla-Wagner | 4 | BIC/AIC |
| Dynamic outcome-bonus | Rescorla-Wagner | 4 | BIC/AIC |
| Dynamic outcome-bonus + prior | Rescorla-Wagner | 5 | BIC/AIC |
| Outcome-bonus gains only | Rescorla-Wagner | 3 | BIC/AIC |
| Outcome-bonus losses only | Rescorla-Wagner | 3 | BIC/AIC |
| Loss-as-zero model | Rescorla-Wagner | 3 | BIC/AIC |

**Comparison metric:** BIC (Bayes factors derived from BIC), AIC

**Fitting method:** individual-level-fit (MLE for each participant separately)

**Fitted data:** choice behavior

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | Yes |
| 3. Simulate, simulate, simulate | Yes |
| 4. Fit the parameters | Yes |
| 5. Check parameter recovery | No |
| 6. Check model recovery | No |
| 7. Fit real data and compare models | Yes |
| 8. Validate the winning model | Partial |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | Partial |

## Implementation level

**fMRI model type:** model-based fMRI (parametric regressors) — GLM with prediction error regressor from prior+outcome-bonus model, plus binary feedback regressors and parametric feedback magnitude regressors

**Analysis type:** both (ROI for reward regions using Harvard-Oxford atlas with small volume correction; whole-brain correction for supplementary analyses)

**Contrasts:**

- Outcome-bonus: feedback following advice > feedback not following advice, masked by gain-preferring regions [gains > losses after not following advice] — septal area/left caudate (z = 3.49)
- Losses following advice > losses not following advice — VMPFC (z = 3.35), left caudate (z = 3.23), OFC (z = 3.35)
- Gains > losses after not following advice — VMPFC (z = 3.50), left VST (z = 3.73), right insula (z = 3.33)
- Correlation of outcome-bonus parameter with gain difference (following vs not following advice) — left amygdala (z = 3.02)
- Prediction error correlation (supplementary analysis) — VST (z = 3.1)

**Key regions:** caudate, vmPFC, mPFC, OFC, AI, amygdala

**Regions, atlas parcels of the reported peaks (LLM generated):** vmPFC, striatum, insula, amygdala, ACC, dlPFC

### Peak coordinates (MNI)

| Region | x | y | z |
|---|---:|---:|---:|
| Septal area / left caudate (outcome-bonus) | 4 | 2 | 4 |
| VMPFC (losses following > not following advice) | -10 | 52 | -18 |
| Left caudate (losses following > not following advice) | -16 | 20 | -6 |
| OFC (losses following > not following advice) | 16 | 28 | -12 |
| VMPFC (gains > losses, no advice) | -4 | 50 | -18 |
| Left VST (gains > losses, no advice) | -16 | 12 | -10 |
| Right insula (gains > losses, no advice) | 38 | 8 | -16 |
| Left amygdala (outcome-bonus parameter correlation) | -26 | -4 | -14 |
| VST (prediction error, supplementary) | -10 | 6 | -8 |
| Septal area/left caudate (supplementary PE analysis) | -4 | 10 | 4 |
| DMPFC/paracingulate (reduced feedback after following advice, 2nd half) | -6 | 42 | 16 |
| STS (reduced feedback after following advice, 2nd half) | -64 | -28 | -6 |
| STS (reduced positive feedback after advice) | -62 | -6 | -4 |
| RCZ (reduced negative feedback after advice) | -20 | 24 | 48 |
| ACC (reduced negative feedback after advice) | -2 | 2 | 32 |
| Septal area/left caudate (time-controlled supplementary) | -6 | 12 | 6 |
| Left SMA (not following > following advice, choice) | -28 | -6 | 60 |
| Right post-central gyrus (not following > following, choice) | 46 | -34 | 60 |
| Left central operculum (not following > following, choice) | -34 | 8 | 10 |
| Left VST (not following > following, choice) | -28 | -6 | 60 |

## Study methodology, limitations and future directions

**Study design:** experiment (one-time advice (recommendation) given before a four-armed bandit learning task; recommended vs non-recommended decks with same payoff distributions)

**Field of study:** Neuroscience

**Method:** fMRI

**Population:** healthy adults

**Sample size:** N = 21 (fMRI participants; 16 received good advice, 5 received bad advice); ages not reported in main text. Additional 10 advisors (behavioral only).

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Role of modeling:** mediator / correlate (Models containing the outcome-bonus parameter best explained the sustained behavioral effect of advice, and the fitted outcome-bonus parameter correlated with left amygdala activity after positive feedback, linking the modeled social-influence parameter to the advice manipulation and neural signal.)

**Code / repository:** not reported

**Limitations (from the paper):**

- Participants controlled when to follow advice, so that advice-following trials were not randomized across the experiment. Hence, additional factors might have influenced the observed differences between following and not following advice"
- "Future experiments that randomly interleave trials of tasks with and without advice should further investigate this issue"
- "future research is needed to show whether the influence of advice is stable or dynamic when the task is relatively easy or the competence of the advisor is less uncertain.

**Future directions (from the paper):**

- Future experiments that randomly interleave trials of tasks with and without advice should further investigate this issue.
- Future research is needed to show whether the influence of advice is stable or dynamic when the task is relatively easy or the competence of the advisor is less uncertain.
- Insights into the neurobiological mechanisms underlying social learning can pave the way for a targeted search of genetic adaptations to social learning.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: none; context: partly |
| Algorithmic | parametric; source |
| Neural | shared |

## Fields flagged low or medium confidence

- model_params mean fitted values: MEDIUM confidence — referenced in Table S3 (supplement) but supplement not separately accessible as a file
- sample ages: LOW confidence — not reported in accessible text
- effect_size: MEDIUM confidence — Bayes factors approximated from figure description ("about 30 times" and "about 40 times")
- wc_8 (validate winning model): MEDIUM confidence — simulated learning paths shown but unclear if this constitutes formal posterior predictive check

## Task figure

![Task figure](../task_figures/aec5330e361394fc7.jpg)

Automatically extracted from the paper PDF: the largest image on the page carrying the Figure 1 caption. Occasionally this is the wrong panel.

---

Study ID `aec5330e361394fc7_s1` · [Open this study on the review website](../index.html#paper/biele2011a)
