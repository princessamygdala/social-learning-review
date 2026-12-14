# Seid-Fatemi & Tobler (2015)

**Efficient learning mechanisms hold in the social domain and are implemented in the medial prefrontal cortex**

Seid-Fatemi, A., & Tobler, P. N. (2015). Efficient learning mechanisms hold in the social domain and are implemented in the medial prefrontal cortex. *Social Cognitive and Affective Neuroscience*, *10*(5), 735–743. https://doi.org/10.1093/scan/nsu130

2015 · peer-reviewed journal · [DOI: 10.1093/scan/nsu130](https://doi.org/10.1093/scan/nsu130)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 4

Tags: fMRI · neural, Healthy adults, Neuroscience

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Blocking, the failure to learn about a cue whose outcome is already predicted, occurs when learning on someone else's behalf just as it does for oneself, and its magnitude covaries across the two domains. Medial prefrontal cortex carried the effect more strongly in the other-regarding case, indicating shared associative machinery with partly separate cortical implementation.

**Research question (LLM generated):** Whether learning about rewards for another person is subject to the same associative constraints as learning about rewards for oneself.

**Study focus (LLM generated):** Vicarious (other-regarding) reward learning; the blocking effect in the social versus individual reward-learning domain, and its implementation in mPFC

**Task description:** Participants learned to associate abstract visual stimuli with monetary rewards for themselves (individual condition) or for two anonymous others (social condition) across three phases: pretraining (stimulus-outcome associations), compound conditioning (blocked vs. control compounds), and test (blocked vs. non-blocked stimuli presented alone without reward). On each trial, participants indicated via keypress whether they expected reward or no reward for self or other.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | World; reward outcome (monetary reward presence/absence) paired with visual cues |
| Target (learns about) | Other (two anonymous others); whether other receives monetary reward. Also self; whether self receives monetary reward (individual condition). |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | α (learning rate) |
| Y, fit to | Choice behavior (trial-by-trial reward keypress responses) |

## Computational level

**Players:** Single agent (participant), multi-target (2 anonymous female volunteers as reward recipients in social condition)

**Agent constellation:** Individual [medium confidence] (Two named anonymous volunteers served as reward recipients in the social condition (multi-target, recipient-specific learning); not simultaneous group exposure in a single trial and not literally interactive, but more than one distinct social target rules out a simple Dyadic label, so coded as Group with medium confidence.)

**Topic (LLM generated):** Affective, moral and prosocial learning; Empathy and vicarious experience

**Agent goal:**

- Prediction: Indicating on each trial whether a reward will or will not be delivered, to the self or to the specified other, given the cue or compound presented.
- Evaluation: Assigning predictive reward value to novel cues, and specifically withholding value from a redundant cue that is blocked by an already fully predictive cue, separately for self-directed and other-directed rewards.

**Partner type:** human (Two real female volunteers served as the anonymous recipients of the social-condition rewards; they never interacted with or were observed by the participant.)

**Setting:** lab

**Stimuli:** Abstract colored shapes on white background, monetary outcomes (CHF), text descriptions of other persons

**Keywords:** learning theory, social neuroscience, reward, cue competition, medial prefrontal cortex

### Main results and effect sizes

- Blocking occurred in both social and individual domains: Y (control) stimuli elicited more reward key presses than X (blocked) stimuli in social (t(37) = 3.07, p < 0.005) and individual (t(37) = 2.48, p < 0.05) conditions
- Degree of social blocking correlated with individual blocking across participants (R² = 0.45)
- mPFC (2, 60, 16) showed stronger activation for reward-predicting A vs neutral B stimuli in social condition (t(37) = 5.41, whole-brain FWE corrected)
- mPFC blocking effect (Y vs X) correlated with behavioral blocking in social condition (6, 60, 12; t(36) = 3.63, FWE small-volume corrected)
- mPFC showed preferential social vs individual activation for A vs B (8, 56, 12; t(37) = 4.52, whole-brain FWE cluster corrected) and Y vs X (12, 56, 10; t(37) = 3.57, FWE small-volume corrected)
- dmPFC (10, 30, 38) tracked decreasing prediction errors in BY vs AX trials during social condition (t(37) = 4.65, FWE cluster corrected)

**Effect sizes:**

- R² = 0.45 (correlation between social and individual blocking degree across participants)
- t(37) = 5.41 (mPFC: A > B social, whole-brain FWE)
- t(36) = 3.63 (mPFC: Y vs X correlation with behavioral blocking, social)
- t(37) = 4.52 (mPFC: A vs B social > individual, whole-brain FWE cluster)
- t(37) = 3.57 (mPFC: Y vs X social > individual, FWE SVC)
- t(37) = 4.65 (dmPFC: BY vs AX parametric modulator, social, FWE cluster)

### Source and target

| Role | Coded value |
|---|---|
| Source type | world [non-social] |
| Source content | outcome (monetary reward presence/absence paired with visual cues) [non-social] |
| Target type | other (two anonymous female volunteers) [social] |
| Target content | outcome (whether other person receives monetary reward) [social] |

## Algorithmic level

**Winning model:** Rescorla-Wagner (1 free parameter: α learning rate; δ_t = α_t(λ_t − V_t))

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Rescorla-Wagner

**Class:** Prediction error learning

**MB / MF / Bayesian:** MF

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- α (learning rate): estimated at 0.10 for social condition, 0.15 for individual condition (no significant difference between conditions). Free parameter fitted to trial-by-trial percentage of reward keypress responses in BY trials averaged across participants.
- δ (prediction error): δ_t = α_t(λ_t − V_t), where V_t is associative strength of all stimuli present in trial t, λ_t is reward in trial t. Derived, not fitted.

**Update rule (LLM generated):**

```text
δ_t = α (λ_t − V_t), where V_t corresponds to the value V predicted by all stimuli presented in trial t, λ_t corresponds to the reward in trial t, and α corresponds to the learning rate (Methods, 'fMRI data analysis', p. 738; equation glyphs verified on the rendered PDF page)
```

**Social parameter(s):** No explicit social parameter. The same RW model was fitted separately for social and individual conditions, yielding separate learning rates (α_social = 0.10, α_individual = 0.15), but no dedicated social modulation parameter was included in the model.

**Social parameter, fitted value:** unnamed = 0.10

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| Rescorla-Wagner | Rescorla-Wagner | 1 | fitted to behavioral keypresses |

**Comparison metric:** N/A — only one model tested; prediction errors from RW model used as parametric modulators in fMRI GLM

**Fitting method:** Group-level fit (model fitted to trial-by-trial average keypress responses across participants in BY trials)

**Fitted data:** Choice behavior (trial-by-trial reward keypress responses)

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | No |
| 3. Simulate, simulate, simulate | No |
| 4. Fit the parameters | Yes |
| 5. Check parameter recovery | No |
| 6. Check model recovery | No |
| 7. Fit real data and compare models | No |
| 8. Validate the winning model | Partial |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | Partial |

## Implementation level

**fMRI model type:** Model-based fMRI (parametric regressors) — prediction errors derived from RW model used as parametric modulators of compound conditioning regressors in univariate GLM

**Analysis type:** Both (whole-brain FWE cluster-level correction and ROI/small-volume correction using 10–15 mm spheres around a priori coordinates)

**Contrasts:**

- A > B (social): reward expectation in social domain
- mPFC (2, 60, 16
- t(37) = 5.41, whole-brain FWE cluster corrected)
- Y vs X correlated with behavioral blocking (social): mPFC (6, 60, 12
- t(36) = 3.63, FWE SVC)
- A vs B social > A vs B individual: mPFC (8, 56, 12
- t(37) = 4.52, whole-brain FWE cluster corrected)
- Y vs X social > Y vs X individual: mPFC (12, 56, 10
- t(37) = 3.57, FWE SVC)
- lateral PFC (26, 60, 6
- FWE cluster corrected)
- BY parametric modulator > AX parametric modulator (social): dmPFC (10, 30, 38
- t(37) = 4.65, FWE cluster corrected)
- A > B (individual): vmPFC (−4, 40, −6
- t(37) = 3.81, FWE SVC)
- Y vs X correlated with behavioral blocking (individual): vmPFC (−6, 42, −4
- t(36) = 3.84, FWE SVC)

**Key regions:** vmPFC, mPFC, dmPFC, lPFC

**Regions, atlas parcels of the reported peaks (LLM generated):** dmPFC, PCC/precuneus, ACC

### Peak coordinates (MNI)

| Region | x | y | z |
|---|---:|---:|---:|
| mPFC (A > B social) | 2 | 60 | 16 |
| Posterior cingulate cortex (A > B social) | −6 | −52 | 16 |
| Rolandic operculum (A > B social > individual) | −60 | −6 | 10 |
| Precuneus (A > B social > individual) | 8 | −54 | 58 |
| mPFC (A > B social > individual) | 8 | 56 | 12 |
| Middle occipital gyrus (A > B social > individual) | 48 | −78 | 20 |
| Lateral PFC (Y > X social > individual) | 26 | 60 | 6 |
| Parietal cortex (BY_PM > AX_PM social) | 34 | −62 | 38 |
| dmPFC (BY_PM > AX_PM social) | 10 | 30 | 38 |
| mPFC blocking correlation social (Y vs X ~ behavioral blocking) | 6 | 60 | 12 |
| vmPFC (A > B individual) | −4 | 40 | −6 |
| vmPFC blocking correlation individual (Y vs X ~ behavioral blocking) | −6 | 42 | −4 |
| mPFC (Y > X social > individual) | 12 | 56 | 10 |

## Study methodology, limitations and future directions

**Study design:** experiment (reward recipient (individual/self vs social/other) crossed with the blocking design (pretrained AX vs control BY compounds), within-subjects)

**Field of study:** Neuroscience

**Method:** fMRI

**Population:** healthy adults (M=21.0 (SD=0.4))

**Sample size:** N = 38 (17 female; aged 21.0 ± 0.4 years; range: 18–28)

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Role of modeling:** characterization (Learning rate was estimated separately for social and individual conditions with no significant difference; model-derived prediction errors were used as parametric fMRI regressors to identify neural blocking (BY vs AX) and mPFC prediction-error coding preferential to the social domain.)

**Code / repository:** not reported

**Limitations (from the paper):**

- Authors note they cannot rule out that neural results might generalize to blocking effects in causal learning and may be partly driven by explicit verbal reasoning
- they acknowledge they did not find significantly stronger vmPFC activation for individual vs. social condition, so cannot conclude ventral mPFC is specific for self-relevant rewards
- they note that contextual factors determining vmPFC contribution to social learning remain to be determined
- they acknowledge that the relatively dorsal mPFC finding for social blocking warrants further investigation of mechanisms underlying the development of blocking in the social domain.

**Future directions (from the paper):**

- Future research may therefore focus on the mechanisms underlying the development of blocking in the social domain and investigate in more detail how the development of the effect in the compound phase relates to its expression in the test phase.
- It remains to be determined what specific contextual aspects lead to vmPFC contribution during learning in the social domain, for example whether ventral regions are engaged when other-relevant learning has a direct instrumental benefit.
- We cannot rule out the possibility that the neural results obtained in our study might also generalize to blocking effects in causal learning and may be partly driven by explicit (verbal) reasoning.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: none; target: social; context: none |
| Algorithmic | parametric; target |
| Neural | dedicated |

## Fields flagged low or medium confidence

- social_param: MEDIUM — no explicit social parameter in the model; social vs. individual learning rates were estimated separately but not as a formal model parameter
- model_params (fitted values): MEDIUM — learning rates (0.10 social, 0.15 individual) reported but fitted to group-averaged data, not individual-level
- how_model_fit: HIGH — explicitly described as fitted to "trial-by-trial percentage of reward keypress responses in BY trials, averaged across participants"
- wc_guidelines rule 8: MEDIUM — coded as Partial because neural PE modulator provides indirect validation but no formal posterior predictive check was reported

---

Study ID `af2ad2f27c098206e_s1` · [Open this study on the review website](../index.html#paper/seidfatemi2015a)
