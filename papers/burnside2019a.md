# Burnside et al. (2019)

**The feedback-related negativity indexes prediction error in active but not observational learning**

Burnside, R., Fischer, A. G., & Ullsperger, M. (2019). The feedback-related negativity indexes prediction error in active but not observational learning. *Psychophysiology*, *56*(9), e13389. https://doi.org/10.1111/psyp.13389

2019 · peer-reviewed journal · [DOI: 10.1111/psyp.13389](https://doi.org/10.1111/psyp.13389)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 4

Tags: EEG / hyperscanning · neural, Healthy adults, Neuroscience

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** People learned from a partner's outcomes but less than from their own, and the early frontal feedback signal tracked prediction error only for outcomes they received themselves, while later components responded to observed outcomes as well. Observational learning does not simply reuse the same rapid feedback evaluation, and the tendency to overweight confirming outcomes was likewise weaker when merely watching.

**Research question (LLM generated):** Whether the early frontal feedback response indexes prediction error when an outcome is observed happening to someone else as it does for one's own outcomes.

**Study focus (LLM generated):** Observational learning -- whether the FRN (feedback-related negativity) encodes prediction error during observational vs. active reinforcement learning in a social dyadic context.

**Task description:** Pairs of participants performed a three-armed probabilistic bandit task, switching between actor and observer roles every 1-3 trials; the actor chose among three stimuli with different reward probabilities (good/neutral/bad) and received binary win/loss feedback visible to both players.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Self (own action outcomes) and other (partner's action outcomes); reward feedback on chosen stimuli |
| Target (learns about) | World; stimulus-outcome reward contingencies (which stimulus is most rewarding) |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | alpha_con_own, alpha_dis_own, alpha_con_obs, alpha_dis_obs (confirmatory/disconfirmatory learning rates for own and observed outcomes), β (inverse temperature) |
| θ, social parameter | alpha_con_own |
| Y, fit to | Choice behavior |

## Computational level

**Players:** Multi-agent (dyad), asymmetric (actor-observer roles alternating within pair)

**Agent constellation:** Dyadic-observation [medium confidence] (Two live, co-present participants play together in real time, alternating actor/observer roles every 1-3 trials within the same pair; although outcomes are not shared (observer does not win/lose points from the actor's outcome), the live paired/alternating-role structure is closer to Dyadic-interactive than to a passive Dyadic-observation of a fixed demonstrator.)

**Topic (LLM generated):** Learning strategies, modalities and selection; Observational learning

**Agent goal:**

- Prediction: Predicting the binary win/loss outcome of the chosen stimulus, yielding the trial-wise prediction error that is regressed against single-trial ERP amplitude at FCz and Pz.
- Evaluation: Updating the values of the three bandit stimuli (good, neutral, bad reward probabilities) from own and from observed outcomes, with separate learning rates for confirmatory and disconfirmatory feedback.

**Partner type:** human (A real co-participant; the pair was recruited together, sat together and had EEG recorded simultaneously from both members while alternating actor and observer roles every one to three trials.)

**Setting:** lab

**Stimuli:** White line drawings of animals/objects on black background; green smiling face (win) / red frowning face (loss) feedback

**Keywords:** EEG, FRN, methods, reinforcement learning, social learning

### Main results and effect sizes

- Participants learned to choose the good stimulus significantly above chance (68.8% vs. 33.3%; t(19) = 21.29, d = 4.88)
- Learning rates higher in acting (M = 0.28) vs. observing (M = 0.15) condition (F(1,19) = 24.25, eta-p-squared = 0.561)
- Confirmation bias: confirmatory LR (M = 0.30) > disconfirmatory LR (M = 0.14) (F(1,19) = 31.81, eta-p-squared = 0.626)
- Confirmatory outcome effect on choices stronger when personally received vs. observed (Role x Outcome Type interaction: F(1,19) = 35.04, eta-p-squared = 0.648)
- FRN (200-350 ms at FCz) covaried with PE in acting condition (t(18) = 4.09, d = 0.8) but not observing condition
- Role x PE interaction at FRN time window significant (t(18) = 3.59, d = 0.82)
- P3a (300-500 ms, FCz): outcome-driven, no Role x PE interaction (t(18) = -1.52, d = -0.35)
- P3b (400-650 ms, Pz): PE effect marginally role-dependent (t(18) = -2.66, d = -0.60); Role x PE significant at 462 ms (t(18) = -4.04, d = -0.93)
- FRN amplitude larger for losses (M = 3.09) vs. wins (M = 2.37) (F(1,18) = 8.86, eta-p-squared = 0.330)
- P3a larger acting (M = 3.00) vs. observing (M = 1.97) (F(1,18) = 8.13, eta-p-squared = 0.311)
- P3b larger acting (M = 3.31) vs. observing (M = 2.68) (F(1,18) = 9.50, eta-p-squared = 0.345)

**Effect sizes:**

- Participants learned to choose the good stimulus significantly above chance (68.8% vs. 33.3%; t(19) = 21.29, d = 4.88)
- Learning rates higher in acting (M = 0.28) vs. observing (M = 0.15) condition (F(1,19) = 24.25, eta-p-squared = 0.561)
- Confirmation bias: confirmatory LR (M = 0.30) > disconfirmatory LR (M = 0.14) (F(1,19) = 31.81, eta-p-squared = 0.626)
- Confirmatory outcome effect on choices stronger when personally received vs. observed (Role x Outcome Type interaction: F(1,19) = 35.04, eta-p-squared = 0.648)
- FRN (200-350 ms at FCz) covaried with PE in acting condition (t(18) = 4.09, d = 0.8) but not observing condition
- Role x PE interaction at FRN time window significant (t(18) = 3.59, d = 0.82)
- P3a (300-500 ms, FCz): outcome-driven, no Role x PE interaction (t(18) = -1.52, d = -0.35)
- P3b (400-650 ms, Pz): PE effect marginally role-dependent (t(18) = -2.66, d = -0.60); Role x PE significant at 462 ms (t(18) = -4.04, d = -0.93)
- FRN amplitude larger for losses (M = 3.09) vs. wins (M = 2.37) (F(1,18) = 8.86, eta-p-squared = 0.330)
- P3a larger acting (M = 3.00) vs. observing (M = 1.97) (F(1,18) = 8.13, eta-p-squared = 0.311)
- P3b larger acting (M = 3.31) vs. observing (M = 2.68) (F(1,18) = 9.50, eta-p-squared = 0.345)

### Source and target

| Role | Coded value |
|---|---|
| Source type | self (own action outcomes) AND Source type (social): other (partner's action outcomes) [non-social] |
| Source content | outcome (reward/no reward for own choices); Source content (social): outcome (reward/no reward for partner's choices) [non-social] |
| Target type | world (stimulus reward contingencies) [non-social] |
| Target content | stimulus value / state (stimulus-outcome associations) [non-social] |

## Algorithmic level

**Winning model:** Observational Confirmation Bias (OCB) model: RW with separate confirmatory/disconfirmatory LRs for own and observed outcomes (alpha_con_own, alpha_dis_own, alpha_con_obs, alpha_dis_obs, beta); updates both chosen and unchosen stimuli

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Rescorla-Wagner

**Class:** Prediction error learning (with confirmation bias)

**MB / MF / Bayesian:** MF

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- alpha_con_own [S]: confirmatory learning rate for own outcomes; mean = 0.40 (SE = 0.06)
- alpha_con_obs [S]: confirmatory learning rate for observed outcomes; mean = 0.19 (SE = 0.03)
- alpha_dis_own [S]: disconfirmatory learning rate for own outcomes; mean = 0.16 (SE = 0.03)
- alpha_dis_obs [S]: disconfirmatory learning rate for observed outcomes; mean = 0.11 (SE = 0.02)
- beta: inverse temperature (softmax); mean = 10.62 (SE = 2.21)

**Update rule (LLM generated):**

```text
c(t+1) = c(t) + α(t) δ_c(t) [Eq. 1, Section 2.5 'Computational models']; δ_c(t) = r(t) − c(t) [Eq. 2]; confirmation-bias rules: c(t+1) = c(t) + α_con/dis(t) δ_c(t); u(t+1) = u(t) + α_con/dis(t) δ_u(t) [Eq. 4]; δ_u(t) = 1 − r_c(t) − u(t) [Eq. 5]; P_c(t) = exp(c(t) β) / Σ exp(1−3(t) β) [Eq. 3]. Winning Model 4 (Observational Confirmation Bias) 'combined characteristics of the Confirmation Bias and Observational Learner models' with α_con_own, α_dis_own, α_con_obs, α_dis_obs and β (described in words; no separate equation).
```

**Social term (LLM generated):**

```text
Same update (Eq. 4) applied to the other player's outcomes with separate learning rates 'α_con_obs and α_dis_obs ... for the other player's outcomes' [Section 2.5, Model 4]; no distinct equation printed
```

**Social parameter(s):** alpha_con_obs and alpha_dis_obs -- separate learning rates for confirmatory and disconfirmatory observed (other's) outcomes, capturing the differential weighting of social vs. personal feedback

**Social parameter, fitted value:** alpha_con_own = 0.40 (SD = 0.06)

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| Random | Random baseline | 0 | BIC = 132.97 (x100) |
| Standard RW | Rescorla-Wagner | 2 | BIC = 65.63 (x100) |
| Observational Learner (Obs RW) | Rescorla-Wagner | 3 | BIC = 66.03 (x100) |
| Confirmation Bias | Rescorla-Wagner | 3 | BIC = 63.37 (x100) |
| Observational Confirmation Bias (OCB) | Rescorla-Wagner | 5 | BIC = 60.08 (x100) |

**Comparison metric:** BIC (Bayesian Information Criterion)

**Fitting method:** Individual-level fit (MLE via fmincon with 20 random starting points per participant)

**Fitted data:** Choice behavior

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

**fMRI model type:** none (EEG study -- model-based single-trial regression on ERP data)

**Analysis type:** N/A (no neuroimaging; EEG with a priori electrode sites FCz and Pz)

**Contrasts:**

- PE regressor on EEG at FCz (FRN time window 200-350 ms): significant in acting (t(18) = 4.09, d = 0.8), not significant in observing
- Role x PE interaction at FCz 274 ms (t(18) = 3.59, d = 0.82)
- PE regressor at FCz P3a time window (~408 ms): t(18) = -5.03, d = -1.15 (acting)
- PE regressor at Pz P3b time window (~572 ms): t(18) = -6.36, d = -1.46 (acting)
- Role x PE interaction at Pz 462 ms (t(18) = -4.04, d = -0.93)
- EV and Outcome decomposition in acting: EV negative (t(18) = -4.68, d = -1.07), Outcome positive (t(18) = 4.03, d = 0.92) at FRN -- confirms true PE encoding
- EV and Outcome decomposition in observing: EV negative (t(18) = -2.68, d = -0.61), Outcome not significant (t(18) = 0.35, d = 0.08) at FRN -- not true PE

**Key regions:** FRN at FCz (200-350 ms) indexes PE in active but not observational learning; P3a at FCz (300-500 ms) outcome-driven equally for own/observed; P3b at Pz (400-650 ms) outcome-driven, greater for own outcomes.

### Peak coordinates (MNI)

N/A -- EEG study; electrode sites FCz and Pz reported, no MNI coordinates.

## Study methodology, limitations and future directions

**Field of study:** Neuroscience

**Method:** EEG (hyperscanning -- simultaneous dual recording)

**Population:** healthy adults (M=22.3)

**Sample size:** N = 20 (16 female; mean age 22.3, SD = 3.4); 1 excluded from EEG analyses due to technical problem (N = 19 for EEG); recorded in 10 dyads

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Code / repository:** not reported

**Limitations (from the paper):**

- The observational PE signal may be weak because observed outcomes carried no personal consequence for the observer
- the observer did not make a choice, which may reduce pMFC engagement
- task or social context may determine involvement of structures in observational learning
- observational tasks might instigate model-based learning strategies that differ from model-free computations
- future research needed to identify how different aspects of an observational learning task impact the relationship between model variables and neural activity.

**Future directions (from the paper):**

None recorded.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: none; context: social |
| Algorithmic | parametric; source |
| Neural | shared |

## Fields flagged low or medium confidence

- wc_3 (simulate): LOW -- no mention of simulation before fitting
- wc_5 (parameter recovery): LOW -- not reported
- wc_6 (model recovery): LOW -- not reported
- wc_10 (transparent reporting): MEDIUM -- parameters reported but no data/code sharing mentioned

## Task figure

![Task figure](../task_figures/a286a3f21983708d7.jpg)

Automatically extracted from the paper PDF: the largest image on the page carrying the Figure 1 caption. Occasionally this is the wrong panel.

---

Study ID `a286a3f21983708d7_s1` · [Open this study on the review website](../index.html#paper/burnside2019a)
