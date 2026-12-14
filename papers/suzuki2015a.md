# Suzuki et al. (2015)

**Neural mechanisms underlying human consensus decision-making**

Suzuki, S., Adachi, R., Dunne, S., Bossaerts, P., & O'Doherty, J. P. (2015). Neural mechanisms underlying human consensus decision-making. *Neuron*, *86*(2), 591–602. https://doi.org/10.1016/j.neuron.2015.03.019

2015 · peer-reviewed journal · [DOI: 10.1016/j.neuron.2015.03.019](https://doi.org/10.1016/j.neuron.2015.03.019)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 5

Tags: fMRI · neural, Healthy adults, Neuroscience

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Reaching consensus involves inferring not only what others want but how likely they are to move, and these components are computed separately before being integrated into a single decision. Tracking others' choices engaged a socially specific region, while estimating their inflexibility drew on a domain-general one, suggesting that only part of the consensus process is specialized for social settings.

**Research question (LLM generated):** How people combine their own preferences with what other group members have chosen, and how firmly those others seem to hold their positions, in order to reach a unanimous group decision.

**Study focus (LLM generated):** Consensus decision-making / social influence learning — how individuals integrate own preferences with group members' prior choices and inferred "stickiness" (others' latent preferences) to reach unanimous group consensus.

**Task description:** In groups of 4 or 6, participants repeatedly chose between two everyday items, viewing the distribution of others' choices after each trial, until unanimous consensus was reached or the block ended. Preferences for items were measured via BDM auction before and after the task.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Group (other group members); others' observed choices (distribution of choices across trials). |
| Target (learns about) | Group (other group members); others' latent preferences/stickiness for items (mental state inference). |
| f, model | Bayesian belief updating (generic) |
| θ, parameters | w_preference, w_majority, w_stickiness, β (inverse temperature) |
| θ, social parameter | w_majority |
| Y, fit to | choice behavior |

## Computational level

**Players:** Multi-agent (group of 4 or 6), symmetric. Single agent scanned (participant), multi-target (3 or 5 other group members).

