# Christopoulos & King-Casas (2015)

**With you or against you: Social orientation dependent learning signals guide actions made for others**

Christopoulos, G. I., & King-Casas, B. (2015). With you or against you: Social orientation dependent learning signals guide actions made for others. *NeuroImage*, *104*, 326–335. https://doi.org/10.1016/j.neuroimage.2014.09.011

2015 · peer-reviewed journal · [DOI: 10.1016/j.neuroimage.2014.09.011](https://doi.org/10.1016/j.neuroimage.2014.09.011)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 5

Tags: fMRI · neural, Healthy adults, Neuroscience

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Errors about one's own outcomes and errors about a partner's outcomes are computed by different systems, and only the latter is scaled by social orientation, reversing in sign between cooperatively and competitively oriented people. Learning about others' outcomes is therefore not neutral information uptake but is shaped by whether the other person's gain is treated as good or bad.

**Research question (LLM generated):** Whether the brain tracks errors in predicting outcomes for another person separately from errors about one's own outcomes, and whether this depends on how cooperative or competitive the person is.

**Study focus (LLM generated):** Social orientation-dependent reward learning for others; how cooperative vs. competitive social value orientation modulates reinforcement learning signals when actions produce outcomes for both self and a social partner.

**Task description:** Participants chose between two fractal stimuli probabilistically (80:20) associated with monetary gains or losses for themselves and an anonymous social partner across six conditions varying the magnitude and valence of self- and other-outcomes. Social value orientation (cooperative, individualistic, competitive) was assessed separately via a parametric estimation by sequential testing (PEST) procedure.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Self and other; monetary outcomes of own choices for oneself and for an anonymous social partner |
| Target (learns about) | Other (anonymous partner); value of actions for social partner, weighted by social orientation (gamma parameter) |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | alpha_S, alpha_O, β for each of 6 conditions (18) + γ (social orientation, -1 or +1) |
| θ, social parameter | γ |
| Y, fit to | choice behavior |

## Computational level

**Players:** Single agent (participant), single anonymous other (passive recipient)

**Agent constellation:** Dyadic-observation [medium confidence] (Only the participant makes choices; the anonymous social partner is a passive recipient of self/other-outcome allocations and never acts or responds within the task (confirmed in text: 'anonymous social partner'/'anonymous participant' described only as recipient). This does not cleanly fit any category (it is not literally 'observing' another's actions, nor a live two-way exchange), so it is coded as the closest fit: a single, non-responsive other with no live back-and-forth, rather than Individual, since a distinct social target is nonetheless central to the task.)

**Topic (LLM generated):** Affective, moral and prosocial learning; Prosocial and altruistic learning; Antisocial and exploitative learning; Motivation and social value orientation

**Agent goal:**

- Prediction: Predicting, for each fractal, the probabilistic (80:20) monetary gain or loss it delivers to oneself and, separately, to the social partner.
- Evaluation: Maintaining separate expected values for self (EV_S) and other (EV_O), where the other's monetary outcome is subjectively transformed by the gamma social-preference coefficient before generating a prediction error.
- Action / policy: Selecting which of two fractals to choose given the learned joint self/other value under one's cooperative or competitive orientation.

**Partner type:** human (An anonymous second participant who was really paid from a randomly selected subset of the decision-maker's choices; the partner never made decisions affecting the participant and identities were never revealed.)

**Setting:** lab

**Stimuli:** Abstract fractals, monetary outcomes (±\$70 ± noise) for self and other

**Keywords:** Reward learning, Prediction error, Social neuroscience, fMRI, Social value orientation, Social orientation

### Main results and effect sizes

- PE_S correlated with bilateral ventral striatum activity across all conditions (peak: 4, 10, -4; p < .01 FWE whole-brain corrected)
- PE_O (preference-dependent) correlated with mPFC activity (peak: 10, 54, 0; p < .01 FWE whole-brain corrected)
- Region x PE type interaction: F(1,71) = 9.3, p < .005, confirming double dissociation between striatum (PE_S) and mPFC (PE_O)
- SVO correlated with mPFC BOLD response difference at 4s post-outcome (r = .37, p < .005)
- SVO correlated with model-free logistic regression beta for other-outcomes (R² = .22, p < .001)
- Cooperative individuals: negative mPFC response to positive PE_O; Competitive individuals: positive mPFC response to positive PE_O
- Winning model (with gamma) AIC = 531.08 vs. model without gamma AIC = 558.6

**Effect sizes:**

- Region x PE type interaction: F(1,71) = 9.3
- SVO-BOLD correlation: r = .37
- SVO-model-free correlation: R² = .22
- Mean pseudo-R² for winning model: .32

### Source and target

| Role | Coded value |
|---|---|
| Source type | self [non-social] |
| Source content | outcome [non-social] |
| Target type | other (anonymous partner) [social] |
| Target content | outcome (value of actions for other, weighted by social orientation) [social] |

## Algorithmic level

**Winning model:** Hybrid Q-learning with separate self/other PE and social orientation weighting: EV_S updated by α_S * PE_S; EV_O updated by α_O * PE_O where PE_O = γ(V_O) - EV_O; choice via softmax on EV_NET = EV_S + EV_O with temperature β. γ = +1 or -1 (cooperative/competitive).

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Rescorla-Wagner

**Class:** Prediction error learning (dual-channel: self-value and preference-weighted other-value)

**MB / MF / Bayesian:** MF

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- α_S: learning rate for self-outcomes (mean values vary by condition and SVO group; e.g., Condition A cooperative: 0.512, individualistic: 0.348, competitive: 0.297)
- α_O: learning rate for other-outcomes (mean values vary by condition and SVO group; e.g., Condition A cooperative: 0.395, individualistic: 0.357, competitive: 0.279)
- β: temperature/inverse temperature parameter (mean values vary; e.g., Condition A cooperative: 0.472, individualistic: 0.194, competitive: 0.231)
- γ [S]: social orientation weighting parameter, takes values +1 (cooperative) or -1 (competitive); transforms other-value prediction error according to social preference

**Update rule (LLM generated):**

$$
EV_{S,t} = EV_{S,t-1} + \alpha _S (PE_{S,t}), PE_{S,t} = V_{S,t} - EV_{S,t}
$$

**Social term (LLM generated):**

```text
PE_{O, t} = γ(V_{O, t}) − EV_{O, t}, 'V_{O, t} is the reward received by the [other] subject at time t, while γ takes the values of 1 or −1 in order to allow for both cooperative and competitive orientations' (Methods, p. 328)
```

**Social parameter(s):** γ (gamma) — social orientation weighting parameter that transforms monetary outcomes received by the social partner according to the decision-maker's cooperative (+1) or competitive (-1) orientation. Positive γ means positive other-outcomes produce positive PE_O; negative γ reverses this.

**Social parameter, fitted value:** γ

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| Hybrid model (γ = ±1) | Q-learning | 19 | AIC = 531.08 |
| Alt (i): γ free in [-1,1] | Q-learning | 19 | AIC = 533.5 |
| Alt (ii): No γ | Q-learning | 18 | AIC = 558.6 |
| Alt (iii): Single bundled value (V_tot = V_self + γV_other) | Q-learning | 13 | AIC = 562.40 |
| Alt (iv): γ = 0 (ignore other) | Q-learning | 12 | AIC = 561.85 |
| Alt (v): Single α for self and other | Q-learning | 13 | AIC = 563.37 |

**Comparison metric:** AIC (Akaike Information Criterion); also pseudo-R² for model fit assessment. AIC = 2k - 2Log(L).

**Fitting method:** individual-level-fit (parameters estimated per subject; γ estimated from two conditions then held constant for remaining four; α_S, α_O, β estimated per block)

**Fitted data:** choice behavior

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | Partial |
| 3. Simulate, simulate, simulate | No |
| 4. Fit the parameters | Yes |
| 5. Check parameter recovery | No |
| 6. Check model recovery | No |
| 7. Fit real data and compare models | Yes |
| 8. Validate the winning model | Partial |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | Partial |

## Implementation level

**fMRI model type:** model-based fMRI (parametric regressors) — PE_S and PE_O from computational model used as parametric modulators of outcome phase in GLM

**Analysis type:** whole-brain

**Contrasts:**

- PE_S parametric modulator at outcome phase: ventral striatum (4, 10, -4
- p < .01 FWE whole-brain corrected)
- PE_O parametric modulator at outcome phase: mPFC (10, 54, 0
- p < .01 FWE whole-brain corrected)
- PE_O × SVO correlation at mPFC (r = .37, p < .005)
- Region × PE type interaction (F(1,71) = 9.3, p < .005)

**Key regions:** VS, striatum, mPFC

**Regions, atlas parcels of the reported peaks (LLM generated):** vmPFC, insula, dlPFC, striatum, hippocampus, amygdala, dmPFC, PCC/precuneus

### Peak coordinates (MNI)

| Region | x | y | z |
|---|---:|---:|---:|
| Frontal Sup Medial R (mPFC) | 10 | 54 | 0 |
| Insula R | 42 | 18 | -12 |
| BA 13 | 22 | 16 | -12 |
| Frontal Mid R | 22 | 56 | 28 |
| BA 25 | 2 | 6 | -6 |
| Caudate R (ventral striatum) | 4 | 10 | -4 |
| Putamen L | -8 | 8 | -8 |
| Extra-Nuclear | 28 | -24 | 2 |
| Fusiform R | 28 | -40 | -10 |
| Parahippocampal L | -30 | -34 | -12 |
| Caudate L | -12 | 20 | 10 |
| Cuneus R | 12 | -88 | 26 |
| Cerebellum Crus 1 R | 38 | -58 | -30 |
| Amygdala L | -19 | -2 | -11 |
| Frontal Sup Medial R | 4 | 60 | 14 |
| Frontal Sup Medial L | 0 | 52 | 8 |
| Precuneus R | 11 | -50 | 26 |
| Frontal Sup Medial R | 12 | 58 | 12 |
| Frontal Sup L | -14 | 60 | 16 |
| Precuneus R | 22 | -42 | 2 |
| Condition A | 6 | 4 | -4 |
| Condition B | -8 | 20 | -2 |
| Condition E | 16 | 6 | -8 |
| Condition F | -14 | -2 | 6 |

## Study methodology, limitations and future directions

**Study design:** experiment (six conditions varying magnitude/valence of outcomes to self and to the other participant)

**Field of study:** Neuroscience

**Method:** fMRI

**Population:** healthy adults

**Sample size:** N = 90 recruited; 10 excluded for unreliable SVO; 7 excluded for excessive movement; 1 excluded for missing responses; 1 condition of 1 subject excluded. Final N = 72 for neuroimaging analysis. Mean age 27.37 years; 28 female.

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Role of modeling:** mediator / correlate (The per-subject gamma parameter (competitive vs cooperative orientation) tracked an external social-value-orientation measure and determined the sign/magnitude of the other-value prediction-error signal in medial prefrontal cortex.)

**Code / repository:** not reported

**Limitations (from the paper):**

- The present design does not exhaustively examine how V_s and V_o are integrated in the human brain
- alternative models including fairness or inequity considerations could make similar predictions within the limited allocation space used
- it could be suggested that the MPFC PE_O signal reflects a non-social perceptual or learning process rather than specifically social learning
- further work required to elucidate the exact nature of the preference-dependent PE_O signal and its relationship to PE_S
- the current task does not include any strategic component.

**Future directions (from the paper):**

- elucidate nature of preference-dependent other-value PE signal
- extend signal to pharmacology, disease, stress, social norms, complex contexts
- how multiple channels of information combined in social decision
- test whether mPFC signal reflects social vs general numeric value

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: social; context: partly |
| Algorithmic | parametric; source+target |
| Neural | dissociated |

## Fields flagged low or medium confidence

- wc_3 (simulate): LOW confidence — no mention of simulation before fitting anywhere in text or supplement
- wc_5 (parameter recovery): LOW confidence — not mentioned
- wc_6 (model recovery): LOW confidence — not mentioned
- model_params mean values: MEDIUM confidence — means reported per condition per SVO group in SM Table 1, but no single overall mean per parameter
- ecological_validity: HIGH confidence — directly described in methods

## Task figure

![Task figure](../task_figures/a8298436254387388.jpg)

Automatically extracted from the paper PDF: the largest image on the page carrying the Figure 1 caption. Occasionally this is the wrong panel.

---

Study ID `a8298436254387388_s1` · [Open this study on the review website](../index.html#paper/christopoulos2015a)
