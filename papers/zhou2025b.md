# Zhou et al. (2025), Study 2 of 2

**Learning reduces ingroup bias more with perceived losses than gains across cultures**

Zhou, Y., Lindström, B., Soutschek, A., Kang, P., Han, S., Tobler, P. N., & Hein, G. (2025). Learning reduces ingroup bias more with perceived losses than gains across cultures. *npj Science of Learning*, *10*, 76. https://doi.org/10.1038/s41539-025-00362-x

2025 · peer-reviewed journal · [DOI: 10.1038/s41539-025-00362-x](https://doi.org/10.1038/s41539-025-00362-x) · [code/repository](https://osf.io/cbpm4/)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 2

Studies in this paper: [Study 1](zhou2025a.md) · Study 2

Tags: Wilson–Collins validated (simulation, parameter and model recovery, posterior predictive checks), code available, behavioral, Healthy adults, Psychology

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** In a Chinese sample, experience with individual members reduced group bias, mainly by improving impressions of the outgroup, but the gain versus loss framing that mattered elsewhere had no overall effect here and emerged only among participants who identified weakly with their group. Direct experience can erode group bias, and how much a framing manipulation contributes depends on how strongly a person is invested in their group identity.

**Research question (LLM generated):** Whether learning about individual ingroup and outgroup members reduces group bias, and whether framing the same outcomes as gains or as losses changes this.

**Study focus (LLM generated):** Ingroup bias learning; how framing interactions as gains vs. losses affects learning-related changes in intergroup impressions, moderated by ingroup identification, in a collectivistic culture.

**Task description:** Chinese participants viewed pre-recorded choices from ingroup (Chinese) or outgroup (German) individuals who could give (Gain frame) or take (Loss frame) money, with identical net payoffs. Over 96 trials, participants rated closeness and expectancy, with impressions measured pre- and post-learning.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Other (ingroup/outgroup members); monetary outcomes (gains or losses). |
| Target (learns about) | Other (ingroup/outgroup members); impressions and closeness (social evaluation). |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | alpha_pos_in, alpha_pos_out, alpha_neg_in, alpha_neg_out, β (Learning Model 3); plus Closeness Model 2 fitted separately per group: W_pos, W_neg, W0, γ x {ingroup, outgroup} = 8 further parameters |
| θ, social parameter | alpha_pos_in |
| Y, fit to | choice behavior (expectancy ratings and closeness ratings). |

## Computational level

**Players:** Single agent (participant), multi-target (6 ingroup Chinese individuals, 6 outgroup German individuals); between-subjects framing (Gain vs. Loss).

**Agent constellation:** Group [medium confidence] (Chinese participants viewed pre-recorded choices attributed to one of 6 ingroup or 6 outgroup individuals per trial (12 total); explicitly observational (pre-recorded, no live exchange) but spans multiple distinct targets across trials, so coded Group (multi-partner observational exposure) rather than a single-target Dyadic-observation.)

**Topic (LLM generated):** Groups, identity and social structure; Mentalizing and social inference; Affective, moral and prosocial learning; Prejudice and intergroup bias; Intergroup impression formation; Trait and impression learning; Social affiliation and relational value

**Agent goal:**

- Prediction: Trial-wise expectancy rating of receiving 5 MU (Gain) or losing 5 versus 10 MU (Loss) from the ingroup or outgroup individual.
- Evaluation: Updating trial-wise closeness to ingroup and outgroup, and pre- versus post-task impression ratings, from accumulated positive and negative prediction errors.

**Partner type:** artificial (Chinese participants were shown pre-recorded choices attributed to one of six Chinese (ingroup) or six German (outgroup) individuals; as in Study 1 the give/take feedback sequence was computer-generated and identical across participants.)

**Setting:** lab

**Stimuli:** Room labels (A/B) indicating ingroup/outgroup, pre-recorded monetary decisions (0 or 5 MU in Gain frame; 5 or 10 MU taken in Loss frame), manikin closeness scale.

### Main results and effect sizes

- No significant Frame x Group x Time interaction in East Asian sample (chi-squared = 1.01, p = 0.31, beta = 0.06)
- Significant Group x Time interaction across both frames (chi-squared = 50.15, p < 0.001, beta = -0.35): learning reduced ingroup bias overall
- Outgroup impressions improved (chi-squared = 29.62, p < 0.001, beta = 0.38); ingroup impressions decreased (chi-squared = 4.10, p = 0.043, beta = -0.16)
- Frame x Ingroup identification interaction on impression change (beta = 0.41, t(95) = 2.96, p = 0.004): only low-identification participants showed frame-dependent bias reduction
- Ingroup identification moderated W_neg_in -> impression change relationship (beta = 0.50, t(45) = 2.97, p = 0.005)
- Significant Group x Valence interaction on learning rates (chi-squared = 5.20, p = 0.023): alpha_neg lower for ingroup than outgroup
- Ingroup identification mediated culture effects on learning rate differences for negative PEs (indirect effect = 0.12, 95% CI [0.023, 0.225]) and positive PEs (indirect effect = -0.10, 95% CI [-0.18, -0.01])

**Effect sizes:**

- Group x Time: beta = -0.35
- Outgroup impression improvement: beta = 0.38
- Ingroup impression decrease: beta = -0.16
- Frame x Ingroup identification interaction: beta = 0.41
- Ingroup identification moderation of W_neg_in: beta = 0.50
- Cultural difference in ingroup identification: Cohen's d = 1.26

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (ingroup or outgroup member) [social] |
| Source content | outcome (monetary gain/loss) [non-social] |
| Target type | other (ingroup member) / other (outgroup member) [social] |
| Target content | state (mental state; impression/closeness) [social] |

## Algorithmic level

**Winning model:** Learning Model 3: RW with 4 learning rates (alpha_pos_in, alpha_pos_out, alpha_neg_in, alpha_neg_out; 1 beta) for expectancy; Closeness Model 2: weighted cumulative PE model with separate W_pos, W_neg, W0, gamma for closeness updating.

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Rescorla-Wagner

**Class:** Prediction error learning.

**MB / MF / Bayesian:** MF

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- Learning Model 3:
- alpha_pos_in [S]: Loss M = 0.46 (SD 0.39), Gain M = 0.93 (SD 0.19)
- alpha_pos_out [S]: Loss M = 0.43 (SD 0.39), Gain M = 0.37 (SD 0.34)
- alpha_neg_in [S]: Loss M = 0.11 (SD 0.18), Gain M = 0.10 (SD 0.17)
- alpha_neg_out [S]: Loss M = 0.17 (SD 0.23), Gain M = 0.14 (SD 0.18)
- beta: Loss M = 0.80 (SD 0.36), Gain M = 0.87 (SD 0.35)
- Closeness Model 2:
- W_pos_in [S]: Loss M = 0.36 (SD 1.57), Gain M = 0.24 (SD 2.10)
- W_pos_out [S]: Loss M = 0.56 (SD 1.79), Gain M = 0.96 (SD 1.73)
- W_neg_in [S]: Loss M = 0.39 (SD 1.33), Gain M = 0.38 (SD 1.47)
- W_neg_out [S]: Loss M = 0.30 (SD 1.50), Gain M = 0.34 (SD 0.72)
- W0_in [S]: Loss M = 6.58 (SD 1.78), Gain M = 7.07 (SD 2.09)
- W0_out [S]: Loss M = 4.67 (SD 2.12), Gain M = 4.75 (SD 2.42)
- gamma_in [S]: Loss M = 0.81 (SD 0.28), Gain M = 0.73 (SD 0.38)
- gamma_out [S]: Loss M = 0.88 (SD 0.20), Gain M = 0.88 (SD 0.20)

**Update rule (LLM generated):**

$$
V_i(t+1) = V_i(t) + \alpha _i \delta _i
$$

**Social term (LLM generated):**

```text
ΔCloseness_i(t) = W_0 + W_pos Σ_{j=1}^{t} γ^{t−j} δ_pos_ij + W_neg Σ_{j=1}^{t} γ^{t−j} δ_neg_ij (Eq. 5, Closeness Model 2, Methods p. 10; i = ingroup or outgroup, fitted separately per group giving W_pos_in, W_neg_in, W_pos_out, W_neg_out); group-specific learning rates α_i in Eq. 1
```

**Social parameter(s):** W_neg_in [S] — weight given to negative ingroup prediction errors on closeness updating; its relationship to impression change was moderated by ingroup identification (only significant for low-identification participants).

**Social parameter, fitted value:** alpha_pos_in = 0.46 (SD = 0.39)

### Model comparison

- Learning Model 1 (1 LR): K=2
- Loss AIC=-14684, XP=0
- Gain AIC=-16330, XP=0
- Learning Model 2 (2 LRs): K=3
- Loss AIC=-14598, XP=0
- Gain AIC=-15720, XP=0
- Learning Model 3 (4 LRs): K=5
- Loss AIC=-16010, XP=1
- Gain AIC=-17776, XP=1 (WINNER)
- Closeness Model 1 (group-specific W): K=3
- Ingroup Loss AIC=1760, XP=0.02
- Ingroup Gain AIC=-770, XP=0
- Closeness Model 2 (outcome-specific W): K=4
- Ingroup Loss AIC=1492, XP=0.98
- Ingroup Gain AIC=-1078, XP=1 (WINNER)

**Comparison metric:** AIC fed into random-effects Bayesian model selection (exceedance probability, XP).

**Fitting method:** individual-level-fit (MLE via least squares with BFGS optimization).

**Fitted data:** choice behavior (expectancy ratings and closeness ratings).

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | Yes |
| 3. Simulate, simulate, simulate | Yes |
| 4. Fit the parameters | Yes |
| 5. Check parameter recovery | Yes |
| 6. Check model recovery | Yes |
| 7. Fit real data and compare models | Yes |
| 8. Validate the winning model | Partial |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | Yes |

## Study methodology, limitations and future directions

**Study design:** experiment (Gain vs Loss frame, ingroup vs outgroup partner, and culture (Western vs East Asian sample))

**Field of study:** Psychology

**Method:** behavioral

**Population:** healthy adults (M=21.50)

**Sample size:** N = 100 (50 Gain frame, 49 Loss frame after 1 exclusion for technical issues); all male; mean age 21.50 +/- 2.66 years; Chinese.

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Role of modeling:** mediator / correlate (The fitted weight on negative ingroup prediction errors (W_neg_in) correlated with the reduction of ingroup impression bias, and this coupling was moderated by frame (Loss vs Gain) and by ingroup identification.)

**Code / repository:** [https://osf.io/cbpm4/](https://osf.io/cbpm4/)

**Limitations (from the paper):**

- Same as Study 1 — "Our two independent samples consisted of male participants... limited the generalizability of current results"
- "the differing group induction procedures used in each study may introduce context-specific confounding factors."

**Future directions (from the paper):**

- Future work should investigate whether glorification independently influences outgroup-specific learning processes, such as discounting positive outgroup interactions or amplifying negative ones.
- Our two independent samples consisted of male participants... limited the generalizability of current results. Future research should investigate the contextual influence on intergroup impression formation in females.
- The differing group induction procedures used in each study may introduce context-specific confounding factors. Future research could improve comparability by adopting standardized induction protocols.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: social; context: social |
| Algorithmic | parametric; source+target |
| Neural | no imaging |

## Fields flagged low or medium confidence

- preregistered: not mentioned (MEDIUM)
- alpha_pos_in Gain frame M = 0.93 — unusually high, near ceiling; may indicate identifiability issues for this specific cell (LOW)

## Task figure

![Task figure](../task_figures/a7cc156a3678a43c8.jpg)

Automatically extracted from the paper PDF: the largest image on the page carrying the Figure 1 caption. Occasionally this is the wrong panel.

---

Study ID `a7cc156a3678a43c8_s2` · [Open this study on the review website](../index.html#paper/zhou2025b)
