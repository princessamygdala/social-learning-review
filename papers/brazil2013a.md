# Brazil et al. (2013)

**Psychopathy-related traits and the use of reward and social information: A computational approach**

Brazil, I. A., Hunt, L. T., Bulten, B. H., Kessels, R. P. C., de Bruijn, E. R. A., & Mars, R. B. (2013). Psychopathy-related traits and the use of reward and social information: A computational approach. Frontiers in Psychology, 4, 952. https://doi.org/10.3389/fpsyg.2013.00952

2013 · peer-reviewed journal · [DOI: 10.3389/fpsyg.2013.00952](https://doi.org/10.3389/fpsyg.2013.00952)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 1

Tags: behavioral, Clinical or lesion, Psychiatry / Computational psychiatry

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Research question (LLM generated):** How much do individuals use reward-history information versus social advice to guide behavior during associative learning, and which psychopathy-related personality traits are linked to reduced use of each source of information.

**Study focus (LLM generated):** Learning from advice: how much weight individuals give to social advice from a putative partner versus their own reward history when both must be tracked simultaneously, and how that weighting covaries with psychopathy-related personality traits (Psychopathic Personality Inventory subscales) in a non-clinical female sample

**Task description:** Participants completed 290 trials of the Behrens et al. (2008) probabilistic decision task, repeatedly choosing between a blue and a green rectangle to accumulate points, with a trial-varying number of points shown on each option and the correct color revealed after each response. On every trial they also received a recommendation from an ostensible human partner (the experimenter, seated behind a screen), whose reliability and the reward probabilities of the two colors reversed independently across the session, so both sources had to be tracked separately.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | other (partner's trial-by-trial advice and its subsequent accuracy) jointly with world/self (own reward-outcome history on the chosen color) |
| Target (learns about) | other (partner's current advice fidelity/trustworthiness) jointly with world (probability that green vs blue is the rewarded option) |
| f, model | Bayesian belief updating (generic) |
| θ, parameters | γ_rewardhistory, γ_social, β |
| Y, fit to | choice behavior |

## Computational level

**Players:** Single agent (participant), dyadic (one ostensible human adviser, the experimenter as confederate; advice was in fact predetermined and computer-generated)

**Agent constellation:** Dyadic-observation

**Topic (LLM generated):** Advice, instruction and communicated information; Learning strategies, modalities and selection; Uncertainty and change; Advice taking; Source credibility and expertise; Social cue integration; Individual versus social learning trade-off; Uncertainty and change

**Agent goal:**

- Prediction: Predicting which colour (blue or green) will be rewarded on each trial from the tracked reward-history probability and the tracked probability that the partner's advice is truthful.
- Evaluation: Evaluating the expected value of each option by combining subjective probability with displayed reward magnitude, with gamma_social and gamma_rewardhistory scaling how much each information source influences choice.

**Partner type:** artificial (Advice was framed as coming from a human partner (the experimenter seated behind a shield, who went through the instructions with the participant), but 'in reality, the advice was computer-generated' and predetermined.)

**Setting:** lab

**Stimuli:** Blue and green rectangles, trial-varying point magnitudes (1-100) displayed on each option, a red advice box indicating the partner's recommended color, a red score bar with silver and gold monetary targets

### Main results and effect sizes

- Participants performed above chance: points earned (Mean = 10,372, SD = 780) exceeded the amount obtainable by guessing (Mean = 7,292, SD = 577); t(35) = 20.3 (no standardized effect size reported)
- After fitting, the model correctly predicted the chosen option on 80.6 +/- 7.2% of trials (mean +/- SD)
- Variable selection (CATREG with lasso) selected Stress Immunity and Fearlessness as the PPI subscales contributing most to variance in gamma_rewardhistory, and Stress Immunity and Social Potency for gamma_social
- Use of reward history decreased with lower anxiety and higher fearlessness: gamma_rewardhistory with Stress Immunity (r = -0.36, 95% CI -0.60 to -0.04) and with Fearlessness (r = -0.34, 95% CI -0.59 to -0.02)
- Use of social advice decreased with perceived ability to manipulate others and with lower anxiety: gamma_social with Social Potency (r = -0.34, 95% CI -0.59 to -0.06) and with Stress Immunity (r = -0.32, 95% CI -0.57 to -0.02)
- Double dissociation supported by null cross-correlations: gamma_social with gamma_rewardhistory (r = 0.11, 95% CI -0.18 to 0.58), Fearlessness with gamma_social (r = -0.10, 95% CI -0.44 to 0.33), Social Potency with gamma_rewardhistory (r = -0.07, 95% CI -0.35 to 0.25)
- Model comparison favored the Bayesian volatility-tracking learner over a fixed-learning-rate Rescorla-Wagner variant: BIC favored the Bayesian model in 32/36 subjects (paired t-test on BICs, t(35) = 5.45); AIC favored it in 25/36 subjects
- Parameter estimates were robust to the learning scheme: gamma_social correlated r = 0.84 and gamma_rewardhistory r = 0.79 between the Bayesian and fixed-learning-rate models
- PPI scores in the experimental sample did not deviate from normality despite tail oversampling (all Kolmogorov-Smirnov Z <= 0.95)

**Effect sizes:**

- r = -0.36 (gamma_rewardhistory x Stress Immunity, 95% CI -0.60 to -0.04); r = -0.34 (gamma_rewardhistory x Fearlessness, 95% CI -0.59 to -0.02); r = -0.34 (gamma_social x Social Potency, 95% CI -0.59 to -0.06); r = -0.32 (gamma_social x Stress Immunity, 95% CI -0.57 to -0.02); r = 0.11 (gamma_social x gamma_rewardhistory, n.s.); r = -0.10 (Fearlessness x gamma_social, n.s.); r = -0.07 (Social Potency x gamma_rewardhistory, n.s.); cross-model parameter correlations r = 0.84 (gamma_social) and r = 0.79 (gamma_rewardhistory). Performance and model-comparison contrasts are reported only as t statistics (t(35) = 20.3; t(35) = 5.45) with no standardized effect size.

### Source and target

| Role | Coded value |
|---|---|
| Source type | self/world (own outcome history on the chosen color) **joint** with other (the ostensible human partner giving trial-by-trial advice) [joint; non-social AND social] |
| Source content | outcome (whether the chosen color was correct, and the points delivered) **joint** with action/policy (the partner's recommended color) evaluated against the revealed correct answer [joint; non-social AND social] |
| Target type | world (which color, blue or green, is currently the rewarded one) **joint** with other (the partner's current fidelity as an adviser) [joint; non-social AND social] |
| Target content | outcome (probability that green/blue yields reward) **joint** with state (mental state / trait: the probability that the partner is currently giving truthful advice, i.e. their trustworthiness as an informant) [joint; non-social AND social] |

## Algorithmic level

**Winning model:** Bayesian volatility-tracking RL (Behrens et al., 2007) with logistic subjective-probability transforms and softmax choice: 3 free params (gamma_rewardhistory, gamma_social [S], beta); learning rates set by the volatility model, not free

**Family:** Bayesian belief updating (generic)

**Family, as the paper names it (from the paper):** Bayesian reinforcement learning / Bayesian belief updating with volatility-dependent learning rate (Behrens et al., 2007), plus logistic (sigmoidal) subjective-probability transform and softmax action selection

**Class:** Belief updating under uncertainty with parameterized weighting of two independent information streams, feeding expected-value comparison and probabilistic action selection

**MB / MF / Bayesian:** Bayesian

**Learning algorithm class (LLM generated):** Bayesian or probabilistic inference

**Parameters** ([S] marks a social parameter):

- gamma_rewardhistory (weight given to the model-tracked reward-history probability when converting it into a subjective probability; higher = objective probability amplified away from 0.5; Mean = 1.14, SD of posterior across subjects ranged 0.21-1.1); gamma_social [S] (identical transform applied to the tracked probability that the partner gives truthful advice; Mean = 2.18, SD of posterior across subjects ranged 0.18-1.27); beta (softmax inverse temperature governing choice stochasticity; no fitted value reported). All parameters were bounded 0.01-10 and estimated on a log-spaced grid. Learning rates were NOT free parameters: they were set trial-by-trial by the Bayesian volatility model.

**Social term (LLM generated):**

$$
p_{social},i = 1 / (1 + e^{-\gamma _{social} (p_{social},i - 0.5)})
$$

**Social parameter(s):** gamma_social [S]: the weight the participant gives to the tracked probability that the social partner's advice is truthful when converting it into a subjective probability that guides choice; higher values mean the partner's advice is used more decisively, values near zero mean the advice is discounted toward chance

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| Bayesian RL with volatility-dependent learning rate (winning model) | Bayesian belief updating (Behrens et al., 2007) + logistic probability transform + softmax | 3 | BIC (favored in 32/36 subjects; paired t-test on BICs t(35) = 5.45) and AIC (favored in 25/36 subjects) |
| Rescorla-Wagner fixed-learning-rate model with separate social and non-social learning rates | Rescorla-Wagner (delta-rule) reinforcement learning + logistic probability transform + softmax |   | BIC and AIC; both favored the Bayesian model. Exact parameter count not stated in the paper; it has the two gamma parameters plus beta plus two free learning rates, but this is not spelled out. |

**Comparison metric:** BIC and AIC (per-subject counts of which model each criterion favored, plus a paired t-test between subjects' BIC values); model quality also indexed by percentage of choices correctly predicted and by the SD of each parameter's posterior distribution

**Fitting method:** individual-level-fit (per-subject Bayesian estimation by direct numerical integration of the likelihood over a log-spaced grid of all three parameters, with marginalization to obtain each parameter's marginal likelihood and posterior SD; custom MATLAB implementation)

**Fitted data:** choice behavior

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | Partial |
| 3. Simulate, simulate, simulate | Partial |
| 4. Fit the parameters | Yes |
| 5. Check parameter recovery | No |
| 6. Check model recovery | No |
| 7. Fit real data and compare models | Yes |
| 8. Validate the winning model | Partial |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | No |

## Implementation level

**fMRI model type:** none

**Analysis type:** N/A

**Contrasts:**

- N/A - no neuroimaging

**Key regions:** N/A - no neuroimaging

### Peak coordinates (MNI)

N/A - no neuroimaging

## Study methodology, limitations and future directions

**Field of study:** Psychiatry / Computational psychiatry

**Method:** behavioural

**Population:** non-clinical community and university sample (healthy adults) recruited and quartile-oversampled on self-reported psychopathy-related traits (Psychopathic Personality Inventory); all female (adults; mean age 22.8 years (SD 6.4); exact range not reported)

**Sample size:** N=36 (all female; mean age 22.8, SD 6.4). Drawn from a screening pool of N=485 (160 male, 325 female) recruited via university and news websites; PPI total scores split into quartiles with the top and bottom quartiles oversampled, so 22/36 (61%) came from the extreme quartiles and 14/36 (39%) from the 2nd and 3rd. The experimental sample initially comprised 40 mixed-gender participants, but the 4 males were dropped for gender imbalance. Mean total PPI score 336 (SD 47.8).

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Code / repository:** not reported

**Limitations (from the paper):**

- One potential caveat is that in our current model the learning rates for reward and social information were not allowed to vary across subjects. This is due to limitations in the number of trials we would need to reliably estimate more free parameters
- Future computational studies could be designed to explicitly test the hypothesis that it is use of information rather than (only) learning rate in general that is impaired in offenders diagnosed with psychopathic disorder according to the Psychopathy Checklist-Revised (PCL-R)
- Another potential limitation of our current study is the size of our group of participants. Although we have used a large sample of participants compared to most computational modeling studies, some may argue that it is on the lower side in studies in psychological research on personality
- the size of our sample can still be raised as a criticism despite the fact that our methodology bypasses the need for compliance with the requirements of classical inferencing
- Finally, our experimental sample consisted of female participants and it could be argued that the findings might not extent to the male population
- it still remains to be investigated whether these computational parameters can account for some of the impairments in adaptive behavior found in forensic psychiatric populations with a psychopathic disorder
- in tasks using behavioral performance as an index for associative learning, these outcome measures not only represent the integrity of the associative process but also the individual's ability to integrate and use relevant sensory information to initiate and execute motor responses, so impaired performance could reflect deficient processing in the sensory domain, or in the motor domain, or a problem in the interaction between them

**Future directions (from the paper):**

None recorded.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: partly; target: partly; context: social |
| Algorithmic | parametric; source+target+context |
| Neural | no imaging |

## Fields flagged low or medium confidence

- ["wc_rule3 - MEDIUM. Scored Partial on the basis of Figure 2, which plots model choice probability across gamma values for an example trial. This is a model demonstration rather than the simulate-before-fitting workflow Wilson & Collins describe; a stricter reading would score No.", "wc_rule8 - MEDIUM. Percent of choices correctly predicted (80.6%) is the only validation offered; scored Partial rather than Yes because no posterior predictive check on behavioral signatures is reported.", "model_params (beta) - MEDIUM. Beta is described as the softmax inverse temperature governing choice stochasticity, but no fitted mean or range is reported anywhere in the paper.", "all_models_tested n_params for the Rescorla-Wagner alternative - LOW. The paper says only that it 'has free parameters for learning rates (social and non-social)'; the total count is never stated, so it is left null rather than inferred.", "eligibility_flag - MEDIUM. Judgment call on whether a scripted-but-believed-human confederate counts as an automated social agent. Flagged because the advice was predetermined and computer-generated, though the social framing (real person in the room, shared instructions, visible network cable) was unusually elaborate.", "learning_mode source/target coding as joint - MEDIUM. The task deliberately crosses a non-social reward stream with a social advice stream and the model gives each its own weighting parameter, so both source and target are coded joint (social AND non-social) rather than forcing a single label.", "model_class - MEDIUM. Wording is my own functional summary; the paper does not use a class label beyond 'Bayesian reinforcement learning'.", "ecological_validity - MEDIUM. Inferred from the task description; the authors do not discuss ecological validity directly.", "sample_size age range - LOW. Only mean and SD of age are given (22.8, 6.4); no minimum or maximum is reported.", "population_age_range - LOW. Derived from mean/SD only, no range reported.", "effect_size - HIGH for the correlations (r with 95% CIs given verbatim); the performance and model-comparison tests are reported only as t statistics, with no standardized effect size available."]

---

Study ID `65985403b7f0d4678_s1` · [Open this study on the review website](../index.html#paper/brazil2013a)
