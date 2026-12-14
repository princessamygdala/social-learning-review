# Lamba et al. (2020)

**Anxiety impedes adaptive social learning under uncertainty**

Lamba, A., Frank, M. J., & FeldmanHall, O. (2020). Anxiety impedes adaptive social learning under uncertainty. *Psychological Science*, *31*(5), 592–603. https://doi.org/10.1177/0956797620910993

2020 · peer-reviewed journal · [DOI: 10.1177/0956797620910993](https://doi.org/10.1177/0956797620910993) · [code/repository](https://osf.io/ea67f/)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: none

Tags: code available, online, Clinical or lesion, Psychology

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Anxious people were slower to abandon their beliefs about a partner whose behavior had turned exploitative, while showing no comparable difficulty with an equivalent nonsocial gambling task, so the impairment is specific to updating beliefs about people. Their behavior was also less well captured by the flexible updating model that described everyone else, suggesting anxiety changes the form of belief updating rather than only its speed.

**Research question (LLM generated):** Whether anxiety interferes with learning to stop trusting partners who exploit you, and whether any such deficit is specific to social learning.

**Study focus (LLM generated):** Trust learning under uncertainty; how anxiety impairs adaptive social learning, specifically learning to stop investing in exploitative social partners.

**Task description:** Participants played a repeated trust game with three preprogrammed online "partners" (and a matched slot-machine game), investing \$0.10–\$1.00 per trial; investments were quadrupled and the partner returned a proportion that drifted over 28 rounds per partner, creating change points between net-gain and net-loss blocks.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Other (social partner's monetary return / reciprocation); world (slot machine outcome) |
| Target (learns about) | Other's trustworthiness (probability that investing is worthwhile); slot-machine reward probability |
| f, model | Bayesian belief updating (generic) |
| θ, parameters | gamma_0pos, gamma_0neg (decay intercepts), gamma_1pos, gamma_1neg (entropy-dependent dynamic decay), β (inverse temperature), bias |
| θ, social parameter | gamma_1pos |
| Y, fit to | choice behavior (binarized investment decisions: \$1.00 vs \$0.10) |

## Computational level

**Players:** Single agent (participant), multi-target (3 preprogrammed partners; within-subject social vs. non-social conditions)

**Agent constellation:** Dyadic-interactive (Classic dynamic trust game: participant invests with a partner who reciprocates (returns a proportion) each round; though the three partners were preprogrammed algorithms rather than live humans, the task structure is a canonical one-participant-one-partner iterated exchange game.)

**Topic (LLM generated):** Mentalizing and social inference; Modulators and contexts of learning; Uncertainty and change; Trust and trustworthiness; Trait and impression learning; Uncertainty and change

**Agent goal:**

- Prediction: Predicting what proportion of a quadrupled investment each partner (or slot machine) will return on the next trial, given drifting return rates around the break-even .25 boundary.
- Inference: Maintaining a beta-distributed belief (mean plus uncertainty) about whether a given partner is currently worth trusting, updated separately for positive and negative outcomes with decay rates gamma_pos and gamma_neg.
- Action / policy: Choosing how much of the \$1.00 endowment to invest on each trial (slider in \$0.10 steps), i.e. when to stop investing in an exploitative partner.

**Partner type:** artificial (Three 'online players' with MTurk usernames whose returns followed preprogrammed drifting algorithms with a 4% noise boundary; participants believed they were real MTurk players making real decisions.)

**Setting:** online

**Stimuli:** MTurk usernames (anonymous online partners), slider bar for investment amounts, monetary feedback (proportion of quadrupled investment returned)

**Keywords:** anxiety, social learning, uncertainty sensitivity, Bayesian reinforcement learning, trust game, open data

### Main results and effect sizes

- Healthy subjects invested more in slot-machine game than trust game (d = 0.13, 95% CI [-0.079, -0.042])
- Asymmetric investment across trust-game player types (F(2,512) = 23.52, d = 0.61)
- Greater first-impression bias in social vs. non-social domain (t(256) = 2.74, 95% CI [0.007, 0.043])
- Anxiety x Valence interaction on trust-game investments (F(1,352) = 6.30, generalized eta-squared = .005)
- Anxiety x Condition interaction on decay-rate difference (F(1,352) = 4.14, generalized eta-squared = .005)
- Anxious subjects showed significantly different decay rate in trust game vs. healthy (t(352) = -2.57, p = .011) but not in slot-machine game (t(352) = -0.045, p = .96)
- DBRL best-fitting model for healthy subjects (pxp > .99 for both games); no clear DBRL vs. BRL preference for anxious subjects (TG pxp = .56, SM pxp = .54)

**Effect sizes:**

- Healthy subjects invested more in slot-machine game than trust game (d = 0.13, 95% CI [-0.079, -0.042])
- Asymmetric investment across trust-game player types (F(2,512) = 23.52, d = 0.61)
- Greater first-impression bias in social vs. non-social domain (t(256) = 2.74, 95% CI [0.007, 0.043])
- Anxiety x Valence interaction on trust-game investments (F(1,352) = 6.30, generalized eta-squared = .005)
- Anxiety x Condition interaction on decay-rate difference (F(1,352) = 4.14, generalized eta-squared = .005)
- Anxious subjects showed significantly different decay rate in trust game vs. healthy (t(352) = -2.57, p = .011) but not in slot-machine game (t(352) = -0.045, p = .96)
- DBRL best-fitting model for healthy subjects (pxp > .99 for both games); no clear DBRL vs. BRL preference for anxious subjects (TG pxp = .56, SM pxp = .54)

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (online partner/trustee) [social] |
| Source content | outcome (monetary return on investment) [non-social] |
| Target type | other (online partner/trustee) [social] |
| Target content | state (trustworthiness / reward probability) [social] |

## Algorithmic level

**Winning model:** Dynamic Bayesian RL (DBRL; 6 params: gamma_0pos, gamma_0neg, gamma_1pos, gamma_1neg, beta_inv_temp, bias) — Beta distribution belief tracking with valence-dependent decay modulated by entropy changes

**Family:** Bayesian belief updating (generic)

**Family, as the paper names it (from the paper):** Bayesian belief updating

**Class:** Prediction error learning / belief updating

**MB / MF / Bayesian:** Bayesian

**Learning algorithm class (LLM generated):** Bayesian or probabilistic inference

**Parameters** ([S] marks a social parameter):

- gamma_0pos: positive decay intercept (degree of decay of positive outcomes) [range 0.1–1.0]; Healthy TG mean = -0.87 (SE 0.04), SM mean = -0.88 (SE 0.04); Anxious TG mean = -0.82 (SE 0.06), SM mean = -0.79 (SE 0.06)
- gamma_0neg: negative decay intercept (degree of decay of negative outcomes) [range 0.1–1.0]; Healthy TG mean = -0.95 (SE 0.04), SM mean = -0.97 (SE 0.04); Anxious TG mean = -0.83 (SE 0.06), SM mean = -0.96 (SE 0.06)
- gamma_1pos [S]: positive dynamic decay (modulation of positive decay by entropy change Delta-H) [range -2.0 to 0]; Healthy TG mean = 0.44 (SE 0.02), SM mean = 0.43 (SE 0.02); Anxious TG mean = 0.54 (SE 0.03), SM mean = 0.53 (SE 0.03)
- gamma_1neg [S]: negative dynamic decay (modulation of negative decay by entropy change Delta-H) [range -2.0 to 0]; Healthy TG mean = 0.52 (SE 0.02), SM mean = 0.48 (SE 0.02); Anxious TG mean = 0.49 (SE 0.02), SM mean = 0.48 (SE 0.02)
- beta (inverse temperature): explore/exploit trade-off [range 1–20]; Healthy TG mean = 7.31 (SE 0.26), SM mean = 7.26 (SE 0.26); Anxious TG mean = 7.17 (SE 0.38), SM mean = 6.40 (SE 0.38)
- bias: choice benchmark for investing [range 0.1–1.0]; Healthy TG mean = 0.52 (SE 0.01), SM mean = 0.50 (SE 0.01); Anxious TG mean = 0.52 (SE 0.02), SM mean = 0.47 (SE 0.02)  [HIGH — values from Supplement Table S4]

**Update rule (LLM generated):**

```text
μ_jt = alpha/(alpha+beta), σ²_jt = alpha*beta/((alpha+beta)²(alpha+beta+1)) with alpha incremented +1 on a positive prediction error (proportion return > 0.25) and beta +1 on a negative prediction error (Supplement, 'Dynamic Bayesian reinforcement learning'); logit(γ_pos) = γ_0pos + γ_1pos ∆H; logit(γ_neg) = γ_0neg + γ_1neg ∆H (main text p. 596 and Supplement 'Decay'); α_{t+1} = α_t ∙ γ_pos; β_{t+1} = β_t ∙ γ_neg (Supplement 'Decay'); ∆H = H_t − H_{t−1}, H_t = −[p($1.00) log2 p($1.00) + p($0.10) log2 p($0.10)] (Supplement 'Entropy')
```

**Social term (LLM generated):**

```text
No explicit social term: the observation is the trustee's return (alpha +1 if proportion returned > 0.25, else beta +1; Supplement 'Dynamic Bayesian reinforcement learning'); social vs non-social is the Trust Game vs Slot Machine condition, compared on the decay-rate difference γ_0pos − γ_0neg (Results)
```

**Social parameter(s):** gamma_0pos - gamma_0neg (decay-rate difference) [S] — indexes asymmetric weighting of positive vs. negative social feedback; healthy subjects selectively shift toward weighting losses more in social contexts, anxious subjects do not. Also gamma_1pos, gamma_1neg — dynamic decay parameters indexing sensitivity to uncertainty changes.

**Social parameter, fitted value:** gamma_1pos = 0.44 (SD = 0.02, range -2.0–0)

### Model comparison

- 1. Dynamic Bayesian RL (DBRL) — family: Bayesian RL
- n_params: 6
- metric: AIC + BMS exceedance probability
- 2. Simplified Bayesian RL (BRL) — family: Bayesian RL
- n_params: 4
- metric: AIC + BMS exceedance probability
- 3. Standard Reinforcement Learning (RL) — family: RL (Q-learning)
- n_params: 3
- metric: AIC + BMS exceedance probability

**Comparison metric:** AIC + Bayesian Model Selection (BMS) with protected exceedance probability (pxp) using spm_BMS

**Fitting method:** individual-level-fit (MLE via fmincon in MATLAB across 5 iterations per subject)

**Fitted data:** choice behavior (binarized investment decisions: \$1.00 vs \$0.10)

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
| 10. Report results transparently | Yes |

## Study methodology, limitations and future directions

**Study design:** experiment (social (dynamic trust game) vs. matched non-social (slot-machine) context, within-subject; drifting reward contingencies with change points)

**Field of study:** Psychology

**Method:** behavioral / online

**Population:** healthy adults

**Sample size:** N = 354 (257 healthy, 97 clinically significant anxiety on GAD-7; from initial N = 412 recruited on MTurk; 58 excluded based on AIC criteria); ages mean = 34.61, SD = 9.41; 53.1% female

**Publication type:** peer-reviewed journal

**Preregistered:** No (explicitly stated: "The design and analysis plans were not preregistered.")

**Role of modeling:** outcome / biomarker (Decay-rate asymmetry (γ_neg > γ_pos) emerged for healthy subjects specifically in the social context but not in anxious subjects; the anxiety group (measured, not manipulated) showed reduced uncertainty-driven learning.)

**Code / repository:** [https://osf.io/ea67f/](https://osf.io/ea67f/)

**Limitations (from the paper):**

- The design and analysis plans were not preregistered"
- authors acknowledge that overinvestment in exploitative partners by anxious individuals "could also indicate use of an alternative decision policy—one in which subjects were strategically forgoing monetary gains to promote trust and cooperation in exploitative social partners"
- authors note this "may represent learning differences at the level of decision making rather than at the level of uncertainty perception"
- future research needed to "further explore how uncertainty perception affects downstream learning and decision-making."

**Future directions (from the paper):**

- This specific pattern of behavioral rigidity highlights the importance of continued work to examine the link between uncertainty sensitivity and learning in anxiety disorders.
- Future research should further explore how uncertainty perception affects downstream learning and decision-making.
- This possibility may represent learning differences at the level of decision making rather than at the level of uncertainty perception, suggesting a need to dissociate the two.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: partly; target: partly; context: social |
| Algorithmic | parametric; source+target+context |
| Neural | no imaging |

---

Study ID `acb32d7c8936fcfe9_s1` · [Open this study on the review website](../index.html#paper/lamba2020a)
