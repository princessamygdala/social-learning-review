# Hertz et al. (2021)

**Trusting and learning from others: immediate and long-term effects of learning from observation and advice**

Hertz, U., Bell, V., & Raihani, N. (2021). Trusting and learning from others: immediate and long-term effects of learning from observation and advice. *Proceedings of the Royal Society B: Biological Sciences*, *288*(1961), 20211414. https://doi.org/10.1098/rspb.2021.1414

2021 · peer-reviewed journal · [DOI: 10.1098/rspb.2021.1414](https://doi.org/10.1098/rspb.2021.1414) · [code/repository](https://osf.io/kxwtn/)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 4

Tags: preregistered, code available, online, Healthy adults, Psychology

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Advice was followed more readily than an observed choice, and its benefit persisted rather than fading, acting less like a one-off adjustment to the value of an option and more like a lasting increase in confidence in one's own decisions. Paranoia reduced the use of advice specifically while leaving observational copying unaffected, which separates trusting a communicator from learning by watching.

**Research question (LLM generated):** Whether explicit advice and an observed choice from the same expert are used differently, both immediately and over the rest of a learning episode.

**Study focus (LLM generated):** Social learning from advice vs. observation; trust and paranoia effects on social information use

**Task description:** In a two-armed bandit fishing task, participants chose between two lakes over 15 trials per block, receiving stochastic reward feedback. After the first 4 trials, social information (advice from or observed choice of an expert) was presented once, always indicating the higher-paying option; a control block provided no social information.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Other (expert player); expert's choice or recommendation indicating which lake to choose |
| Target (learns about) | World; which lake/option has higher expected reward (non-social stimulus value) |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | β, α, Qboost_Advice, Qboost_Observation, betaBoost_Advice, betaBoost_Observation |
| θ, social parameter | Qboost_Advice |
| Y, fit to | choice behavior |

## Computational level

**Players:** Single agent (participant), single demonstrator (expert player, not a real participant; computer-generated social information)

**Agent constellation:** Dyadic-observation (A single computer-generated 'expert player' either broadcast advice or had its choice observed once per block; the expert does not react to the participant, so this is one-way observation from a single source, not a live two-way exchange.)

**Topic (LLM generated):** Advice, instruction and communicated information; Learning strategies, modalities and selection; Advice taking; Source credibility and expertise; Observational learning; Individual versus social learning trade-off

**Agent goal:**

- Prediction: Predicting which of the two lakes yields the higher number of fish, given overlapping reward distributions (means 5.5 vs 4, sigma 1.7).
- Evaluation: Updating Q values for each lake from experienced catches, with social information modeled as a one-off boost to the Q value (Qboost) and to the choice temperature (betaBoost) of the recommended lake.
- Action / policy: Deciding on each trial whether to follow the adviser's or observed player's recommendation or to revert to trial-and-error choice based on one's own accumulated experience.

**Partner type:** artificial (The 'expert player' who advised or was observed was not a real participant; the social information was computer-generated and always pointed to the higher-paying lake.)

**Setting:** online

**Stimuli:** Two abstract lakes (named "Bagel" and "Pacman"), numeric fish reward feedback, text-based social information framing (advice vs. observation)

**Keywords:** reinforcement learning, advice, reputation, paranoia, trust, social learning

### Main results and effect sizes

- Main Results:
- Participants more likely to immediately follow advice than to copy observed choice (chi-squared = 45.9, p < 0.001)
- Paranoia negatively associated with advice-following but not observation-copying (chi-squared = 6.18, p = 0.045)
- Long-term performance higher in advice than observation or control (chi-squared = 28.5, p < 0.001)
- Advice led to faster convergence to good option than observation/control (chi-squared = 8.63, p = 0.013)
- Bimodal distribution of beta-boost: ~39% high beta-boost in advice condition, ~34% in observation condition
- High beta-boost participants responded faster (chi-squared = 10.39, p = 0.0012) and earned more reward (chi-squared = 224.89, p < 0.0001)
- Paranoia associated with lower beta-boost values overall (chi-squared = 5.46, p = 0.02)

**Effect sizes:**

- No standardized effect sizes (Cohen's d, r, eta-squared, etc.) reported; only chi-squared and t-statistics with p-values. Flagged in concerns.

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (expert player) [social] |
| Source content | action/policy (expert's choice or recommendation of which lake to fish) [social] |
| Target type | world (reward environment) [non-social] |
| Target content | stimulus (which lake/option has higher expected reward) [non-social] |

## Algorithmic level

**Winning model:** Q-learning with Qboost (immediate value boost, 2 params: Qboost_Advice, Qboost_Observation) and beta-boost (long-term precision boost, 2 params: beta-Boost_Advice, beta-Boost_Observation); total 6 free params: {beta, alpha, Qboost_Advice, Qboost_Observation, beta-Boost_Advice, beta-Boost_Observation}

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Rescorla-Wagner

**Class:** Prediction error learning

**MB / MF / Bayesian:** MF

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- beta: inverse temperature / precision parameter. Median = 8.57, Mean = 15.2 [range 0.1-50]
- alpha: learning rate. Median = 0.49, Mean = 0.52 [range 0.05-0.95]
- Qboost_Advice [S]: immediate value boost for advised option. Median = 1, Mean = 0.85 [range 0-1]
- Qboost_Observation [S]: immediate value boost for observed option. Median = 1, Mean = 0.80 [range 0-1]
- beta-Boost_Advice [S]: long-term precision parameter after advice. Median = 15.2, Mean = 25.0 [range 0.1-50]
- beta-Boost_Observation [S]: long-term precision parameter after observation. Median = 14.1, Mean = 23.5 [range 0.1-50]

**Update rule (LLM generated):**

```text
Eq. (3.1), Results 'computational model' section (p. 6): Q_LakeA(t+1) = Q_LakeA(t) + α · (Fish(t) − Q_LakeA(t)); choice Eq. (3.2): p(Choose Lake A) = exp(β · Q_LakeA) / (exp(β · Q_LakeA) + exp(β · Q_LakeB))
```

**Social term (LLM generated):**

```text
No equation; prose only (same section, p. 6): 'To account for the immediate learning effect, the model included two free parameters, {Qboost_Advice, Qboost_Observation}, that determined the value of the option indicated by social information. When these parameters are set to 1, the value of the lake indicated by the social information reaches maximum level in the trial after advice'; 'the model included an additional two free parameters, {βboost_Advice, βboost_Observation}, which were used to set the value of the precision parameter β after the social information is given'
```

**Social parameter(s):** Qboost_Advice/Observation: immediate one-trial value boost to the socially indicated option (sets Q-value to max when = 1). beta-Boost_Advice/Observation: post-social-information precision parameter governing long-term exploitation vs. exploration of socially indicated option.

**Social parameter, fitted value:** Qboost_Advice = 0.85 (range 0–1)

### Model comparison

- Only one model was tested. No model comparison was performed.
- [{"name": "Q-learning with Qboost + betaBoost", "family": "Q-learning", "n_params": 6, "metric": "log-likelihood (individual fitting)"}]

**Comparison metric:** N/A (only one model fitted; log-likelihood reported per individual)

**Fitting method:** individual-level-fit (L-BFGS-B constrained quasi-Newton optimization via R optim function, fitted independently per participant)

**Fitted data:** choice behavior

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | No |
| 3. Simulate, simulate, simulate | Yes |
| 4. Fit the parameters | Yes |
| 5. Check parameter recovery | No |
| 6. Check model recovery | No |
| 7. Fit real data and compare models | No |
| 8. Validate the winning model | Partial |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | Yes |

## Implementation level

**fMRI model type:** none

**Analysis type:** N/A

**Contrasts:**

- N/A (no neuroimaging)

**Key regions:** N/A (no neuroimaging)

### Peak coordinates (MNI)

N/A (no neuroimaging)

## Study methodology, limitations and future directions

**Study design:** experiment (social information condition: advice vs observation vs control (within-subject))

**Field of study:** Psychology

**Method:** behavioral / online

**Population:** healthy adults (M=29.2)

**Sample size:** N = 1492 (after 6 excluded for incomplete data from original 1498; 592 F, 895 M, 11 non-binary/other; mean age 29.2, SD = 10.4); online participants via Prolific Academic

**Publication type:** peer-reviewed journal

**Preregistered:** Yes (https://aspredicted.org/blind.php?x=q49c3q)

**Role of modeling:** outcome / biomarker (q-learning parameters were compared across conditions and linked to trait paranoia; Qboost and betaboost were higher for advice than observation, and higher paranoia was associated with lower betaboost (less long-term exploitation of social information).)

**Code / repository:** [https://osf.io/kxwtn/](https://osf.io/kxwtn/)

**Limitations (from the paper):**

- Data came from UK-based participants recruited via Prolific Academic, limiting generalizability to other groups and contexts
- the experimental design is an engineered situation that may not reflect complexity of real-world social learning
- social information was always on-average informative, not reflecting the potential range of advice accuracy in broader social situations
- did not ask participants whether they perceived advice vs. observation as differentially reliable or felt obliged to follow social information
- some tendency to follow advice could be explained by normative expectation rather than trust.

**Future directions (from the paper):**

- Future work will explore how information reliability affects how people use (and continue to use) information received via advice versus observation.
- We believe this would be a fruitful avenue for further exploration, as one might predict that intentionally broadcast information might generally be more likely to be faithfully transmitted, copied and assimilated.
- No studies of producer-scrounger dynamics in non-human species have explored whether information gleaned through advice is treated differently to information transmitted via observation, nor whether the effects vary over the short and long term.
- The data all came from UK-based Prolific participants, so it is not clear how these findings generalize to other groups and contexts.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: none; context: partly |
| Algorithmic | parametric; source+target |
| Neural | no imaging |

## Fields flagged low or medium confidence

- effect_size: LOW -- no standardized effect sizes reported; only chi-squared and t-statistics with p-values
- model_comparison_metric: LOW -- N/A because only one model was tested
- wc_guidelines Rule 8: MEDIUM -- simulations demonstrate qualitative fit but no formal posterior predictive check
- social agent authenticity: MEDIUM -- social information was computer-generated, not from a real expert player; this is stated in the methods but could affect interpretation

---

Study ID `a4af8527b1cc684fd_s1` · [Open this study on the review website](../index.html#paper/hertz2021b)
