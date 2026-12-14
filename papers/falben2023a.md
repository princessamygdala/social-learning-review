# Falben et al. (2023)

**The power of the unexpected: Prediction errors enhance stereotype-based learning**

Falben, J. K., Golubickis, M., Tsamadi, D., Persson, L. M., & Macrae, C. N. (2023). The power of the unexpected: Prediction errors enhance stereotype-based learning. *Cognition*, *235*, 105386. https://doi.org/10.1016/j.cognition.2023.105386

2023 · peer-reviewed journal · [DOI: 10.1016/j.cognition.2023.105386](https://doi.org/10.1016/j.cognition.2023.105386) · [code/repository](https://osf.io/9ajcz/)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 3

Tags: Wilson–Collins validated (simulation, parameter and model recovery, posterior predictive checks), code available, online, Healthy adults, Psychology

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Stereotypes entered learning as a starting expectation about who would be correct, and information that contradicted them was then taken up more strongly than information that confirmed them, while stereotype-consistent choices were still made more readily. Stereotypes bias the point from which learning begins rather than blocking correction, so counter-stereotypical evidence is unusually informative even as it is acted on more cautiously.

**Research question (LLM generated):** Whether existing gender stereotypes act on person learning by setting prior expectations, and what happens when feedback violates them.

**Study focus (LLM generated):** Stereotype-based learning — how pre-existing gender stereotypes influence reinforcement learning of person-related knowledge via prediction errors.

**Task description:** Participants completed a probabilistic selection task in which three pairs of male-female faces were presented; participants learned which face in each pair was more likely to be correct based on probabilistic feedback (80/20, 70/30, 60/40), with stereotype-related context provided (one person in each pair was said to prefer ballet or boxing).

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | World; probabilistic correct/incorrect feedback on face selections. |
| Target (learns about) | Other (social); which gendered individual (stereotype-consistent vs. counter-stereotype) is correct in each pair. |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | eta_minus x 4 (Pastime x Correct Target), eta_plus x 4 (Pastime x Correct Target), a x 2 (Correct Target), v x 4 (Pastime x Correct Target), t0 x 2 (Correct Target); initial Q fixed at 0.6/0.4 |
| θ, social parameter | η− |
| Y, fit to | Choice behavior and response times (simultaneously). |

## Computational level

**Players:** Single agent (participant), multi-target (6 face stimuli in 3 pairs per block, across 2 blocks: stereotype-confirming and stereotype-disconfirming).

**Agent constellation:** Individual (Participants learn which of two static face images is more likely correct via probabilistic feedback in a probabilistic selection task; faces do not act or respond to the participant, so despite stereotype-related social content there is no live social partner or target.)

**Topic (LLM generated):** Groups, identity and social structure; Mentalizing and social inference; Group attributes and stereotypes; Trait and impression learning

**Agent goal:**

- Prediction: Predicting which face in each pair (AB 80/20, CD 70/30, EF 60/40) will be reinforced as correct, where the prior expectation is set by whether that face is the stereotype-consistent or counter-stereotypic member of the pair.
- Evaluation: Updating Q values for each face from positive and negative prediction errors (separate learning rates eta+ and eta-) within an RL drift diffusion model, with drift rate scaling and threshold separation capturing evidence accumulation toward the chosen face.

**Partner type:** none (No social counterpart: stimuli are 12 grayscale face photographs from the Chicago Face Database presented in three male-female pairs, with probabilistic correct/incorrect feedback from the program.)

**Setting:** online

**Stimuli:** Grayscale face photographs (male and female, from Chicago Face Database), binary textual and auditory feedback (correct/incorrect).

**Keywords:** Stereotyping, Person perception, Reinforcement learning, Prediction errors, Drift diffusion model

### Main results and effect sizes

- Main Results:
- Pre-existing stereotype bias in initial expected reward values: best-fitting model set Q = 0.6 for stereotypes, Q = 0.4 for counter-stereotypes (DIC = 32,765 for dual-LR stereotype-bias model vs. 32,771 for no-bias)
- Faster negative learning rates for counter-stereotypes vs. stereotypes across both ballet (pBayes < 0.001, BF10 > 1000) and boxing (pBayes = 0.009, BF10 = 113) conditions
- Faster positive learning rates for counter-stereotypes vs. stereotypes across both pastimes (pBayes = 0.016, BF10 = 62)
- Greater threshold separation (response caution) for counter-stereotypes vs. stereotypes (pBayes = 0.013, BF10 = 76)
- Faster non-decision time for stereotypes vs. counter-stereotypes (pBayes < 0.001, BF10 > 1000)
- Drift rate scaling larger for stereotypes in ballet (pBayes < 0.001, BF10 > 1000) but for counter-stereotypes in boxing (pBayes = 0.200, BF10 = 4)
- Decision times faster for stereotypes than counter-stereotypes (b = −0.042, SE = 0.005, t = −8.14)

**Effect sizes:**

- BF10 > 1000 (negative PE learning rate: counter-stereotype > stereotype, both pastimes combined)
- BF10 = 62 (positive PE learning rate: counter-stereotype > stereotype, both pastimes combined)
- BF10 = 76 (threshold separation: counter-stereotype > stereotype)
- BF10 > 1000 (non-decision time: stereotype < counter-stereotype)
- BF10 > 1000 (drift rate scaling, ballet: stereotype > counter-stereotype)
- BF10 = 4 (drift rate scaling, boxing: counter-stereotype > stereotype)
- b = −0.042 (decision time main effect of Correct Target)

### Source and target

| Role | Coded value |
|---|---|
| Source type | world [non-social] |
| Source content | outcome [non-social] |
| Target type | other (gendered individuals — stereotype vs. counter-stereotype) [social] |
| Target content | stimulus [social] |

## Algorithmic level

**Winning model:** RL-DDM with dual learning rates (η−, η+), stereotype-biased initial Q-values (Q_stereo = 0.6, Q_counter = 0.4), threshold separation (a) by stereotype condition, drift rate scaling (v) by Pastime × Correct Target, non-decision time (t0) by Correct Target.

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Drift-diffusion

**Class:** Prediction error learning (combined with sequential sampling / evidence accumulation for decision process).

**MB / MF / Bayesian:** MF

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- η− (negative learning rate) [S]: learning rate for negative prediction errors; varied by Pastime × Correct Target. Fitted values: Ballet/Stereotype = 0.01, Ballet/Counter-stereotype = 0.21, Boxing/Stereotype = 0.03, Boxing/Counter-stereotype = 0.21
- η+ (positive learning rate) [S]: learning rate for positive prediction errors; varied by Pastime × Correct Target. Fitted values: Ballet/Stereotype = 0.12, Ballet/Counter-stereotype = 0.19, Boxing/Stereotype = 0.03, Boxing/Counter-stereotype = 0.10
- a (threshold separation) [S]: evidence threshold for response; varied by Correct Target. Fitted values: Stereotype = 1.85, Counter-stereotype = 1.89
- v (drift rate scaling) [S]: sensitivity to feedback / evidence accumulation rate; varied by Pastime × Correct Target. Fitted values: Ballet/Stereotype = 2.88, Ballet/Counter-stereotype = 1.03, Boxing/Stereotype = 1.11, Boxing/Counter-stereotype = 1.22
- t0 (non-decision time) [S]: non-decisional processing time; varied by Correct Target. Fitted values: Stereotype = 0.13, Counter-stereotype = 0.15
- Q (initial expected value): fixed, not estimated — Q = 0.6 for stereotype conditions, Q = 0.4 for counter-stereotype conditions (HIGH — all values from supplement Table S1 and main text)

**Update rule (LLM generated):**

```text
Results 3.2.1 'RL-DDM model comparison' (p. 4, Cognition 235:105386): 'the initial values of expected outcomes (Q) of the delta learning rule in RL (i.e., Q_chosen-option(t) = Q_chosen-option(t−1) + η(feedback(t−1) − Q_chosen-option(t−1)), where η = the speed of learning) were varied across the experimental conditions'; winning model uses 'separate learning rates for negative and positive prediction errors (η− & η+ respectively)' (Introduction p. 2); drift rate and RT/choice likelihood follow the RL-DDM of Pedersen & Frank (2020), not written out in the paper
```

**Social term (LLM generated):**

```text
Results 3.2.1 (p. 4): 'the stereotype-bias model (Model 1) was defined as a shift of the initial expected reward (Q) toward the stereotype-consistent response boundary. This resulted in setting the initial expected reward at Q = 0.6 for stereotype conditions and Q = 0.4 for counter-stereotype conditions' (winning Model 1, dual learning rate); stereotype condition also modulates η−, η+, a, v, t0 (prose; no equation)
```

**Social parameter(s):** η− and η+ (negative and positive learning rates) varied by stereotype condition, capturing differential learning speed for stereotype-consistent vs. counter-stereotype individuals. Initial Q-values (0.6 vs. 0.4) capture pre-existing stereotype bias. All parameters except Q varied by stereotype condition.

**Social parameter, fitted value:** η− = 0.01

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| Model 1 (stereotype bias, single LR) | RL-DDM | not specified (fewer than dual) | DIC = 32,785 |
| Model 1 (stereotype bias, dual LR) | RL-DDM | not specified | DIC = 32,765 (best) |
| Model 2 (no bias, single LR) | RL-DDM | not specified | DIC = 32,788 |
| Model 2 (no bias, dual LR) | RL-DDM | not specified | DIC = 32,771 |
| Model 3 (counter-stereotype bias, single LR) | RL-DDM | not specified | DIC = 32,792 |
| Model 3 (counter-stereotype bias, dual LR) | RL-DDM | not specified | DIC = 32,777 |

**Comparison metric:** DIC (Deviance Information Criterion).

**Fitting method:** Individual-level-fit via simultaneous hierarchical Bayesian estimation (MCMC with 10,000 samples, 5,000 burn-in, across 3 chains).

**Fitted data:** Choice behavior and response times (simultaneously).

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
| 8. Validate the winning model | Yes |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | Yes |

## Implementation level

**fMRI model type:** none

**Analysis type:** N/A

**Contrasts:**

- N/A — behavioral study only.

**Key regions:** N/A — no neuroimaging.

### Peak coordinates (MNI)

N/A — no neuroimaging.

## Study methodology, limitations and future directions

**Study design:** experiment (correct target stereotype vs counter-stereotype (stereotype-confirming vs disconfirming blocks) in probabilistic selection task)

**Field of study:** Psychology

**Method:** behavioral / online

**Population:** healthy adults

**Sample size:** N = 60 (47 females, 12 males, 1 other; Mage = 24.30, SD = 3.51); 6 excluded for failure to learn, leaving N = 54 for analysis. Ages 18–36 (inferred from young adult range). Online recruitment via Prolific Academic.

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported.

**Role of modeling:** outcome / biomarker (RL-DDM parameters were compared across stereotype vs counter-stereotype conditions; learning rates (both eta+ and eta-) were faster for counter-stereotypes, initial Q-values were biased toward stereotype-consistent responses, and threshold separation was wider (more cautious) for counter-stereotypic choices.)

**Code / repository:** [https://osf.io/9ajcz/](https://osf.io/9ajcz/)

**Limitations (from the paper):**

- Updating stereotypes in everyday life does not share the characteristics of probabilistic selection tasks in which people must actively choose which of two competing alternatives is most likely to be correct over multiple trials"
- "A basic limitation of the PST RL-DDM model is that it can only address binary decision-making, thereby potentially underestimating the nuanced ways in which stereotypes bias learning"
- subtyping may preserve superordinate stereotypes despite counter-stereotype learning
- only gender-related pastimes tested
- no neural data collected.

**Future directions (from the paper):**

- Future research should explore this important theoretical and practical matter for the acquisition of person-related knowledge across a diverse range of stereotypes (e.g., race, age, occupational, class) and individuals (e.g., persons high or low in sexism).
- Extending the current investigation, computational approaches should be adopted that explore stereotype-based learning in more complex task settings.
- Application of complementary analytical methods, for example the Reinforcement Learning Advantage Racing Diffusion (RL-ARD) Model, would elucidate the dynamics of stereotype-based learning in task contexts in which multiple decisional outcomes are possible.
- What would happen if to-be-learned material was encountered in a demanding task setting (e.g., cognitive load, time constraints)?
- Consideration should also be given to the neural activity that underpins stereotype-driven learning ... to establish whether the areas of the brain involved in stereotype-based RL are uniquely social or instead reflect the operation of domain general processes.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: none; target: social; context: social |
| Algorithmic | parametric; source+target |
| Neural | no imaging |

## Fields flagged low or medium confidence

- `model_params` n_params: MEDIUM — exact count of free parameters per model not explicitly stated; inferred from parameter descriptions
- `wc_guidelines` Rule 3: MEDIUM — posterior predictive check was done post-fitting; unclear if simulations preceded data collection
- `sample_size` age range: MEDIUM — "young adults aged 20–30" refers to face stimuli, not participants; participant age range not explicitly stated beyond M and SD

---

Study ID `a522a4a6c2827b1e8_s1` · [Open this study on the review website](../index.html#paper/falben2023a)
