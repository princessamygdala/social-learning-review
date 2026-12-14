# Radell et al. (2016)

**The personality trait of behavioral inhibition modulates perceptions of moral character and performance during the trust game: Behavioral results and computational modeling**

Radell, M. L., Sanchez, R., Weinflash, N., & Myers, C. E. (2016). The personality trait of behavioral inhibition modulates perceptions of moral character and performance during the trust game: Behavioral results and computational modeling. *PeerJ*, *4*, e1631. https://doi.org/10.7717/peerj.1631

2016 · peer-reviewed journal · [DOI: 10.7717/peerj.1631](https://doi.org/10.7717/peerj.1631)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 3

Tags: behavioral, Healthy adults, Behavioral economics / Economics

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Behavioral inhibition shows up as a lower starting expectation of trustworthiness for a partner about whom nothing is known, not as a difference in the rate of learning from experience. Prior expectations and learning are separable components of trust, and a personality trait can act on the prior alone.

**Research question (LLM generated):** Whether temperamentally inhibited people trust partners differently, and whether any difference lies in their initial expectations or in how they learn from what partners do.

**Study focus (LLM generated):** Trust learning; how the personality trait of behavioral inhibition (BI) modulates implicit trust of partners with varying moral reputations, and how initial trust biases and learning rates account for behavioral differences in the trust game.

**Task description:** Participants played a trust game with three fictional partners (portrayed via biographies as trustworthy, untrustworthy, or neutral). On each of 72 trials, participants chose to keep \$1 or share \$3 with a partner; if shared, the partner reciprocated with 50% probability regardless of biography.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Other (fictional partner); partner's reciprocation/defection outcomes |
| Target (learns about) | Other (fictional partner); partner's trustworthiness |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | theta_Good, theta_Bad, theta_Neutral (initial trust per partner), α (learning rate, alpha_gain = alpha_loss), β (temperature) |
| θ, social parameter | θ_Good |
| Y, fit to | choice behavior (keep vs. share decisions, trial-by-trial) |

## Computational level

**Players:** Single agent (participant), multi-target (3 fictional partners: good, bad, neutral)

**Agent constellation:** Dyadic-interactive [medium confidence] (Trust game in which the participant (keep/share) and a fictional partner (reciprocate/keep, fixed at 50% probability regardless of biography) both act every trial, with outcome contingent on both choices. Participants interact with 3 fictional partners in an interleaved but non-simultaneous pseudorandom order (good/bad/neutral, 24 trials each), so the topology per exchange is dyadic-interactive despite the computer-controlled, non-adaptive partner behavior; paper itself notes partners were 'controlled by the computer.')

**Topic (LLM generated):** Mentalizing and social inference; Social exchange; Affective, moral and prosocial learning; Trust and trustworthiness; Trait and impression learning; Reciprocity; Moral learning

**Agent goal:**

- Prediction: Predicting the probability that a given partner will return \$1.50 after the participant shares.
- Inference: Inferring each partner's trustworthiness and moral character from the biography and from reciprocation history.
- Evaluation: Comparing the expected value of sharing (\$3 with probability Q of a \$1.50 return) against the certain \$1 of keeping.

**Partner type:** artificial (Three fictional male partners (photo, name, biography); reciprocation was scripted at 50% for every partner regardless of biography.)

**Setting:** lab

**Stimuli:** Faces (NimStim neutral white male faces), biographical text descriptions, binary monetary outcomes (\$0 or \$1.50 on share trials)

**Keywords:** Decision making, Behavioral inhibition, Trustworthiness, Computational model, Trust game, Reinforcement learning

### Main results and effect sizes

- Inhibited participants made significantly more "keep" responses with the neutral partner than uninhibited participants (F(1,111) = 5.049, p = .027, η²p = .044)
- AMBI score significantly predicted "keep" responses for the neutral partner (β = .279, p = .012; R² = .344 for regression model)
- Pre-game trust ratings showed the biography manipulation was effective: good > neutral > bad (F(1.69, 191.28) = 216.561, η²p = .657)
- Computational modeling: θ_Neutral was significantly lower for inhibited than uninhibited participants (F(1,110) = 7.104, p = .009, η²p = .061)
- No significant differences in learning rate (α) or temperature (β) between BI groups (all F < 1, all p > .600)

**Effect sizes:**

- Trust ratings partner main effect: η²p = .657
- Trust ratings time main effect: η²p = .194
- Trust ratings partner × time interaction: η²p = .383
- BI effect on keep responses (neutral partner): η²p = .044
- Regression: AMBI → keep (neutral partner): β = .279; model R² = .344
- θ values: good > neutral (r² = .21); good > bad (r² = .48); neutral > bad (r² = .26)
- BI main effect on θ values: η²p = .058
- BI effect on θ_Neutral: η²p = .061

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (fictional partner) [social] |
| Source content | outcome (monetary reciprocation or defection) [non-social] |
| Target type | other (fictional partner) [social] |
| Target content | state (mental state; trustworthiness/cooperativeness) [social] |

## Algorithmic level

**Winning model:** RW with 3 initial trust values and shared learning rate and temperature: "3θ, free α, β" (5 params: θ_Good, θ_Bad, θ_Neutral, α, β)

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Rescorla-Wagner

**Class:** Prediction error learning

**MB / MF / Bayesian:** MF

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- θ_Good: initial trust estimate for good partner [S], constrained 0–1. Inhibited mean higher than θ_Neutral and lower than uninhibited (exact fitted values not reported individually)
- θ_Bad: initial trust estimate for bad partner [S], constrained 0–1
- θ_Neutral: initial trust estimate for neutral partner [S], constrained 0–1. Significantly lower for inhibited vs. uninhibited participants (η²p = .061)
- α: learning rate (α_gain = α_loss), constrained 0–1
- β: inverse temperature, constrained 0–1

**Update rule (LLM generated):**

```text
Q_i(t) = Q_i(t−1) + α_gain, i ∗ [1 − Q_i(t−1)], if partner i reciprocates on trial t; Q_i(t) = Q_i(t−1) α_loss, i ∗ [0 − Q_i(t−1)], if partner i fails to reciprocate on trial t (Eq. 2; the '+' before α_loss, i is missing in the published typesetting); E_keep(t) = 1, E_share(t) = Q_i(t) ∗ 1.5 (Eq. 1); Prob_share(t) = e^{E_share(t)/β_i} / (e^{E_share(t)/β_i} + e^{E_keep(t)/β_i}) (Eq. 3) (Methods, 'Computational modeling', p. 7 of the PeerJ article)
```

**Social term (LLM generated):**

```text
Each Q_i(0) is initialized to a value 0 ≤ θ_i ≤ 1, reflecting an estimate of trustworthiness based on that partner's biography (Methods, 'Computational modeling', p. 7); the winning '3θ, free α, β' model has three partner-specific θ with a single α (α_gain = α_loss) and a single β
```

**Social parameter(s):** θ_Good, θ_Bad, θ_Neutral — initial trust estimates for each partner reflecting prior social information (biography-based beliefs about trustworthiness). θ_Neutral was the key differentiator between inhibited and uninhibited participants.

**Social parameter, fitted value:** θ_Good

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| All free | Rescorla-Wagner | 12 | AIC |
| 3θ, fixed α, β | Rescorla-Wagner | 3 | AIC |
| 3θ, free α, β | Rescorla-Wagner | 5 | AIC |
| 3θ, free α, fixed β | Rescorla-Wagner | 4 | AIC |
| 3θ, fixed α, free β | Rescorla-Wagner | 4 | AIC |
| LG (Fareri et al., 2012) | Rescorla-Wagner | 3 | AIC |
| Random | Baseline | 0 | negLLE |

**Comparison metric:** AIC (Akaike Information Criterion); Friedman's ANOVA on AIC across models with Bonferroni-corrected Wilcoxon signed ranks post-hoc tests

**Fitting method:** individual-level-fit (grid search over parameter space for each participant; best-fit parameter combination minimizing negative log-likelihood)

**Fitted data:** choice behavior (keep vs. share decisions, trial-by-trial)

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | Yes |
| 3. Simulate, simulate, simulate | No |
| 4. Fit the parameters | Yes |
| 5. Check parameter recovery | No |
| 6. Check model recovery | No |
| 7. Fit real data and compare models | Yes |
| 8. Validate the winning model | Partial |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | Partial |

## Implementation level

**fMRI model type:** none

**Analysis type:** N/A

**Contrasts:**

- N/A (behavioral study only)

**Key regions:** N/A (no neuroimaging)

### Peak coordinates (MNI)

N/A (no neuroimaging)

## Study methodology, limitations and future directions

**Study design:** mixed (partner moral character manipulated via biography (good/neutral/bad partner) within-subject in the trust game; crossed with measured behavioral inhibition trait)

**Field of study:** Behavioral economics / Economics

**Method:** behavioral

**Population:** healthy adults (M=21.4)

**Sample size:** N = 114 (73 female, 41 male; mean age 21.4 years, SD = 5.0); 44 classified as inhibited (AMBI ≥ 16), 70 as uninhibited

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Role of modeling:** outcome / biomarker (Best-fit RL parameters were compared between behaviorally inhibited and uninhibited participants; only theta_Neutral differed (inhibited showed lower initial trust for the neutral partner), while learning rate and temperature showed no effect.)

**Code / repository:** not reported

**Limitations (from the paper):**

- Partners were always white and male, limiting exploration of partner appearance effects on trust
- partners were computer-controlled and participants were likely aware
- inhibited males were underrepresented and study may have lacked power to detect gender effects
- the selected model could be considered preliminary and should be tested on different data sets
- no neuroimaging data to examine neural substrates

**Future directions (from the paper):**

- the model we selected could be considered preliminary, and should be tested on different data sets
- confirm whether similar results are found using alternative measures of BI
- examine how BI modulates the relative influence of the neural substrates
- examine more closely what features of learning tasks produce facilitated learning
- examine trust when partners are same vs different gender or race, chosen vs assigned
- test whether results differ when partners are human in same room

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: social; context: social |
| Algorithmic | parametric; source+target |
| Neural | no imaging |

## Fields flagged low or medium confidence

- effect_size: MEDIUM — some effect sizes reported as η²p and r²; β from regression reported but not all standardized
- model_params fitted values: LOW — mean fitted parameter values per group not reported, only ANOVA comparisons on estimated parameters
- winning_model selection: MEDIUM — two models statistically tied; selection based on theoretical interest

---

Study ID `ac0d19c94aa17f8df_s1` · [Open this study on the review website](../index.html#paper/radell2016a)
