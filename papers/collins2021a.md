# Collins & Juvina (2021)

**Trust miscalibration is sometimes necessary: An empirical study and a computational model**

Collins, M. G., & Juvina, I. (2021). Trust miscalibration is sometimes necessary: An empirical study and a computational model. *Frontiers in Psychology*, *12*, 690089. https://doi.org/10.3389/fpsyg.2021.690089

2021 · peer-reviewed journal · [DOI: 10.3389/fpsyg.2021.690089](https://doi.org/10.3389/fpsyg.2021.690089)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 5

Tags: online, Healthy adults, Psychology

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Trust allocation is not a straightforward readout of estimated trustworthiness. When opportunities to interact are scarce, people deliberately extend trust to partners they rate poorly in order to keep those relationships viable, and an architecture with separate accumulators for feeling trust and for acting on it reproduces the pattern. Apparent miscalibration can serve the maintenance of a portfolio of relationships.

**Research question (LLM generated):** Why people continue to invest trust in partners whose behavior gives them reason to distrust.

**Study focus (LLM generated):** Trust learning — trust calibration, trust discounting, and trust necessity in multi-agent strategic interaction

**Task description:** In the multi-arm trust game (MATG), a single participant (Sender) receives a 40-point endowment each round and freely allocates points among three confederate Receivers (who vary in interaction frequency: high, medium, low). Receivers multiply allocated points by 4 and return a proportion; across 120 rounds, confederate trustworthiness shifts from high (75% return) to neutral (25% return) at round 70.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Other (three confederate agents); outcomes (points returned and interaction availability) |
| Target (learns about) | Other (three confederate agents); trustworthiness / trust-investment portfolio |
| f, model | cognitive architecture (ACT-R) |
| θ, parameters | trust accumulator threshold, trust-invest accumulator threshold, trust discounting parameter, procedural learning rate, noise |
| θ, social parameter | Trust accumulator threshold |
| Y, fit to | choice behavior (point allocations as behavioral proxy for trust) |

## Computational level

**Players:** Single agent (participant as Sender), multi-target (3 confederate Receiver agents with predetermined behavior)

**Agent constellation:** Group (Multi-arm trust game: a single participant (Sender) allocates points among three simultaneous confederate Receivers each round; no explicit network or rank/status structure is modeled among the three.)

**Topic (LLM generated):** Mentalizing and social inference; Social exchange; Trust and trustworthiness; Reciprocity; Partner choice

**Agent goal:**

- Prediction: Predicting whether each Receiver will be available to interact on the coming round and how much of the multiplied allocation they will return.
- Evaluation: Maintaining a trust value for each of the three counterparts, discounted by how recently each was interacted with, expressed as the amount allocated to them.
- Action / policy: Deciding how to divide the 40-point endowment between self and the three Receivers each round, including switching investment toward previously distrusted counterparts once trust necessity rose.

**Partner type:** artificial (All three Receivers were confederate agents with predetermined behavior. Presumed identity was manipulated between subjects (told they were three other human participants in the animacy condition, three computer algorithms in the inanimacy condition), but the actual counterparts were scripted in both.)

**Setting:** online

**Stimuli:** Color-coded counterparts (labeled "receiver" or "computer"), point allocations, numeric feedback on returns

**Keywords:** trust calibration, cognitive modeling, multi-arm trust game, over-reliance, under-utilization

### Main results and effect sizes

- Significant three-way interaction between interaction schedule, strategy, and round on allocation, F(2, 10,030) = 308.8, p < 0.001 (Cohen's f = 0.25)
- Significant three-way interaction between identity (animacy/inanimacy), strategy, and round, F(1, 10,030) = 8.73, p < 0.001 (Cohen's f = 0.03)
- Under high trustworthiness, allocations increased to high-frequency agent but decreased to medium/low-frequency agents (trust discounting)
- When trustworthiness shifted to neutral, participants sharply decreased trust in previously trusted (high-frequency) agent and temporarily increased trust in previously distrusted (medium/low-frequency) agents — evidence of trust development strategy driven by trust necessity
- Full ACT-R trust model fit to data: r = 0.92, RMSD = 0.14 (full experiment); r = 0.83, RMSD = 1.05 (neutral strategy phase)
- State trust survey: main effect of interaction schedule, F(2, 48) = 13.33, p < 0.001 (Cohen's f = 0.75)
- Model inferred trust accumulator correlated with participant behavior: r(358) = 0.99; trust-invest accumulator: r(358) = 0.91

**Effect sizes:**

- Three-way interaction (schedule × strategy × round): Cohen's f = 0.25
- Three-way interaction (identity × strategy × round): Cohen's f = 0.03
- State trust effect of interaction schedule: Cohen's f = 0.75
- Trait trust vs. first-round allocation: r = 0.33 (non-significant)
- Full trust model fit (full experiment): r = 0.92, RMSD = 0.14
- Full trust model fit (neutral phase): r = 0.83, RMSD = 1.05
- Model inferred trust accumulator: r = 0.99
- Model inferred trust-invest accumulator: r = 0.91

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (three confederate agents / counterparts) [social] |
| Source content | outcomes (points returned by counterparts) [social] |
| Target type | other (three confederate agents / counterparts) [social] |
| Target content | state (mental state; trustworthiness) [social] |

## Algorithmic level

**Winning model:** ACT-R cognitive model with instance-based learning (IBL), sequence learning, trust accumulator, and trust-invest accumulator; 5 fitted parameters (trust accumulator threshold, trust-invest accumulator threshold, trust discounting parameter, procedural learning rate, noise parameter)

**Family:** cognitive architecture (ACT-R)

**Family, as the paper names it (from the paper):** ACT-R

**Class:** Prediction error learning / trust accumulator model

**MB / MF / Bayesian:** MB

**Learning algorithm class (LLM generated):** model-based RL

**Parameters** ([S] marks a social parameter):

- Trust accumulator threshold [S]: governs transition between trust and distrust states (mean fitted value not reported)
- Trust-invest accumulator threshold [S]: governs transition to trust necessity state, triggering trust development strategy (mean fitted value not reported)
- Trust discounting parameter [S]: rate at which prior trust is discounted as a function of recency of interaction (mean fitted value not reported)
- Procedural learning rate: ACT-R's reward-based learning rate for procedural memory (mean fitted value not reported)
- Noise parameter: stochastic noise in the model (mean fitted value not reported)

**Social parameter(s):** Trust accumulator [S] — indexes state trust in a counterpart; Trust-invest accumulator [S] — indexes trust necessity, triggering trust development strategy when trust is low; Trust discounting parameter [S] — rate at which prior trust decays with infrequent interaction

**Social parameter, fitted value:** Trust accumulator threshold

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| Full trust model | ACT-R (IBL + trust + trust-invest accumulators) | 5 | r, RMSD |
| Trust model (no trust-invest accumulator) | ACT-R (IBL + trust accumulator only) | not specified | r, RMSD |
| No trust model (no trust or trust-invest accumulators) | ACT-R (IBL only) | not specified | r, RMSD |

**Comparison metric:** Correlation (r) and root-mean-squared deviation (RMSD) — compared across full experiment, high trustworthiness phase, and neutral trustworthiness phase

**Fitting method:** simulate-and-compare (model simulated to generate allocations, fit evaluated by r and RMSD against average human allocations)

**Fitted data:** choice behavior (point allocations as behavioral proxy for trust)

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | Partial |
| 3. Simulate, simulate, simulate | No |
| 4. Fit the parameters | Yes |
| 5. Check parameter recovery | No |
| 6. Check model recovery | No |
| 7. Fit real data and compare models | Partial |
| 8. Validate the winning model | Partial |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | Partial |

## Implementation level

**fMRI model type:** none

**Analysis type:** N/A

**Contrasts:**

- N/A (no neuroimaging)

**Key regions:** N/A (no neuroimaging)

### Peak coordinates (MNI)

N/A (no neuroimaging)

## Study methodology, limitations and future directions

**Study design:** experiment (counterpart animacy (human vs computer, between-subjects); confederate interaction schedule (high/medium/low); confederate trustworthiness strategy shift (high then neutral) in the multi-arm trust game)

**Field of study:** Psychology

**Method:** behavioral / online

**Population:** healthy adults (M=38.25 (SD=11.8))

**Sample size:** N = 44 recruited (Age: M = 38.25, SD = 11.8; 17% female); after data cleaning, 11 excluded (6 animacy, 5 inanimacy), leaving N = 33 analyzed

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Role of modeling:** characterization (The ACT-R model reproduced behavioral patterns across interaction schedules and the high-to-neutral strategy shift; lesioned models fit worse and model-inferred trust values tracked behavior, but parameters were not statistically contrasted across the manipulated conditions.)

**Code / repository:** not reported

**Limitations (from the paper):**

- The pattern of results may not generalize to different cutoff points for trustworthiness (75%/25%) and interaction frequency (1/3/6 trials)
- two independent variables were treated as nominal though they could take many values
- the trust development strategy could not succeed because confederates maintained neutral strategy regardless of participant behavior

**Future directions (from the paper):**

- The model fit to the human data from this study can be used to generate predictions for other experiments using the MATG.
- We hope that the proposed model will be used in studies of realistic interactions (e.g., virtual teams) to understand how humans develop, maintain, and repair interpersonal or human-machine trust relationships within groups.
- Studying these temporary exceptions of the principle of trust calibration might be critical for understanding long-term trust development and calibration in dynamic environments.
- It is possible that the pattern of results reported here may not generalize to different cutoff points for these variables, so trustworthiness and interaction frequency should be tested at more parametric values.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: social; context: social |
| Algorithmic | parametric; target |
| Neural | no imaging |

## Fields flagged low or medium confidence

- winning_model: MEDIUM — model formula/equations not provided in this paper; described verbally and by reference to Juvina et al. (2015, 2019)
- model_params: LOW — parameter names described but no fitted values reported; number of parameters in lesioned models not specified
- model_mb_mf: MEDIUM — classified as MB because the model makes forward predictions using IBL, but this is an ACT-R architecture model, not a standard MB/MF RL model
- model_family: MEDIUM — ACT-R with IBL is not a standard model family in computational psychiatry; classified based on architectural description
- eligibility_flag: MEDIUM — paper meets all four inclusion criteria but the nature of the computational model (ACT-R process model) and the confederate agents are atypical for this review

---

Study ID `aed0e37022d326c92_s1` · [Open this study on the review website](../index.html#paper/collins2021a)
