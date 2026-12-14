# Stanley (2016)

**Getting to know you: General and specific neural computations for learning about people**

Stanley, D. A. (2016). Getting to know you: General and specific neural computations for learning about people. *Social Cognitive and Affective Neuroscience*, *11*(4), 525–536. https://doi.org/10.1093/scan/nsv145

2016 · peer-reviewed journal · [DOI: 10.1093/scan/nsv145](https://doi.org/10.1093/scan/nsv145)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 4

Tags: fMRI · neural, Healthy adults, Neuroscience

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** The errors driving belief revision were represented in the same lateral and dorsomedial prefrontal and parietal regions whether the thing being learned about was a person or a lottery, but part of precuneus, along with thalamus and striatum, carried the error only for people. Learning about someone's character appears to run on general-purpose updating machinery with a social component added on top, rather than on a wholly separate system.

**Research question (LLM generated):** Whether learning about a person's generosity by watching them uses the same neural computations as learning about a nonsocial gamble, or additional ones specific to people.

**Study focus (LLM generated):** Trait learning / observational learning about others' generosity — identifying domain-general vs. domain-specific (social) neural computations for learning about people's attributes through observation.

**Task description:** Participants observed four real "Gifters" making binary share/keep decisions (\$10) with 48 third-party partners across 48 trials per Gifter, estimating each Gifter's overall sharing rate. In a matched non-social control condition, participants learned win/loss rates of four lotteries (represented by fractals) for the same partners.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Other (Gifters); observing their binary share/keep decisions toward third parties. |
| Target (learns about) | Other (Gifters); their generosity trait (overall sharing rate). |
| f, model | Bayesian belief updating (generic) |
| θ, parameters | none (Beta(1,1) ideal observer) |
| Y, fit to | choice behavior (participant probability estimates correlated with Bayesian ideal observer); neural activity (SPE and predictability used as parametric regressors in fMRI GLM) |

## Computational level

**Players:** Single agent (participant), multi-target (4 Gifters; 4 Lotteries; 48 third-party partners as passive recipients)

**Agent constellation:** Dyadic-observation (Participant repeatedly observes four distinct real "Gifters" making share/keep decisions with third-party partners and estimates each Gifter's generosity; multiple social targets, passive observation only, no network/hierarchy structure (the matched non-social Lottery condition is not itself social).)

**Topic (LLM generated):** Mentalizing and social inference; Affective, moral and prosocial learning; Trait and impression learning; Moral learning

**Agent goal:**

- Prediction: Estimating, before each outcome is revealed, the overall percentage of the time the current Gifter shares \$10 (or the current lottery wins), with prediction errors driving the update.
- Inference: Inferring each Gifter's underlying generosity (true sharing rates of 8%, 43%, 58% and 83%) from a sequence of binary share/keep decisions toward third parties.

**Partner type:** human (Four real female Gifters whose dictator-game decisions had genuinely been made earlier and had real consequences for 48 real partners; participants were informed of this and gender was matched to avoid cross-gender effects. Gifters never interact with the participant.)

**Setting:** lab

**Stimuli:** Color photographs of Gifters (faces), fractal images for Lotteries, binary outcome feedback (shared/kept in green/red text, or win/loss)

**Keywords:** fMRI, computational neuroscience, trait learning, prediction error, precuneus

### Main results and effect sizes

- Main Results:
- No significant differences in learning performance between Gifter and Lottery conditions (no main effect of Condition: F(1,75) = 0.12, n.s.)
- Conjunction analysis: domain-general SPE signals in bilateral dlPFC, dmPFC, and right lateral parietal cortex (all p(cluster) < 0.05, whole-brain corrected)
- Socially specific SPE signal (Gifter SPE > Lottery SPE) in precuneus (peak MNI: 6, -67, 31; 394 voxels, p(cluster) < 0.001, whole-brain corrected)
- Socially specific SPE also in right thalamus (peak MNI: 12, -16, 13; 49 voxels, p(cluster) = 0.012, SVC) and trending in right caudate (peak MNI: 21, -16, 22; 23 voxels, p(cluster) = 0.058, SVC)
- Social SPE in precuneus was in a distinct subregion from the main effect (Gifters > Lotteries) cluster in Pc/PCC
- Main effect Gifters > Lotteries at estimate: large clusters in right STS/TPJ/angular gyrus (2475 voxels), mPFC (1809 voxels), left TPJ (1567 voxels), Pc/PCC (893 voxels)
- Bilateral amygdala showed greater response for Gifter vs. Lottery outcomes but not estimates (left: peak -27, -1, -20, 32 voxels, p = 0.009 SVC; right: peak 27, -7, -20, 18 voxels, p = 0.021 SVC)
- No regions showed socially specific predictability signals (Gifter predictability > Lottery predictability did not survive correction)
- Effect sizes: Not reported as Cohen's d or similar standardized measures; results reported as cluster sizes and peak t-values/p-values from whole-brain corrected SPM analyses.

**Effect sizes:**

- Main Results:
- No significant differences in learning performance between Gifter and Lottery conditions (no main effect of Condition: F(1,75) = 0.12, n.s.)
- Conjunction analysis: domain-general SPE signals in bilateral dlPFC, dmPFC, and right lateral parietal cortex (all p(cluster) < 0.05, whole-brain corrected)
- Socially specific SPE signal (Gifter SPE > Lottery SPE) in precuneus (peak MNI: 6, -67, 31; 394 voxels, p(cluster) < 0.001, whole-brain corrected)
- Socially specific SPE also in right thalamus (peak MNI: 12, -16, 13; 49 voxels, p(cluster) = 0.012, SVC) and trending in right caudate (peak MNI: 21, -16, 22; 23 voxels, p(cluster) = 0.058, SVC)
- Social SPE in precuneus was in a distinct subregion from the main effect (Gifters > Lotteries) cluster in Pc/PCC
- Main effect Gifters > Lotteries at estimate: large clusters in right STS/TPJ/angular gyrus (2475 voxels), mPFC (1809 voxels), left TPJ (1567 voxels), Pc/PCC (893 voxels)
- Bilateral amygdala showed greater response for Gifter vs. Lottery outcomes but not estimates (left: peak -27, -1, -20, 32 voxels, p = 0.009 SVC; right: peak 27, -7, -20, 18 voxels, p = 0.021 SVC)
- No regions showed socially specific predictability signals (Gifter predictability > Lottery predictability did not survive correction)
- Effect sizes: Not reported as Cohen's d or similar standardized measures; results reported as cluster sizes and peak t-values/p-values from whole-brain corrected SPM analyses.

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (Gifters — 4 real individuals) [social] |
| Source content | action/policy (binary share/keep decisions toward third-party partners) [social] |
| Target type | other (Gifters) [social] |
| Target content | state (mental state; trait — generosity/selfishness) [social] |

## Algorithmic level

**Winning model:** Bayesian learner with Beta(1,1) flat prior; Estimate_t = (1 + num_shares_t) / [(1 + num_shares_t) + (1 + num_keeps_t)]. Used as ideal observer benchmark, not fitted to behavior.

**Family:** Bayesian belief updating (generic)

**Family, as the paper names it (from the paper):** Bayesian belief updating

**Class:** Belief updating (ideal observer benchmark)

**MB / MF / Bayesian:** Bayesian

**Learning algorithm class (LLM generated):** Bayesian or probabilistic inference

**Parameters** ([S] marks a social parameter):

- No free parameters. The Bayesian learner uses a flat Beta(1,1) prior and updates analytically given observed outcomes. Participant estimates were correlated with ideal Bayesian estimates (participants with r < 0.2 excluded as poor learners).
- The fMRI parametric regressors (predictability and SPE) were derived from participant behavior, not model-fitted:
- Predictability(t) = |P(share_t) - 0.5| (derived from participant's own estimates)
- SPE(t) = |Outcome - P(share_t)| (unsigned prediction error from participant's estimate)

**Update rule (LLM generated):**

```text
Methods 'Bayesian learner analysis' (p. 4): Estimate_t = (1 + num_shares_t) / [(1 + num_shares_t) + (1 + num_keeps_t)], 'in which Estimate_t is the generosity estimate following the observation of outcome_t and the variables num_shares_t and num_keeps_t refer to the total number of times including trial t that the Gifter has shared or kept, respectively' [Beta(1,1) prior]
```

**Social parameter(s):** None explicitly — the model is the same for social and non-social conditions. Social specificity is assessed at the neural level (Gifter SPE > Lottery SPE contrast), not via a social parameter in the computational model.

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| Bayesian ideal observer (Beta-Binomial) | Bayesian belief updating | 0 | correlation with participant estimates |

**Comparison metric:** Pearson correlation between Bayesian learner estimates and participant estimates (used for participant inclusion, not model comparison per se). No formal model comparison across multiple models.

**Fitting method:** params-calculated-independently (Bayesian ideal observer estimates calculated analytically; SPE and predictability derived from participant's own trial-by-trial estimates, not fitted)

**Fitted data:** choice behavior (participant probability estimates correlated with Bayesian ideal observer); neural activity (SPE and predictability used as parametric regressors in fMRI GLM)

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | No |
| 3. Simulate, simulate, simulate | No |
| 4. Fit the parameters | No |
| 5. Check parameter recovery | not scored |
| 6. Check model recovery | No |
| 7. Fit real data and compare models | No |
| 8. Validate the winning model | Partial |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | Partial |

## Implementation level

**fMRI model type:** model-based fMRI (parametric regressors) — GLM with participant-derived predictability and SPE as parametric modulators; also conjunction analyses and ROI analyses with leave-one-out functional ROI definition.

**Analysis type:** both (whole-brain cluster-corrected analyses plus small-volume correction ROI for subcortical regions: bilateral amygdalae, bilateral thalamus, bilateral caudate using AAL atlas)

**Contrasts:**

- Gifter indicators > Lottery indicators at estimate period (main effect, social processing)
- Gifter indicators > Lottery indicators at outcome period (main effect, social processing)
- Conjunction [Gifter predictability & Lottery predictability] (domain-general predictability)
- Conjunction [Gifter SPE & Lottery SPE] (domain-general SPE
- bilateral dlPFC, dmPFC, right lateral parietal)
- Gifter SPE > Lottery SPE (socially specific SPE
- precuneus, right thalamus, right caudate trending)
- [Gifter_Estimate > Lottery_Estimate] - [Gifter_Outcome > Lottery_Outcome] (interaction
- bilateral amygdala)

**Key regions:** caudate, mPFC, dmPFC, dlPFC, PCC, TPJ, STS, AI, amygdala, precuneus, parietal, thalamus

**Regions, atlas parcels of the reported peaks (LLM generated):** vmPFC, PCC/precuneus, dmPFC, STS, TPJ, amygdala, hippocampus

### Peak coordinates (MNI)

| Region | x | y | z |
|---|---:|---:|---:|
| Right dlPFC (Frontal_Mid_R / Frontal_Inf_Oper_R) | 48 | 8 | 31 |
| Right lateral parietal (Angular_R / Parietal_Inf_R) | 36 | -55 | 52 |
| Left dlPFC (Frontal_Inf_Oper_L / Precentral_L) | -51 | 17 | 34 |
| dmPFC (Supp_Motor_Area_L / Frontal_Sup_Medial_R) | -6 | 14 | 49 |
| Precuneus | 6 | -67 | 31 |
| Right thalamus | 12 | -16 | 13 |
| Right caudate (trending) | 21 | -16 | 22 |
| Right STS/Angular/TPJ | 42 | -52 | -20 |
| mPFC (Frontal_Sup_Medial) | 6 | 50 | 37 |
| Left TPJ (Temporal_Mid_L) | -45 | -64 | 19 |
| Precuneus/PCC | 0 | -52 | 34 |
| Right IFG | 33 | 35 | -26 |
| Left temporal pole | -39 | 14 | -20 |
| Right Angular/TPJ | 51 | -58 | 28 |
| Left MTG | -60 | -55 | 16 |
| Precuneus/PCC | 6 | -55 | 40 |
| Left amygdala | -27 | -1 | -20 |
| Right amygdala | 27 | -7 | -20 |
| Left supramarginal | -60 | -31 | 37 |
| SMA/midcingulate | -3 | -7 | 64 |
| Right occipitotemporal | 36 | -64 | -8 |
| Left occipitotemporal | -39 | -70 | -8 |
| Right precentral | 21 | -19 | 64 |

## Study methodology, limitations and future directions

**Study design:** experiment (within-subject social (Gifter/generosity) vs non-social (Lottery) learning conditions)

**Field of study:** Neuroscience

**Method:** fMRI

**Population:** healthy adults (19–37)

**Sample size:** N = 26 (from 30 scanned; 4 excluded: 1 excessive head motion, 3 poor behavioral performance; all female; median age = 23.5 years, range 19-37)

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Role of modeling:** outcome / biomarker (Model-derived SPE was used as a parametric fMRI regressor and compared across conditions; social prediction error (Gifter SPE > Lottery SPE) was represented in a distinct precuneus subregion, whereas domain-general PE appeared in dlPFC/dmPFC.)

**Code / repository:** not reported

**Limitations (from the paper):**

- First, the social condition was minimally social, distinguished from non-social learning only by the presence of a face and participant knowledge that they were viewing behavior of real individuals, requiring only simple stimulus-outcome associativity with little abstraction or complexity found in real-world social behavior
- Second, no regions reflected predictability specifically for Gifters and not Lotteries, and no person-specific learning signals were found in TPJ, possibly because participants were not required to actively mentalize
- Third, the authors note that future work should incorporate abstract nature of real-world social behaviors into more quantitative computational models.

**Future directions (from the paper):**

- Future work should incorporate the abstract nature of real-world social behaviors (e.g. Anita helped Noah finish his homework) into more quantitative computational models.
- A natural question to ask is whether more complex and/or abstract outcome behaviors engage the same regions.
- One possible mechanistic explanation is that SPE information in lateral fronto-parietal regions is forwarded to the precuneus
- these are but two possibilities of many that future studies will need to arbitrate between.
- Whether providing more specific information about value and context induces value-based computations and engages value-sensitive neural systems is a question future work will need to investigate directly.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: social; context: none |
| Algorithmic | general; source+target |
| Neural | dedicated |

## Fields flagged low or medium confidence

- `winning_model` (MEDIUM): The paper uses a Bayesian ideal observer as a benchmark/inclusion criterion and derives parametric regressors from participant behavior, but does not formally fit or compare computational models. The "model" is better described as an analytic benchmark.
- `model_comparison_metric` (LOW): No formal model comparison — only correlation between ideal observer and participant estimates for exclusion purposes.
- `effect_size` (MEDIUM): No standardized effect sizes (Cohen's d, r, etc.) reported; results given as cluster sizes, peak coordinates, and p-values from SPM analyses.
- `social_param` (MEDIUM): No social parameter in the model; social specificity assessed at neural level only.

## Task figure

![Task figure](../task_figures/a48b47874f742ff5e.jpg)

Automatically extracted from the paper PDF: the largest image on the page carrying the Figure 1 caption. Occasionally this is the wrong panel.

---

Study ID `a48b47874f742ff5e_s1` · [Open this study on the review website](../index.html#paper/stanley2016a)
