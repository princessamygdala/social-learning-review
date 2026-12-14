# Traast et al. (2025), Study 2 of 3

**Impression formation through social interaction: The effect of ethnicity in the Dutch context**

Traast, I. J., Doosje, B., & Amodio, D. M. (2025). Impression formation through social interaction: The effect of ethnicity in the Dutch context. Group Processes & Intergroup Relations, 28(4), 831-855. https://doi.org/10.1177/13684302241305054

2025 · peer-reviewed journal · [DOI: 10.1177/13684302241305054](https://doi.org/10.1177/13684302241305054)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 8

Studies in this paper: [Study 1](traast2025a.md) · Study 2 · [Study 3](traast2025c.md)

Tags: preregistered, online, Healthy adults, Psychology

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Research question (LLM generated):** Whether the unexpected pro-Moroccan choice preference of Study 1 replicates online when players display neutral rather than smiling expressions, and whether ethnicity still biases initial reward expectations and learning rates.

**Study focus (LLM generated):** Study 2: online replication of Study 1 with two design changes intended to remove candidate explanations for the unexpected pro-Moroccan preference (neutral rather than smiling player faces, and online rather than in-person testing to reduce external motivation to respond without prejudice); same test of whether ethnicity biases initial reward expectancies and group-specific learning rates.

**Task description:** White Dutch participants completed online the same money-sharing game as in Study 1 with eight fictitious players (four White Dutch, four Moroccan Dutch) whose group-average reward rates were equated at 50%, choosing one player per trial in a training phase with binary sharing feedback and then choosing among all White-Moroccan pairings in a feedback-free test phase. The only task change from Study 1 was that the player faces displayed neutral rather than smiling expressions (same face models).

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
- Evaluation: Forming a reward-based impression of each player, expressed in feedback-free test-phase choices across all White-Moroccan pairings and in perceived sharing-rate ratings.

**Partner type:** artificial (Eight fictional players (four White Dutch, four Moroccan Dutch, neutral facial expressions from the same ADFES models) presented as past participants but sharing according to predetermined fixed reward rates equated at 50% per group.)

**Setting:** online

**Stimuli:** Photographs of the same face models as Study 1 but with neutral expressions, binary monetary sharing feedback

### Main results and effect sizes

- Explicit prejudice: warmer ratings of White Dutch (M = 76.02, SD = 12.41) than Moroccan (M = 65.84, SD = 14.81) targets (Cohen's d = 0.74, 95% CI [0.51, 0.96])
- Replicating Study 1 and again opposite to the original prediction, participants preferred Moroccan over White players (OR = 2.20, 95% CI [1.37, 3.53]) alongside an effect of relative reward rate (OR = 2.73, 95% CI [2.21, 3.37])
- No Ethnicity x Relative Reward interaction (OR = 1.09, 95% CI [0.96, 1.22])
- A pro-Moroccan preference in the first 50 training trials was marginal (OR = 1.25, 95% CI [1.00, 1.57]); the supplement reports it was not present at 20, 30 or 40 trials (ORs = 1.19, 1.21, 1.25)
- With online testing, EMS no longer moderated the ethnicity effect (Ethnicity x EMS: OR = 0.94, 95% CI [0.69, 1.27]); IMS also did not moderate it (OR = 1.25, 95% CI [0.85, 1.83])
- Perceived sharing rates tracked actual reward rates (beta = 0.03, 95% CI [0.03, 0.04]) and were higher for Moroccan players (beta = 0.17, 95% CI [0.01, 0.33])
- Perceived reward was associated with choice (Perceived Reward Difference x Ethnicity: OR = 1.10, 95% CI [1.08, 1.12]) but the ethnicity main effect survived covarying it (OR = 1.51, 95% CI [1.13, 2.01])
- Model comparison again favored the prior + learning model over the unbiased, group-based prior and group-based learning models (Figure 6A); no numeric AIC values are reported for Study 2
- Fitted parameters (supplement): learning rates did not differ for White (M = 0.16, SD = 0.25) vs. Moroccan players (M = 0.19, SD = 0.32) (Z = -0.06), but unlike Study 1 the fitted prior differed from zero in the pro-Moroccan direction (M = -7.62, SD = 24.76; Z = -2.98)
- Participants with a stronger pro-Moroccan choice bias were better fit by the prior + learning model (OR = 0.13, 95% CI [0.08, 0.21])
- Supplement, gender: no Ethnicity x Player Gender interaction (OR = 0.78, 95% CI [0.31, 1.97]), unlike Study 1

**Effect sizes:**

- Cohen's d = 0.74, 95% CI [0.51, 0.96] (explicit prejudice); OR = 2.20 [1.37, 3.53] (ethnicity on choice, pro-Moroccan); OR = 2.73 [2.21, 3.37] (relative reward); OR = 1.09 [0.96, 1.22] (Ethnicity x Reward, ns); OR = 1.25 [1.00, 1.57] (early-training ethnicity effect, marginal); OR = 0.94 [0.69, 1.27] (Ethnicity x EMS, ns); OR = 1.25 [0.85, 1.83] (Ethnicity x IMS, ns); beta = 0.03 [0.03, 0.04] and beta = 0.17 [0.01, 0.33] (perceived reward); OR = 1.51 [1.13, 2.01] (ethnicity controlling perceived reward); OR = 0.13 [0.08, 0.21] (choice bias x model fit); OR = 0.78 [0.31, 1.97] (Ethnicity x Player Gender, supplement). No AIC values are reported numerically for Study 2.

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

- P: group-based prior, Q_White(t=0) = P and Q_Moroccan(t=0) = -P [S]; fitted M = -7.62, SD = 24.76 (supplement; significantly below zero, i.e. a pro-Moroccan initial expectancy)
- alpha_White: learning rate for White Dutch players [S]; fitted M = 0.16, SD = 0.25 (supplement)
- alpha_Moroccan: learning rate for Moroccan Dutch players [S]; fitted M = 0.19, SD = 0.32 (supplement) Note: no choice rule (softmax inverse temperature) and no parameter count are stated anywhere in the main text or supplement.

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
| Prior + learning model (winning) | Rescorla-Wagner with group-based prior and separate group learning rates | not reported | AIC (best fitting; numeric value not reported for Study 2, figure only) |
| Unbiased model | Rescorla-Wagner | not reported | AIC (figure only) |
| Group-based prior model | Rescorla-Wagner with group-based prior | not reported | AIC (figure only) |
| Group-based learning model | Rescorla-Wagner with separate group learning rates | not reported | AIC (figure only) |

**Comparison metric:** AIC (best-fitting model identified from Figure 6A; numeric values not reported for Study 2)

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

**Method:** behavioural / online (psiTurk)

**Population:** Healthy adults; self-identified White Dutch psychology university students (M_age = 20.46, SD = 3.18 (exact range not reported))

**Sample size:** N = 83 analyzed (100 self-identified White Dutch psychology students recruited via a university test portal; 8 excluded for below-chance learning, 9 for median RT < 500 ms); 58 female-identified, 24 male-identified, 1 other-identified; M_age = 20.46, SD = 3.18. Preregistered plan was to stop at 100 recruited with a goal of at least 80 valid datasets.

**Publication type:** peer-reviewed journal

**Preregistered:** Yes

**Code / repository:** not reported

**Limitations (from the paper):**

- Pro-Moroccan choice preferences were no longer associated with external motivation, perhaps due to the online context, and the study 'continued to leave us without a clear explanation'
- the task paradigm may have made the researchers' interest in ethnic prejudice too obvious
- the research was conducted prior to and during the COVID-19 pandemic, which had major social and economic impacts including increases in prejudice and discrimination toward ethnic minority group members
- the adapted external motivation measure might not sufficiently capture the effect of anti-prejudice norms in Dutch culture
- the unexpected pro-Moroccan expectancy itself remains unexplained by the modeling
- findings underscore the need to replicate research across cultures.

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

- model_comparison_metric and all_models_tested: for Study 2 the AIC values exist only in Figure 6A and are not given numerically in text or supplement (HIGH confidence they are absent from the text)
- all_models_tested: n_params not reported for any model (HIGH that it is absent)
- model_params: no choice rule / inverse temperature is stated by the authors (MEDIUM)
- how_model_fit: individual-level fitting inferred from participant-level estimates, not stated (MEDIUM)
- wc_rule3 and wc_rule8: model-based simulations appear only as Figure 6 Panel B with no methods description; role undetermined, both scored Partial (LOW)
- wc_rule4: fitting evident from reported fitted parameter means, but estimation method never named (MEDIUM)
- preregistered: Yes, but the preregistration covered only the computational analyses (HIGH)
- model_mb_mf: MF assigned by inference from the model form (MEDIUM)

---

Study ID `65f3a39273d83569b_s2` · [Open this study on the review website](../index.html#paper/traast2025b)
