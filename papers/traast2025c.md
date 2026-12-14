# Traast et al. (2025), Study 3 of 3

**Impression formation through social interaction: The effect of ethnicity in the Dutch context**

Traast, I. J., Doosje, B., & Amodio, D. M. (2025). Impression formation through social interaction: The effect of ethnicity in the Dutch context. Group Processes & Intergroup Relations, 28(4), 831-855. https://doi.org/10.1177/13684302241305054

2025 · peer-reviewed journal · [DOI: 10.1177/13684302241305054](https://doi.org/10.1177/13684302241305054)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 8

Studies in this paper: [Study 1](traast2025a.md) · [Study 2](traast2025b.md) · Study 3

Tags: preregistered, online, Healthy adults, Psychology

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Research question (LLM generated):** Whether the pro-Moroccan choice preference replicates a second time online and whether implicit attitudes toward the actual player faces (pre- and post-task IAT) and reported strategies account for it.

**Study focus (LLM generated):** Study 3: second online replication, with pre- and post-task Implicit Association Tests using the actual player faces and a post-task strategy questionnaire, to test whether the pro-Moroccan choice preference reflected implicit attitudes, attitudes toward specific individuals rather than the group, deliberate response strategies, or task-induced attitude change; same test of group-based priors and group-specific learning rates.

**Task description:** White Dutch participants completed online the same neutral-face money-sharing game as in Study 2, choosing between paired White Dutch and Moroccan Dutch fictitious players with group-equated reward rates during a feedback training phase and then in a feedback-free test phase. Immediately before and after the learning task they completed an Implicit Association Test built from the same eight player faces and 80 evaluative Dutch words, followed by perceived reward ratings, feeling thermometers and new items probing their choice strategies.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | other (White Dutch and Moroccan Dutch players); binary monetary sharing outcomes |
| Target (learns about) | other/group (individual players and their ethnic group); expected reward value, i.e. likelihood of sharing |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | P (group-based prior), α_White, α_Moroccan (choice-rule parameter not stated) |
| Y, fit to | choice behavior (trial-by-trial training-phase choices) |

## Computational level

**Players:** Single agent (participant), multi-target (8 fictitious players; 4 White Dutch, 4 Moroccan Dutch; player gender counterbalanced between participants)

**Agent constellation:** Group

**Topic (LLM generated):** Groups, identity and social structure; Mentalizing and social inference; Prejudice and intergroup bias; Intergroup impression formation; Trait and impression learning

**Agent goal:**

- Prediction: Predicting which of a White Dutch and a Moroccan Dutch player is more likely to share a point, from binary sharing feedback with group-specific learning rates and a group-based prior.
- Evaluation: Forming a reward-based impression of each player, expressed in feedback-free test-phase choices, perceived sharing-rate ratings, and pre/post-task implicit evaluations (IAT) of the same faces.

**Partner type:** artificial (Same eight fictional players (neutral faces) as Study 2, presented as past participants but sharing according to predetermined fixed reward rates equated between groups.)

**Setting:** online

**Stimuli:** Neutral-expression face photographs of the eight players, binary monetary sharing feedback, 80 Dutch evaluative words (40 pleasant, 40 unpleasant) for the IAT

### Main results and effect sizes

- Explicit prejudice: warmer ratings of White Dutch (M = 78.31, SD = 13.17) than Moroccan (M = 68.30, SD = 16.70) targets (Cohen's d = 0.66, 95% CI [0.42, 0.90])
- Preregistered ethnicity effect replicated in the same unexpected direction: preference for Moroccan over White players (OR = 2.40, 95% CI [1.65, 3.50]), alongside an effect of actual reward (OR = 2.64, 95% CI [2.24, 3.12]); no Ethnicity x Reward Rate interaction (OR = 1.59, 95% CI [0.94, 2.27])
- The pro-Moroccan preference was present in the first 50 training trials (OR = 1.71, 95% CI [1.44, 2.04]) and, per the supplement, also at 20, 30 and 40 trials (ORs = 1.94, 1.86, 1.78)
- Participants showed pro-White implicit bias on both the pretask (M = 0.27, SD = 0.37) and posttask IAT (M = 0.19, SD = 0.30); the pre-post change was not significant (t(79) = 1.89) and neither IAT score correlated with the pro-Moroccan choice preference (r = -.03 pretask, r = -.02 posttask)
- Implicit attitude change was unrelated to task behavior (Ethnicity x Implicit Attitude Change: OR = 1.03, 95% CI [0.40, 2.68]; untransformed scores, supplement: OR = 0.94, 95% CI [0.34, 2.58])
- Perceived sharing rates tracked actual reward rates (beta = 0.86, 95% CI [0.72, 0.99]) and were higher for Moroccan players (beta = 4.41, 95% CI [2.50, 6.33]); unlike Studies 1 and 2, adding the Perceived Reward Difference x Ethnicity interaction (OR = 1.08, 95% CI [1.06, 1.09]) reduced the ethnicity main effect to nonsignificance (OR = 1.28, 95% CI [0.97, 1.68])
- Self-reported predominant group choice tracked actual choice behavior (OR = 0.23, 95% CI [0.11, 0.49]); those reporting they mostly chose Moroccan players showed the effect (beta = 1.61, t = 6.55) while those reporting they mostly chose White players did not (beta = 0.16, t = 0.56)
- Wanting to avoid appearing prejudiced (M = 3.03, SD = 1.35) was not associated with ethnic choice bias; desire to interact with own-ethnicity players (M = 0.57, SD = 0.89) related to choice (OR = 0.64, 95% CI [0.43, 0.97]) but the item was highly skewed; the most endorsed reason for choosing a player was that the player shared in initial trials (M = 4.05, SD = 1.09), which was unrelated to ethnic preference
- Model comparison again favored the prior + learning model (Figure 8A); no numeric AIC values are reported for Study 3
- Fitted parameters (supplement): learning rates did not differ for White (M = 0.18, SD = 0.26) vs. Moroccan players (M = 0.24, SD = 0.34) (Z = -0.73); the fitted prior was significantly below zero, i.e. a pro-Moroccan initial expectancy (M = -5.54, SD = 30.80; Z = -2.34); participants with stronger pro-Moroccan preference fit the model better (OR = 2.99, 95% CI [1.72, 5.18])

**Effect sizes:**

- Cohen's d = 0.66, 95% CI [0.42, 0.90] (explicit prejudice); OR = 2.40 [1.65, 3.50] (ethnicity on choice, pro-Moroccan); OR = 2.64 [2.24, 3.12] (relative reward); OR = 1.59 [0.94, 2.27] (Ethnicity x Reward, ns); OR = 1.71 [1.44, 2.04] (early-training ethnicity effect); r = -.03 / -.02 (pre/posttask IAT with choice preference); OR = 1.03 [0.40, 2.68] (Ethnicity x Implicit Attitude Change, ns); beta = 0.86 [0.72, 0.99] and beta = 4.41 [2.50, 6.33] (perceived reward); OR = 1.28 [0.97, 1.68] (ethnicity controlling perceived reward, ns); OR = 0.23 [0.11, 0.49] (self-reported group choice); OR = 0.64 [0.43, 0.97] (own-ethnicity preference item); OR = 2.99 [1.72, 5.18] (choice bias x model fit). No AIC values are reported numerically for Study 3.

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (eight fictitious interaction partners, four White Dutch and four Moroccan Dutch) [social] |
| Source content | outcome (binary monetary sharing feedback: shared +1 or 0) [non-social] |
| Target type | other (individual players) and group (ethnic group of the players) - joint at the individual and group level [social] |
| Target content | outcome/value (expected reward, i.e. how likely a player is to share), interpreted by the authors as an interaction-based impression [social] |

## Algorithmic level

**Winning model:** Prior + learning model: Rescorla-Wagner with a group-based prior on initial values (Q_White(t=0) = P, Q_Moroccan(t=0) = -P) and separate group-based learning rates (alpha_White, alpha_Moroccan)

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Rescorla-Wagner

**Class:** prediction error learning with group-based initial expectancies

**MB / MF / Bayesian:** MF

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- P: group-based prior, Q_White(t=0) = P and Q_Moroccan(t=0) = -P [S]; fitted M = -5.54, SD = 30.80 (supplement; significantly below zero, i.e. a pro-Moroccan initial expectancy)
- alpha_White: learning rate for White Dutch players [S]; fitted M = 0.18, SD = 0.26 (supplement)
- alpha_Moroccan: learning rate for Moroccan Dutch players [S]; fitted M = 0.24, SD = 0.34 (supplement) Note: no choice rule (softmax inverse temperature) and no parameter count are stated anywhere in the main text or supplement.

**Update rule (LLM generated):**

```text
Q^{t+1}_{i, White} = Q^{t}_{i, White} + a_White (R^t − Q^{t}_{i, White}); Q^{t+1}_{i, Moroccan} = Q^{t}_{i, Moroccan} + a_Moroccan (R^t − Q^{t}_{i, Moroccan}); priors: Q^{t=0}_{White} = P, and Q^{t=0}_{Moroccan} = −P (Study 1, 'Computational modeling results')
```

**Social term (LLM generated):**

```text
Group-based prior on initial values, Q^{t=0}_{White} = P and Q^{t=0}_{Moroccan} = −P, and group-specific learning rates a_White and a_Moroccan in the two Rescorla-Wagner updates (Study 1, 'Computational modeling results'); no choice rule is written in the main text or supplement
```

**Social parameter(s):** P (group-based prior): ethnicity-based initial reward expectancy; alpha_White and alpha_Moroccan: separate group-specific updating rates for the two ethnic groups

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| Prior + learning model (winning) | Rescorla-Wagner with group-based prior and separate group learning rates | not reported | AIC (best fitting; numeric value not reported for Study 3, figure only) |
| Unbiased model | Rescorla-Wagner | not reported | AIC (figure only) |
| Group-based prior model | Rescorla-Wagner with group-based prior | not reported | AIC (figure only) |
| Group-based learning model | Rescorla-Wagner with separate group learning rates | not reported | AIC (figure only) |

**Comparison metric:** AIC (best-fitting model identified from Figure 8A; numeric values not reported for Study 3)

**Fitting method:** individual-level-fit (participant-level parameter estimates and participant-level model fit are reported and analyzed; the estimation method and optimizer are never described)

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

**Method:** behavioural / online (psiTurk), plus Implicit Association Test

**Population:** Healthy adults; self-identified White Dutch psychology university students (M_age = 20.50, SD = 2.29 (exact range not reported))

**Sample size:** N = 80 analyzed (100 self-identified White Dutch psychology students recruited via a university test portal; data collection stopped once 80 valid datasets were obtained, after exclusions of 6 for below-chance learning and 14 for median RT < 500 ms); 62 female-identified, 18 male-identified; M_age = 20.50, SD = 2.29.

**Publication type:** peer-reviewed journal

**Preregistered:** Yes

**Code / repository:** not reported

**Limitations (from the paper):**

- Although many participants reported intentions to respond without bias or to deliberately choose outgroup members, these intentions were not associated with behavioral preferences and thus were not informative
- the change in implicit attitudes was not associated with choice behavior, so the authors could not conclude that this change was related to engagement with the players, and an alternative explanation that the reduction in IAT scores reflects a practice effect is 'more plausible'
- the own-ethnicity preference item was highly negatively skewed, suggesting the effect was driven by a small number of participants reporting very strong ingroup preference
- the research was conducted prior to and during the COVID-19 pandemic, which had major social and economic impacts including increases in prejudice and discrimination toward ethnic minority group members
- the adapted external motivation measure might not sufficiently capture the effect of anti-prejudice norms in Dutch culture, and more research on cultural variation in external motivation may be needed
- the pro-Moroccan expectancy itself is not explained by the modeling
- findings underscore the need to replicate research across cultures.

**Future directions (from the paper):**

None recorded.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: partly; context: social |
| Algorithmic | parametric; target |
| Neural | no imaging |

## Fields flagged low or medium confidence

- model_comparison_metric and all_models_tested: for Study 3 the AIC values exist only in Figure 8A and are not given numerically in text or supplement (HIGH confidence they are absent from the text)
- all_models_tested: n_params not reported for any model (HIGH that it is absent)
- model_params: no choice rule / inverse temperature is stated by the authors (MEDIUM)
- how_model_fit: individual-level fitting inferred from participant-level estimates, not stated (MEDIUM)
- wc_rule3 and wc_rule8: model-based simulations appear only as Figure 8 Panel B with no methods description; both scored Partial (LOW)
- wc_rule4: fitting evident from reported fitted parameter means, but estimation method never named (MEDIUM)
- sample_size: the paper reports 100 recruited and 80 valid, plus 6 and 14 exclusions, which sums to 100 only if recruitment stopped exactly at 100; the wording ('data collection stopped once we obtained valid data from 80') leaves this slightly ambiguous (MEDIUM)
- model_mb_mf: MF assigned by inference from the model form (MEDIUM)

---

Study ID `65f3a39273d83569b_s3` · [Open this study on the review website](../index.html#paper/traast2025c)
