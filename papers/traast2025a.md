# Traast et al. (2025), Study 1 of 3

**Impression formation through social interaction: The effect of ethnicity in the Dutch context**

Traast, I. J., Doosje, B., & Amodio, D. M. (2025). Impression formation through social interaction: The effect of ethnicity in the Dutch context. Group Processes & Intergroup Relations, 28(4), 831-855. https://doi.org/10.1177/13684302241305054

2025 · peer-reviewed journal · [DOI: 10.1177/13684302241305054](https://doi.org/10.1177/13684302241305054)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 8

Studies in this paper: Study 1 · [Study 2](traast2025b.md) · [Study 3](traast2025c.md)

Tags: preregistered, behavioral, Healthy adults, Psychology

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Research question (LLM generated):** Whether White Dutch participants form more positive instrumentally learned impressions of White Dutch than Moroccan Dutch interaction partners despite equated reward feedback, and whether this is moderated by motivation to respond without prejudice and explained by group-biased priors and learning rates.

**Study focus (LLM generated):** Study 1: intergroup impression formation through social instrumental learning in the Dutch context; whether player ethnicity (White Dutch vs. Moroccan Dutch) biases initial reward expectancies (group-based prior) and subsequent updating (group-based learning rates), and whether internal/external motivation to respond without prejudice moderates the ethnicity effect. Conducted in-person in the laboratory.

**Task description:** White Dutch participants played a probabilistic money-sharing game with eight fictitious players (four White Dutch, four Moroccan Dutch, all smiling faces) presented in four fixed White-Moroccan pairs with reward rates of 70/30, 60/40, 40/60 and 30/70, so that mean reward rate was equated at 50% across the two ethnic groups. In a 160-trial training phase participants chose one player per trial and received binary sharing feedback; in a feedback-free test phase they chose between all possible White-Moroccan pairings, and then estimated each player's sharing rate and completed prejudice and motivation questionnaires.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | other (White Dutch and Moroccan Dutch players); binary monetary sharing outcomes |
| Target (learns about) | other/group (individual players and their ethnic group); expected reward value, i.e. likelihood of sharing |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | P (group-based prior), α_White, α_Moroccan (choice-rule parameter not stated) |
| Y, fit to | choice behavior (trial-by-trial training-phase choices) |

## Computational level

**Players:** Single agent (participant), multi-target (8 fictitious players; 4 White Dutch, 4 Moroccan Dutch; gender of players counterbalanced between participants)

**Agent constellation:** Group

**Topic (LLM generated):** Groups, identity and social structure; Mentalizing and social inference; Prejudice and intergroup bias; Intergroup impression formation; Trait and impression learning

**Agent goal:**

- Prediction: Predicting which of two players (one White Dutch, one Moroccan Dutch) is more likely to share a point, from binary sharing feedback updated by Rescorla-Wagner prediction errors with separate learning rates per ethnic group and a group-based initial expectancy (prior).
- Evaluation: Forming an evaluative reward-based impression (learned reward value) of each individual player, expressed as feedback-free test-phase choices across all White-Moroccan pairings and post-task perceived sharing rates.

**Partner type:** artificial (Eight players were presented as real past participants whose sharing responses were replayed, but were fictional and shared according to predetermined fixed reward rates (70/30, 60/40, 40/60, 30/70 within White-Moroccan pairs; group means equated at 50%).)

**Setting:** lab

**Stimuli:** Photographs of faces from the Amsterdam Dynamic Facial Expression Set (all with smiling/joy expressions), binary monetary sharing feedback ('Shared: +1' / 'Shared: 0')

### Main results and effect sizes

- Explicit prejudice: warmer feeling-thermometer ratings of White Dutch (M = 74.00, SD = 14.06) than Moroccan (M = 63.34, SD = 14.57) targets (Cohen's d = 0.74, 95% CI [0.46, 1.03])
- Test-phase choice tracked players' actual reward rates (OR = 3.79, 95% CI [2.99, 4.79])
- Effect of ethnicity on choice was opposite to the prediction: a preference for Moroccan over White players (OR = 2.13, 95% CI [1.44, 3.13])
- The pro-Moroccan preference was not moderated by internal motivation to respond without prejudice (Ethnicity x IMS: OR = 1.17, 95% CI [0.76, 1.80]) or by explicit prejudice (Ethnicity x Explicit Prejudice: OR = 0.99, 95% CI [0.97, 1.02])
- Ethnicity x external motivation (EMS) interaction was significant (OR = 1.40, 95% CI [1.04, 1.90]); high-EMS participants preferred Moroccan players (beta = 1.15, t = 4.17) whereas low-EMS participants showed no ethnic preference (beta = 0.29, t = 1.06); the interaction held with IMS and IMS x Ethnicity covaried (OR = 1.44, 95% CI [1.06, 1.96])
- The pro-Moroccan preference was already present in the first 50 training trials (OR = 1.37, 95% CI [1.10, 1.72]) and was not moderated by EMS there (OR = 1.05, 95% CI [0.88, 1.26]); supplement reports the same early bias at 20, 30 and 40 trials (ORs = 1.50, 1.52, 1.41)
- Perceived sharing rates tracked actual reward rates (beta = 0.89, 95% CI [0.76, 1.02]) and were higher for Moroccan than White players despite equated feedback (beta = 2.67, 95% CI [0.85, 4.48])
- Perceived reward was associated with choice (Perceived Reward Difference x Ethnicity: OR = 1.09, 95% CI [1.07, 1.11]) but the main effect of ethnicity survived covarying it (OR = 1.33, 95% CI [1.05, 1.69])
- Model comparison (mean AIC): prior + learning model best (AIC = 91.54) vs. unbiased model (AIC = 99.63, delta AIC = 8.09), group-based prior model (AIC = 94.77, delta AIC = 3.23) and group-based learning model (AIC = 94.60, delta AIC = 3.06)
- Fitted parameters (supplement): learning rates did not differ for White (M = 0.145, SD = 0.26) vs. Moroccan players (M = 0.147, SD = 0.25) (Z = -0.50), and the prior did not differ from zero (M = -0.35, SD = 17.91; Z = -1.16); neither parameter varied with EMS, and EMS was uncorrelated with model fit (r = 0.17, 95% CI [-0.07, 0.40])
- Supplement, gender: Ethnicity x Player Gender interaction (OR = 0.38, 95% CI [0.18, 0.81]); the pro-Moroccan preference held for male players (beta = 1.14, t = 4.65) but not female players (beta = 0.17, t = 0.60)

**Effect sizes:**

- Cohen's d = 0.74, 95% CI [0.46, 1.03] (explicit prejudice); OR = 3.79 [2.99, 4.79] (relative reward on choice); OR = 2.13 [1.44, 3.13] (ethnicity on choice, pro-Moroccan); OR = 1.17 [0.76, 1.80] (Ethnicity x IMS, ns); OR = 0.99 [0.97, 1.02] (Ethnicity x Explicit Prejudice, ns); OR = 1.40 [1.04, 1.90] and OR = 1.44 [1.06, 1.96] (Ethnicity x EMS); OR = 1.37 [1.10, 1.72] (early-training ethnicity effect); beta = 0.89 [0.76, 1.02] and beta = 2.67 [0.85, 4.48] (perceived reward); OR = 1.33 [1.05, 1.69] (ethnicity controlling perceived reward); AIC = 91.54 vs 94.60/94.77/99.63; r = 0.17 [-0.07, 0.40] (EMS x model fit); OR = 0.38 [0.18, 0.81] (Ethnicity x Player Gender, supplement)

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (eight fictitious interaction partners, four White Dutch and four Moroccan Dutch) [social] |
| Source content | outcome (binary monetary sharing feedback: shared +1 or 0) [non-social] |
| Target type | other (individual players) and group (ethnic group of the players) - joint at the individual and group level, because reward representations are formed for individual players but updated with group-specific learning rules and a group-based prior [social] |
| Target content | outcome/value (expected reward, i.e. how likely a player is to share), which the authors interpret as an interaction-based impression of the player and the group [social] |

## Algorithmic level

**Winning model:** Prior + learning model: Rescorla-Wagner with a group-based prior on initial values (Q_White(t=0) = P, Q_Moroccan(t=0) = -P) and separate group-based learning rates (alpha_White, alpha_Moroccan)

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Rescorla-Wagner

**Class:** prediction error learning with group-based initial expectancies

**MB / MF / Bayesian:** MF

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- P: group-based prior, the initial value offset applied as Q_White(t=0) = P and Q_Moroccan(t=0) = -P [S]; fitted M = -0.35, SD = 17.91 (supplement; not different from zero)
- alpha_White: learning rate for White Dutch players [S]; fitted M = 0.145, SD = 0.26 (supplement)
- alpha_Moroccan: learning rate for Moroccan Dutch players [S]; fitted M = 0.147, SD = 0.25 (supplement) Note: the paper gives only the Rescorla-Wagner update equations and the prior; no choice rule (e.g. softmax inverse temperature beta) and no parameter count are stated anywhere in the main text or supplement, although the model is described as the one used in Traast et al. (2024), which included a softmax beta. Not asserted here because this paper does not state it.

**Update rule (LLM generated):**

```text
Q^{t+1}_{i, White} = Q^{t}_{i, White} + a_White (R^t − Q^{t}_{i, White}); Q^{t+1}_{i, Moroccan} = Q^{t}_{i, Moroccan} + a_Moroccan (R^t − Q^{t}_{i, Moroccan}); priors: Q^{t=0}_{White} = P, and Q^{t=0}_{Moroccan} = −P (Study 1, 'Computational modeling results')
```

**Social term (LLM generated):**

```text
Group-based prior on initial values, Q^{t=0}_{White} = P and Q^{t=0}_{Moroccan} = −P, and group-specific learning rates a_White and a_Moroccan in the two Rescorla-Wagner updates (Study 1, 'Computational modeling results'); no choice rule is written in the main text or supplement
```

**Social parameter(s):** P (group-based prior): ethnicity-based initial reward expectancy, positive for White and negative for Moroccan players; alpha_White and alpha_Moroccan: separate group-specific updating rates, capturing the maintenance of distinct reward representations for the two ethnic groups

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| Prior + learning model (winning) | Rescorla-Wagner with group-based prior and separate group learning rates | not reported in main text or supplement | mean AIC = 91.54 |
| Unbiased model (no prior, single learning rate across ethnicities) | Rescorla-Wagner | not reported | mean AIC = 99.63 (delta AIC = 8.09) |
| Group-based prior model (group prior, single learning rate) | Rescorla-Wagner with group-based prior | not reported | mean AIC = 94.77 (delta AIC = 3.23) |
| Group-based learning model (no prior, separate group learning rates) | Rescorla-Wagner with separate group learning rates | not reported | mean AIC = 94.60 (delta AIC = 3.06) |

**Comparison metric:** AIC (mean AIC across participants; delta AIC to the winning model reported)

**Fitting method:** individual-level-fit (participant-level AIC values and participant-level parameter estimates are reported and analyzed, but the estimation routine, e.g. maximum likelihood vs. hierarchical Bayes, and the optimizer are never described)

**Fitted data:** choice behavior (trial-by-trial training-phase choices)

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

**Field of study:** Psychology

**Method:** behavioural (in-person laboratory; psiTurk)

**Population:** Healthy adults; self-identified White Dutch psychology university students (M_age = 19.80, SD = 1.95 (exact range not reported))

**Sample size:** N = 66 analyzed (74 White Dutch psychology students tested; 2 excluded for below-chance learning, 6 for median RT < 500 ms); 47 female-identified, 12 male-identified, 6 did not report gender; M_age = 19.80, SD = 1.95. Preregistered stopping goal was N = 100 but in-person collection was halted by the COVID-19 lockdown. A separate face-classification pretest used 50 participants (33 men, 17 women; M_age = 31.58, SD = 12.54).

**Publication type:** peer-reviewed journal

**Preregistered:** Yes

**Code / repository:** not reported

**Limitations (from the paper):**

- The task paradigm, in which participants repeatedly view and choose between White and Moroccan faces, may have made the researchers' interest in ethnic prejudice too obvious
- participants may have experienced the interactive lab-based task as a public context despite its confidentiality
- the use of smiling faces to depict players could have mitigated prejudice by creating a more prosocial and humanizing interaction context
- the research was conducted prior to and during the COVID-19 pandemic, which had major social and economic impacts including increases in prejudice and discrimination toward ethnic minority group members
- the adapted external motivation measure might not sufficiently capture the effect of anti-prejudice norms in Dutch culture, and more research on cultural variation in external motivation may be needed
- the pro-Moroccan expectancy itself is not explained by the modeling results
- findings underscore the need to replicate research across cultures
- in-person data collection had to be ended early because of the COVID-19 outbreak and lockdown.

**Future directions (from the paper):**

None recorded.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: partly; context: partly |
| Algorithmic | parametric; target |
| Neural | no imaging |

## Fields flagged low or medium confidence

- all_models_tested: n_params for every model is not reported anywhere in the main text or supplement (HIGH confidence that it is absent; LOW confidence about the true parameter counts, so none are guessed)
- model_params: absence of a stated choice rule / inverse temperature is a genuine gap; the parameter set listed is only what the paper itself states (MEDIUM)
- how_model_fit: individual-level fitting is inferred from participant-level AIC and participant-level parameter estimates, not stated (MEDIUM)
- wc_rule3 and wc_rule8: the model-based simulations appear only as unlabeled Panel B of Figures 4, 6 and 8 with no methods text, so whether they were run before fitting (rule 3) or as posterior predictive checks against observed data (rule 8) cannot be determined; both scored Partial (LOW)
- wc_rule4: fitting is evident from reported AIC and fitted parameter means, but the estimation method (MLE vs. Bayesian) and optimizer are never named (MEDIUM)
- preregistered: Yes, but the preregistration covered only the computational analyses for Study 1; the reported regressions were not preregistered (HIGH, per supplement and main text)
- model_mb_mf: MF assigned because the model is a Rescorla-Wagner value-updating rule with no state-transition model; not stated by the authors (MEDIUM)
- learning_mode_description target type: coded as joint other/group because reward values are held for individual players but the prior and learning rates operate at group level (MEDIUM)

---

Study ID `65f3a39273d83569b_s1` · [Open this study on the review website](../index.html#paper/traast2025a)
