# Tarantola et al. (2017)

**Prior preferences beneficially influence social and non-social learning**

Tarantola, T., Kumaran, D., Dayan, P., & De Martino, B. (2017). Prior preferences beneficially influence social and non-social learning. *Nature Communications*, *8*, 817. https://doi.org/10.1038/s41467-017-00826-8

2017 · peer-reviewed journal · [DOI: 10.1038/s41467-017-00826-8](https://doi.org/10.1038/s41467-017-00826-8)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: none

Tags: behavioral, Healthy adults, Psychology

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Own preferences entered learning twice, as a prior over what the other person would choose and as a bias in responding, and the same happened when the task was not framed socially. Because tastes are correlated across people, this egocentric starting point improved rather than degraded performance, so what looks like a projection error is a serviceable default; knowledge of what is generally popular was recruited specifically when the target was a person.

**Research question (LLM generated):** Whether people's own preferences bias how they learn someone else's, and whether that bias helps or hurts.

**Study focus (LLM generated):** Learning others' food preferences (social projection / egocentric bias in preference learning)

**Task description:** Participants first expressed their own food preferences via bidding and forced-choice tasks, then learned which of 20 snack pairs a partner had chosen by making predictions and receiving probabilistic feedback (80% accurate) over 30 trials per pair (600 trials total). A second group performed the identical task but was not told the items reflected another person's choices.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | World; probabilistic binary feedback on correctness of prediction (80% accurate yellow box) |
| Target (learns about) | Other (partner); food preference choices |
| f, model | Bayesian belief updating (generic) |
| θ, parameters | beta_deltav (preference weight on prior), beta_rho (item-popularity weight on prior), ω (drift weight), κ (preference weight on starting-point bias), a (threshold), s (non-decision time) |
| θ, social parameter | HIGH confidence |
| Y, fit to | choice behavior, response times |

## Computational level

**Players:** Single agent (participant), single target (one randomly assigned pilot participant whose choices were learned). Between-subjects: social group (n=31) and non-social group (n=30).

**Agent constellation:** Dyadic-observation (Participant learns the food preferences of one randomly assigned pilot 'partner' via probabilistic feedback over 600 trials; a single non-live target with no back-and-forth exchange. (The non-social control group within the same study is not a separate study_id per the manifest, so only the social condition is coded here; both groups share the same underlying task structure.))

**Topic (LLM generated):** Mentalizing and social inference; Affective, moral and prosocial learning; Preference learning; Self-other distinction

**Agent goal:**

- Prediction: Predicting, on each of 600 trials, which of two snack items the assigned partner had chosen, with 80% accurate feedback.
- Inference: Inferring the partner's underlying food preferences (their relative values over 20 snack pairs) from noisy feedback, starting from the participant's own preferences as a prior.

**Partner type:** human (A real, randomly assigned pilot participant whose actual snack choices were the learning target; never met or interacted with.)

**Setting:** lab

**Stimuli:** Food snack images (40 items in 20 pairs), binary probabilistic feedback (yellow box around one item)

### Main results and effect sizes

- Preference congruence (Δv) significantly predicted accuracy across all trials in both social (coefficient=0.56, SE=0.04, z=13.9) and non-social (coefficient=0.44, SE=0.03, z=13.1) groups
- Preference congruence significantly predicted faster RTs for preference-congruent responses in both groups (social: coefficient=-0.12, SE=0.01, t=-12.3; non-social: coefficient=-0.08, SE=0.01, t=-8.7)
- Social group performed significantly better on first trials than non-social group (coefficient=0.38, SE=0.13, z=2.9)
- Item popularity significantly improved first-trial performance more in the social than non-social group (group x popularity interaction: χ2(1)=5.7, p=0.017)
- Dual influence model (priors + choice bias) best predicted behavior in both groups (social ELPD=-8,077.8; non-social ELPD=-11,141.8), significantly outperforming the second-best influenced choice model (ELPD difference=82.1/117.2, SE=19.4/20.4)
- Adding item popularity further improved the model for the social group (ELPD difference=59.6, SE=15.4) but not non-social (ELPD difference=17.5, SE=10.8)
- Simulations showed dual influence strategy outperformed neutral learner by mean 0.71 percentage points; was near-optimal for p(random) between 0.05 and 0.37

**Effect sizes:**

- Effect of Δv on performance (social, all trials): coefficient=0.56, SE=0.04, z=13.9
- Effect of Δv on performance (non-social, all trials): coefficient=0.44, SE=0.03, z=13.1
- Effect of Δv on RT (social): coefficient=-0.12, SE=0.01, t=-12.3, χ2(1)=151.0
- Effect of Δv on RT (non-social): coefficient=-0.08, SE=0.01, t=-8.7, χ2(1)=74.6
- Social group first-trial advantage: coefficient=0.38, SE=0.13, z=2.9
- Correlation between own preference and others' preference: Pearson's r=0.48
- Dual influence vs influenced choice ELPD difference: 82.1 (SE=19.4) social; 117.2 (SE=20.4) non-social

### Source and target

| Role | Coded value |
|---|---|
| Source type | world [non-social] |
| Source content | outcome [non-social] |
| Target type | other (randomly assigned partner) [social] |
| Target content | action/policy (food preference choices) [social] |

## Algorithmic level

**Winning model:** Bayesian dual influence model with item popularity: Bayesian belief updating with preference-influenced prior (softmax of Δv and item popularity ρ) feeding into DDM with preference-influenced starting point bias. P(A)_{n=1} = 1/(1+e^{-(β_Δv·Δv + β_ρ·ρ)}); drift d_n = ω·(P(A|data_n) - P(B|data_n)); starting point z = 1/(1+e^{-κ·Δv})

**Family:** Bayesian belief updating (generic)

**Family, as the paper names it (from the paper):** Drift-diffusion

**Class:** Prediction error learning (Bayesian updating) + evidence accumulation (DDM)

**MB / MF / Bayesian:** Bayesian

**Learning algorithm class (LLM generated):** Bayesian or probabilistic inference

**Parameters** ([S] marks a social parameter):

- MEDIUM confidence -- exact numerical point estimates for β_Δv, β_ρ, κ group means are derived from simulation parameter descriptions and graphical displays (Fig. 6b) rather than being explicitly reported in a table. The values ω=1.53 and a=2.10 are stated in the figure caption for Fig. 7.

**Update rule (LLM generated):**

```text
Methods, 'Bayesian learning models', Eq. 6 (p. 12): P(A|data_{n+1}) = P(data_n|A)P(A|data_{n=1}) / (P(data_n|A)P(A|data_n) + P(data_n|B)(1 − P(A|data_n))), 'where A is the correct item, B is the incorrect item and n is the trial number for that particular item pair'; likelihoods Eq. 7: P(data_n|A) = n!/(x!(n−x)!) 0.8^x 0.2^{n−x}, x = Σ_{i=1}^{n} feedback_{n=i}; Eq. 8: P(data_n|B) = n!/(x!(n−x)!) 0.2^x 0.8^{n−x}; prior at n = 1 (dual influence model with item popularity), Eq. 4 (p. 6): P(A)_{n=1} = 1 / (1 + e^{−(β_Δv Δv + β_ρ ρ)}); drift rate Eq. 3 (p. 7): d_n = ω(P(A|data_n) − P(B|data_n)); starting point Eq. 2: z = 1 / (1 + e^{−κΔv})
```

**Social term (LLM generated):**

```text
Eq. 4 (p. 6): P(A)_{n=1} = 1 / (1 + e^{−(β_Δv Δv + β_ρ ρ)}), where Δv is the participant's own bid difference (preference projection onto the other) and ρ 'the ratio of other participants who bid more for the correct item minus 0.5' (item popularity), 'For the social group, this factor allows participants to incorporate their knowledge about the popularity of the different items into their priors'
```

**Social parameter(s):** HIGH confidence -- clearly described in text.

**Social parameter, fitted value:** HIGH confidence

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| Neutral model | Bayesian + DDM | 3 | ELPD (LOO-CV) |
| Influenced prior model | Bayesian + DDM | 4 | ELPD (LOO-CV) |
| Influenced choice model | Bayesian + DDM | 4 | ELPD (LOO-CV) |
| Dual influence model | Bayesian + DDM | 5 | ELPD (LOO-CV) |
| Dual influence model with item popularity | Bayesian + DDM | 6 | ELPD (LOO-CV) |

**Comparison metric:** Expected log pointwise predictive density (ELPD) via leave-one-out cross-validation (LOO-CV), compared using two-tailed t-tests of ELPD differences with standard errors.

**Fitting method:** individual-level-fit (hierarchical Bayesian estimation using No-U-Turn Sampling in Stan; group-level hyperparameters with participant-level parameters)

**Fitted data:** choice behavior, response times

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | Yes |
| 3. Simulate, simulate, simulate | Partial |
| 4. Fit the parameters | Yes |
| 5. Check parameter recovery | No |
| 6. Check model recovery | No |
| 7. Fit real data and compare models | Yes |
| 8. Validate the winning model | Yes |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | Yes |

## Implementation level

**fMRI model type:** none

**Analysis type:** N/A

**Contrasts:**

- N/A (behavioral study only)

**Key regions:** N/A (no neuroimaging)

### Peak coordinates (MNI)

N/A (no neuroimaging)

## Study methodology, limitations and future directions

**Study design:** experiment (social vs non-social framing of the same learning task (between-groups); preference congruence within task)

**Field of study:** Psychology

**Method:** behavioral

**Population:** healthy adults (19–51)

**Sample size:** N=61 total (social group: N=31 after 2 exclusions from 33 recruited, 21 female, ages 19-51, mean=26.7, SD=8.3; non-social group: N=30 after 5 exclusions from 35 recruited, 25 female, ages 18-48, mean=24.8, SD=6.7). Pilot: N=12 (9 female, ages 19-37, mean=25.8, SD=5.1) for generating partner preference data.

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Role of modeling:** characterization (A dual-influence learning + drift-diffusion model showed participants' own preferences biased both the learning prior and the choice process in both groups, while an item-popularity term improved the prior only in the socially-framed group.)

**Code / repository:** not reported

**Limitations (from the paper):**

- While our paradigm was designed to be somewhat naturalistic -- learning others' preferences often requires remembering discrete choices -- learning about others can also involve added layers of complexity"
- "certain types of preference information might be useful for inferring more general features of others' personalities, which can in turn help us predict how they might behave in other contexts"
- "another open question is whether the biases we observe in both social and non-social groups are sensitive to the level of noise in the environment"
- "our task used a stable level of stochasticity -- correct answers being indicated with a probability of 0.8 -- while many natural reward environments contain volatility

**Future directions (from the paper):**

- More complex and hierarchical versions of our model might help to illuminate how one's own preferences, or more broadly one's self-image, influence these types of social inference.
- Another open question is whether the biases we observe in both social and non-social groups are sensitive to the level of noise in the environment.
- Future work might also investigate whether the order and speed at which different stimulus associations are processed affect behavior.
- Further behavioral and neuroimaging research could help specify in greater detail the temporal dynamics of the decision process.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: none; target: social; context: social |
| Algorithmic | structural; source |
| Neural | no imaging |

---

Study ID `a8f9db013045d1900_s1` · [Open this study on the review website](../index.html#paper/tarantola2017a)
