# Dun et al. (2024)

**Assessing social anhedonia in a transdiagnostic sample: Insights from a computational psychiatry lens**

Harl'e, K. M., Dun, D. N., Spadoni, A. D., Howlett, J. R., & Simmons, A. N. (2024). Assessing social anhedonia in a transdiagnostic sample: Insights from a computational psychiatry lens. *Journal of Mood & Anxiety Disorders*, *8*, 100088. https://doi.org/10.1016/j.xjmad.2024.100088

2024 · peer-reviewed journal · [DOI: 10.1016/j.xjmad.2024.100088](https://doi.org/10.1016/j.xjmad.2024.100088)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: none

Tags: Wilson–Collins validated (simulation, parameter and model recovery, posterior predictive checks), fMRI · neural, Clinical or lesion, Neuroscience

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Participants tracked which partners gave compliments using belief updating that assumed a changing world, but the expected relation to anhedonia did not appear: social connectedness and anxiety were what related to how well the model described a person and to approval-maximizing choice, and anxiety accompanied weaker cingulate responses to positive social prediction errors. The result does not support social anhedonia as a learning deficit in this sample. Correction: this overstates a null. The paper reports that its social connectedness measure and anxiety both predicted more compliment-maximizing choice, and that the broader pleasure scale was not reliably associated once those two were accounted for while pointing the same way. [corrected 2026-09-30]

**Research question (LLM generated):** Whether social anhedonia in a trauma-exposed sample manifests as impaired learning to obtain social approval.

**Study focus (LLM generated):** Social reward learning / social anhedonia -- investigating computational and neural mechanisms of social reward exploration (learning to maximize compliments from unknown partners) in trauma-exposed Veterans with varying anhedonia and anxiety.

**Task description:** In the Flattery Learning Instrumental Reward Task (FLIRT), participants completed 20 two-armed bandit games (15 trials each) in which they chose between two unknown partners to maximize compliments; partners' compliment rates were drawn from a Beta distribution and unknown to participants, who were told partners selected compliments based on seeing their photograph.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Other (unknown social partners); compliment/non-compliment feedback |
| Target (learns about) | Other (unknown social partners); partner's compliment rate / positive evaluation |
| f, model | hidden Markov or change-point model |
| θ, parameters | m0 (prior mean), γ (stability), b (inverse temperature) |
| θ, social parameter | gamma |
| Y, fit to | Choice behavior |

## Computational level

**Players:** Single agent (participant), multi-target (2 unknown partners per game, 40 total across 20 games)

**Agent constellation:** Group [medium confidence] (On each of 20 games, participants chose between two simultaneously available unknown partners (a 2-armed bandit) to maximize compliments; partners are passive reward sources that do not respond to the participant. Coded as Group given more than one simultaneously-present partner per game, though this is a smaller-scale case than a typical 'crowd' and could arguably be seen as two parallel dyadic-observation relationships.)

**Topic (LLM generated):** Self in the social world; Affective, moral and prosocial learning; Social approval and self-esteem; Social affiliation and relational value; Exploration and exploitation

**Agent goal:**

- Prediction: Predicting which of the two unknown partners is more likely to return a compliment rather than a plain greeting on the next token placement.
- Evaluation: Valuing compliments as social reward, indexed by reward prediction error responses to compliment versus non-compliment outcomes in dorsal ACC and left inferior parietal lobule.
- Action / policy: Choosing which partner to place each token with across 20 games of 15 trials, trading exploration of the unknown partner against exploiting the one anticipated to compliment most.

**Partner type:** artificial (Partners were neutral-expression male photographs from a public selfie database; compliment rates were experimentally fixed and drawn from a Beta distribution, with no real partner behind them.)

**Setting:** lab

**Stimuli:** Neutral male face photographs (partners), text compliments (e.g., "You are intelligent") or "Hello, " token-based choice interface

**Keywords:** Anhedonia, Social anhedonia, Social reinforcement learning, Social connectedness, Anxiety

### Main results and effect sizes

- Participants learned to choose the best partner over time (OR = 1.29, 95% CI = [1.22, 1.38])
- DBM won model comparison; 94% of participants best fit by DBM; average predictive accuracy = 75% (95% CI = [71, 78])
- Higher social connectedness associated with higher DBM predictive accuracy (beta = 0.51, 95% CI = [0.11, 0.94])
- Higher anxiety associated with higher DBM predictive accuracy (beta = 0.57, 95% CI = [0.13, 1.00])
- Higher social connectedness associated with more compliment-maximizing choices (OR = 1.41, 95% CI = [1.08, 1.82])
- Higher anxiety associated with more compliment-maximizing choices (OR = 1.36, 95% CI = [1.08, 1.73])
- RPE-modulated activation greater for compliment vs. non-compliment in dACC (z = 3.89, p < .001; Cohen's d = 0.75) and left IPL (z = 3.96, p < .001; Cohen's d = 0.91)
- Higher anxiety associated with lower positive RPE activation in dACC (beta = -0.51, 95% CI = [-0.99, -0.10])

**Effect sizes:**

- Participants learned to choose the best partner over time (OR = 1.29, 95% CI = [1.22, 1.38])
- DBM won model comparison; 94% of participants best fit by DBM; average predictive accuracy = 75% (95% CI = [71, 78])
- Higher social connectedness associated with higher DBM predictive accuracy (beta = 0.51, 95% CI = [0.11, 0.94])
- Higher anxiety associated with higher DBM predictive accuracy (beta = 0.57, 95% CI = [0.13, 1.00])
- Higher social connectedness associated with more compliment-maximizing choices (OR = 1.41, 95% CI = [1.08, 1.82])
- Higher anxiety associated with more compliment-maximizing choices (OR = 1.36, 95% CI = [1.08, 1.73])
- RPE-modulated activation greater for compliment vs. non-compliment in dACC (z = 3.89, p < .001; Cohen's d = 0.75) and left IPL (z = 3.96, p < .001; Cohen's d = 0.91)
- Higher anxiety associated with lower positive RPE activation in dACC (beta = -0.51, 95% CI = [-0.99, -0.10])

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (unknown partners) [social] |
| Source content | outcome (compliment vs. no compliment) [social] |
| Target type | other (unknown partners) [social] |
| Target content | state (mental state; partner's positive evaluation / compliment rate) [social] |

## Algorithmic level

**Winning model:** DBM -- Dynamic Belief Model (Bayesian inference with non-stationary assumption; 3 params: m0, gamma, b)

**Family:** hidden Markov or change-point model

**Family, as the paper names it (from the paper):** Bayesian belief updating

**Class:** Prediction error learning / belief updating

**MB / MF / Bayesian:** MB

**Learning algorithm class (LLM generated):** model-based RL

**Parameters** ([S] marks a social parameter):

- m0 (prior mean): initial expected compliment rate; mean = 0.31, SD = 0.27
- gamma (stability parameter): perceived stationarity of compliment rates; mean = 0.62, SD = 0.25 [S -- reflects beliefs about stability of social partner's evaluation]
- b (softmax inverse temperature): reward maximization/exploitation; mean = 7.2, SD = 6.7

**Update rule (LLM generated):**

```text
p(μ_t^k = μ | μ_{t−1}^k) = γ δ(μ_{t−1}^k − μ) + (1 − γ) p0(μ); predictive distribution p(μ_t^k = μ | R^{t−1}, D^{t−1}) = γ p(μ_{t−1}^k = μ | R^{t−1}, D^{t−1}) + (1 − γ) p0(μ); posterior for the chosen option p(μ_t^k | R^t, D^t) ∝ P(R_t | μ_t^k) p(μ_t^k | R^{t−1}, D^{t−1}); estimate μ̂_t^k = E[μ_t^k | R^{t−1}, D^{t−1}] (Section 2.3.3 'Fixed and dynamic belief model (FBM/DBM)', J Mood Anxiety Disord 8:100088, p. 4)
```

**Social term (LLM generated):**

```text
No separate social term: R_t = 1 is a compliment from the chosen partner and μ_t^k is the hidden compliment rate of partner k; the prior p0(μ) has a fitted prior mean m0, 'initial expectation of how complimentary a stranger will be' (Section 2.3.3-2.4, p. 4); γ 'reflects the degree to which the compliment rates are perceived as stationary'
```

**Social parameter(s):** gamma (stability parameter) -- captures beliefs about whether social partners' positive evaluations are stable or volatile; m0 (prior mean) -- initial expectation of how complimentary a stranger will be [S]

**Social parameter, fitted value:** gamma = 0.62 (SD = 0.25)

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| WSLS (Win-Stay/Lose-Shift) | Heuristic | 2 | BIC |
| RW (Rescorla-Wagner) | Rescorla-Wagner | 3 | BIC |
| FBM (Fixed Belief Model) | Bayesian belief updating | 2 | BIC |
| DBM (Dynamic Belief Model) | Bayesian belief updating | 3 | BIC |

**Comparison metric:** BIC (Bayesian Information Criterion), compared via Bayesian mixed-effect linear model

**Fitting method:** Individual-level fit (maximum likelihood estimation with 10 random restarts per participant)

**Fitted data:** Choice behavior

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | Yes |
| 3. Simulate, simulate, simulate | Yes |
| 4. Fit the parameters | Yes |
| 5. Check parameter recovery | Yes |
| 6. Check model recovery | Partial |
| 7. Fit real data and compare models | Yes |
| 8. Validate the winning model | Partial |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | No |

## Implementation level

**fMRI model type:** Model-based fMRI (parametric regressors) -- GLM with RPE-weighted parametric modulators at outcome onset

**Analysis type:** Whole-brain (cluster-based correction via 3dClustSim; voxel-wise p < .001, cluster p < .05 corrected, minimum 14 contiguous voxels)

**Contrasts:**

- RPE-modulated activation to compliment outcomes > baseline (13 clusters
- whole-brain)
- RPE-modulated activation: compliment > no-compliment outcomes: dACC (BA 24
- z = 3.89, Cohen's d = 0.75) and left IPL (BA 40
- z = 3.96, Cohen's d = 0.91)
- Non-RPE-weighted: compliment > no-compliment (bilateral STG, left IFG, right MOG, left SFG)
- Multivariate Bayesian regression: anxiety predicts lower positive RPE dACC activation (beta = -0.51, 95% CI = [-0.99, -0.10])

**Key regions:** dACC, ACC, FFA, IFG

**Regions, atlas parcels of the reported peaks (LLM generated):** vmPFC, ACC, dlPFC, PCC/precuneus, STS

### Peak coordinates (MNI)

| Region | x | y | z |
|---|---:|---:|---:|
| dACC (compliment > non-compliment RPE) | -1 | -1 | 49 |
| Left IPL (compliment > non-compliment RPE) | -41 | -34 | 52 |
| Right Precentral Gyrus (RPE compliment) | 40 | -15 | 47 |
| Left IPL (RPE compliment) | -42 | -34 | 47 |
| Cingulate Gyrus BA 24 (RPE compliment) | 0 | 4 | 43 |
| Left Fusiform Gyrus BA 19 | -23 | -65 | -14 |
| Right Declive BA 37 | 35 | -56 | -21 |
| Left MTG BA 21 | -54 | -19 | -12 |
| Left MFG BA 6 | -32 | -6 | 56 |
| Left MFG BA 46 | -42 | 34 | 19 |
| Right Cuneus BA 7 | 5 | -69 | 29 |
| Right MFG BA 9 | 27 | 32 | 43 |
| Right MOG BA 18 | 22 | -93 | 4 |
| Left IFG BA 44 | -50 | 8 | 25 |
| Left STG BA 22 | -58 | -47 | 9 |

## Study methodology, limitations and future directions

**Study design:** observational

**Field of study:** Neuroscience

**Method:** fMRI (model-based fMRI with parametric RPE regressors)

**Population:** clinical (24–62)

**Sample size:** N = 33 trauma-exposed Veterans (ages 24-62, M = 41.6, SD = 10.5; 78.5% male); transdiagnostic (25% current MDD, 34.4% current PTSD, 53.1% current anxiety disorder)

**Publication type:** peer-reviewed journal

**Preregistered:** MEDIUM -- Not mentioned in paper

**Role of modeling:** mediator / correlate (Cross-sectional transdiagnostic sample; individual DBM predictive accuracy and ACC RPE activation correlated with social connectedness and anxiety, with no experimental manipulation (clinical variability treated as continuous individual differences, not a manipulated arm).)

**Code / repository:** not reported

**Limitations (from the paper):**

- Sample size relatively small and transdiagnostic, limiting generalizability to specific diagnostic groups
- statistical power limited for detecting small to moderate effects
- vast majority male Veterans with only male partners limits generalization to same-sex interactions for male Veterans
- self-report measures less optimal than real-life measurements
- brain-behavior association assessed within same sample clusters
- task had fixed bandit horizon and did not include social punishment learning
- including patients with severe mental illness would help sample broader range of social anhedonia

**Future directions (from the paper):**

- Future studies should investigate the potential impact of affect and clinical measures on social RPE within a-priori regions of interest.
- The present study should be replicated in a larger sample to improve precision of these effect estimates, and including patients with severe mental illness would help to sample a broader range of social anhedonia.
- A larger study should aim to include similar proportions of male and female participants, and with both male and female complimenting partners, in order to assess potential sex differences in social reinforcement learning.
- Future research should seek to examine whether model-based markers are predictive of real-life social engagement (e.g. with Ecological Momentary Assessment/EMA).
- Expanding the present paradigm to include non-stationary reward rates and punishment blocks would be an important next step, which may allow to further capture abnormalities in dynamic parameters.
- Future studies could also seek to determine what is a functionally optimal level of this social learning strategy, e.g. with a longer horizon and more complex social environment.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: social; context: none |
| Algorithmic | parametric; source+target |
| Neural | shared |

## Task figure

![Task figure](../task_figures/ab445c71d4d07759b.jpg)

Automatically extracted from the paper PDF: the largest image on the page carrying the Figure 1 caption. Occasionally this is the wrong panel.

---

Study ID `ab445c71d4d07759b_s1` · [Open this study on the review website](../index.html#paper/harle2024a)