**Agent constellation:** Group (Groups of 4 or 6 participants simultaneously view the distribution of all other members' choices each round until unanimous consensus is reached; multiple others are exposed to/interact with the learner simultaneously with no explicit network/graph structure or fixed sequential ordering, matching the Group definition directly.)

**Topic (LLM generated):** Norms, conformity and collective influence; Mentalizing and social inference; Collective decision-making; Conformity and majority influence; Preference learning

**Agent goal:**

- Inference: Bayesian inference of the hidden 'stickiness' of each of the two items, i.e. how strongly the other group members prefer and will stick to that item, updated from the observed distribution of others' choices and their prior choices.
- Evaluation: Weighting one's own BDM-measured preference value for each everyday item against the two social decision variables when forming a choice.
- Action / policy: Choosing which of the two items to select on each trial so as to converge on unanimity before the (randomly determined) end of the block.

**Partner type:** mixed (Main experiment: real co-present participants (three or five others, choices shown only as an anonymous distribution of red dots). Separate control experiment (different participants) had people build consensus with a computer algorithm designed to mimic humans' majority-following and reaction times.)

**Setting:** lab

**Stimuli:** Everyday consumer items (pairs), red dots indicating others' choices.

### Main results and effect sizes

- Main Results:
- Participants' choices guided by own preference, group members' prior choice, and estimated stickiness (full model best fit; BF > 150 vs. second-best model; p < 0.01, LRT)
- Correlation between stickiness decision weight and tendency to change behavior (r = 0.72, p < 0.01, partial correlation; r = 0.68, p < 0.01, zero-order)
- vmPFC correlated with preference for chosen item (p < 0.05, SVC)
- Right pSTS/TPJ correlated with group members' prior choice (p < 0.05, whole-brain corrected) — selectively in social condition (p < 0.05, SVC for main > control)
- Bilateral IPS correlated with estimated stickiness (p < 0.05, whole-brain corrected) — present in both social and control conditions
- dACC correlated with integrated choice probability (p < 0.05, whole-brain corrected) and showed PPI connectivity with vmPFC, pSTS/TPJ, and IPS

**Effect sizes:**

- Main Results:
- Participants' choices guided by own preference, group members' prior choice, and estimated stickiness (full model best fit; BF > 150 vs. second-best model; p < 0.01, LRT)
- Correlation between stickiness decision weight and tendency to change behavior (r = 0.72, p < 0.01, partial correlation; r = 0.68, p < 0.01, zero-order)
- vmPFC correlated with preference for chosen item (p < 0.05, SVC)
- Right pSTS/TPJ correlated with group members' prior choice (p < 0.05, whole-brain corrected) — selectively in social condition (p < 0.05, SVC for main > control)
- Bilateral IPS correlated with estimated stickiness (p < 0.05, whole-brain corrected) — present in both social and control conditions
- dACC correlated with integrated choice probability (p < 0.05, whole-brain corrected) and showed PPI connectivity with vmPFC, pSTS/TPJ, and IPS

### Source and target

| Role | Coded value |
|---|---|
| Source type | group (other group members, 3–5 others) [social] |
| Source content | action/policy (others' observed choices across trials) [social] |
| Target type | group (other group members' latent preferences) [social] |
| Target content | state (mental state; others' preference/stickiness for items) [social] |

## Algorithmic level

**Winning model:** Bayesian learning of stickiness + weighted sum decision model (3 weights: w_preference, w_majority, w_stickiness; 1 inverse temperature beta)

**Family:** Bayesian belief updating (generic)

**Family, as the paper names it (from the paper):** Bayesian belief updating

**Class:** Belief updating / value integration

**MB / MF / Bayesian:** MB

**Learning algorithm class (LLM generated):** model-based RL

**Parameters** ([S] marks a social parameter):

- w_preference: decision weight for own preference [not S]
- w_majority: decision weight for group members' prior choice [S]
- w_stickiness: decision weight for estimated stickiness [S]
- β (inverse temperature): softmax temperature
- Note: Mean fitted values not reported in main text. Cross-correlations reported in Figure S3.

**Social term (LLM generated):**

```text
Prose only: 'the decision value of each item was computed as a weighted sum of the three computational variables: the participants' own preference for the item, percentage of the group members who had chosen the item on the previous trial, and estimated stickiness of the item' (Results, 'Behavioral Model Fitting', p. 594); 'Estimates of the stickiness are updated based on the belief that the others' choices on the current trial, Y, were generated by the group members' choices on the previous trial, G, and the hidden stickiness, S' (Results, p. 593, Figure 3A)
```

**Social parameter(s):** w_majority — weight given to group members' prior choices; w_stickiness — weight given to inferred stickiness (others' latent preferences). The stickiness variable itself is a Bayesian-inferred hidden state reflecting others' preference strength.

**Social parameter, fitted value:** w_majority

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| Full model (preference + majority + stickiness) | Bayesian + weighted sum | 4 | BIC |
| Preference + majority | weighted sum | 3 | BIC |
| Preference + stickiness | Bayesian + weighted sum | 3 | BIC |
| Majority + stickiness | Bayesian + weighted sum | 3 | BIC |
| Preference only | weighted sum | 2 | BIC |
| Majority only | weighted sum | 2 | BIC |
| Stickiness only | Bayesian + weighted sum | 2 | BIC |
| Couzin et al. (2005) variant | weighted sum with modulated majority | not stated | BIC |

**Comparison metric:** BIC; also Bayesian model selection (Stephan et al., 2009); likelihood ratio test (LRT)

**Fitting method:** individual-level-fit (hierarchical modeling approach for parameter estimation, with individual model fits also performed as robustness check)

**Fitted data:** choice behavior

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

**fMRI model type:** model-based fMRI (parametric regressors) + PPI (psychophysiological interaction)

**Analysis type:** both (whole-brain corrected analyses + independent ROI analyses with small-volume correction)

**Contrasts:**

- Preference for chosen item at decision onset → vmPFC (p < 0.05, SVC)
- Group members' prior choice (% choosing participant's chosen item) at decision onset → right pSTS/TPJ (p < 0.05, whole-brain corrected
- social-specific)
- Estimated stickiness of chosen item at decision onset → bilateral IPS (p < 0.05, whole-brain corrected
- domain-general)
- Integrated choice probability at decision onset → dACC, rACC (p < 0.05, whole-brain corrected)
- PPI: vmPFC-dACC connectivity at decision (p < 0.05)
- pSTS/TPJ-dACC connectivity at decision (p < 0.01)
- IPS-dACC connectivity at decision (p < 0.05)

**Key regions:** vmPFC, mPFC, dACC, ACC, TPJ, STS, AI

### Peak coordinates (MNI)

unavailable — not in main text; coordinates reported in supplementary Tables S1 and S2 which are not accessible.

## Study methodology, limitations and future directions

**Study design:** experiment (social (human group) vs nonsocial (computer algorithm) partners, and group size (4 vs 6))

**Field of study:** Neuroscience

**Method:** fMRI

**Population:** healthy adults

**Sample size:** Main experiment: N = 120 (20 scanned with fMRI, 100 not scanned). Control experiment: N = 20 (separate participants, all scanned). Total scanned: N = 40. Age/demographics not specified in main text.

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Role of modeling:** mediator / correlate (The three model-derived decision variables were regressed against BOLD and encoded in distinct regions (vmPFC, pSTS/TPJ, IPS), and pSTS/TPJ encoding of group members' prior choice was significantly greater in the social than the nonsocial control experiment.)

**Code / repository:** not reported

**Limitations (from the paper):**

- The authors note ambiguity in the precise physiological mechanism underlying repetition suppression in vmPFC
- they acknowledge the study cannot completely exclude alternative accounts for decreased vmPFC activity (e.g., transition to habitual behavioral control)
- they note the need for future cross-species comparative studies
- they note the study moves beyond dyadic paradigms but acknowledge the need for further work on larger group contexts.

**Future directions (from the paper):**

- An interesting avenue for future research would be to examine the degree of homology of neural encoding for group members' prior choice in the brains of humans and other social animals such as nonhuman primates.
- One interesting question for future theoretical studies is if and how the inference about the hidden structure of the environment facilitates or suppresses the consensus formation.
- Moving beyond the dyadic interactions that have already been extensively studied in social neuroscience, the present study suggests the importance of examining decision-making in larger group contexts in order to gain broader insight into the nature of human social intelligence.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: social; context: social |
| Algorithmic | parametric; source+target |
| Neural | dedicated |

## Fields flagged low or medium confidence

- coordinates_peak: LOW — reported only in supplementary Tables S1/S2, not accessible
- model_params (mean fitted values): LOW — reported only in supplementary figures
- sample_size (demographics): MEDIUM — age range not specified in main text
- all_models_tested (n_params for Couzin variant): LOW — not explicitly stated
- wc_guidelines rule 3 (simulation): MEDIUM — may be in supplement but cannot verify

## Task figure

![Task figure](../task_figures/a84b2ae0f3b82710b.jpg)

Automatically extracted from the paper PDF: the largest image on the page carrying the Figure 1 caption. Occasionally this is the wrong panel.

---

Study ID `a84b2ae0f3b82710b_s1` · [Open this study on the review website](../index.html#paper/suzuki2015a)
