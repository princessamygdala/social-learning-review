# Schultner et al. (2024), Study 6 of 6

**Transmission of social bias through observational learning**

Schultner, D. T., Lindström, B. R., Cikara, M., & Amodio, D. M. (2024). Transmission of social bias through observational learning. *Science Advances*, *10*(26), eadk2030. https://doi.org/10.1126/sciadv.adk2030

2024 · peer-reviewed journal · [DOI: 10.1126/sciadv.adk2030](https://doi.org/10.1126/sciadv.adk2030) · [code/repository](https://osf.io/en92m/)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 3

Studies in this paper: [Study 1](schultner2024g.md) · [Study 2](schultner2024h.md) · [Study 3](schultner2024i.md) · [Study 4](schultner2024j.md) · [Study 5](schultner2024k.md) · Study 6

Tags: Wilson–Collins validated (simulation, parameter and model recovery, posterior predictive checks), preregistered, code available, online, Healthy adults, Psychology

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Overall bias acquisition did not depend on the demonstrator's supposed competence, but observers tracked a competent demonstrator's particular bias more closely. Perceived expertise modulates how faithfully a specific bias is copied without acting as a filter that blocks transmission.

**Research question (LLM generated):** Whether believing a demonstrator to be competent changes how strongly their bias is taken on.

**Study focus (LLM generated):** Effect of perceived demonstrator competence on observational bias transmission

**Task description:** Same paradigm but participants were told the demonstrator performed either well (80% correct) or poorly (40% correct) on a prior task, to test whether perceived competence modulates the strength of observational bias acquisition.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Other (demonstrator's biased choice actions) + world (reward outcomes from group member targets) |
| Target (learns about) | Same as Study 1 |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | alpha_pos, alpha_neg, κ (group-level action learning rate), β |
| θ, social parameter | κ |
| Y, fit to | choice behavior |

## Computational level

**Players:** Single agent (observer/participant), multi-target (8 avatars from 2 groups; yoked to demonstrator, 2 participants per demonstrator per condition)

**Agent constellation:** Dyadic-observation (Demonstrator competence (prior task performance) manipulated, but paradigm remains single-demonstrator passive observation.)

**Topic (LLM generated):** Groups, identity and social structure; Learning strategies, modalities and selection; Mentalizing and social inference; Advice, instruction and communicated information; Norms, conformity and collective influence; Group attributes and stereotypes; Prejudice and intergroup bias; Intergroup impression formation; Observational learning; Copy strategies; Credit assignment in social settings; Source credibility and expertise; Social transmission and cascades

**Agent goal:**

- Prediction: Predicting whether a target player will share a point if chosen.
- Inference: Inferring the target's value from the demonstrator's selection, weighted by an inference about how knowledgeable/competent that demonstrator is.
- Evaluation: Updating target and group values from observed actions and rewards, with the action learning contribution scaled by perceived demonstrator competence.
- Action / policy: Choosing between paired group members in the incentivized test phase.

**Partner type:** mixed (Replayed choices of real human demonstrators (drawn from the Study 1 set) with competence framing manipulated; target players were avatars with programmed sharing rates.)

**Setting:** online

**Stimuli:** Same as Study 1, plus graphical competence manipulation (performance display)

### Main results and effect sizes

- Group bias present (β = 0.49, Wald z = 2.52)
- Competence moderated demonstrator-observer bias link (interaction: β = -0.51, Wald z = -2.66)
- High competence: r = .49 demonstrator-observer correlation
- Low competence: r = .28 demonstrator-observer correlation
- No competence x group membership interaction on overall group bias (β = -0.24, Wald z = -0.62, BF(incl) = 0.01)
- Misperceived group sharing difference (β = 2.43, Wald z = 3.15)

**Effect sizes:**

- Group effect: β = 0.49, SE = 0.20
- Competence x Observed bias interaction: β = -0.42, SE = 0.19 (robust to outlier exclusion)
- High competence dem-obs correlation: ρ = .51 (Spearman)
- Low competence dem-obs correlation: ρ = .30
- Group misperception: β = 2.43, SE = 0.77

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (demonstrator) [social] |
| Source content | action/policy (choice behavior toward group members) [social] |
| Target type | group (two social groups) [social] |
| Target content | stimulus (reward value / preference for group members) [social] |

## Algorithmic level

**Winning model:** Hybrid RW with valenced reward learning + group-level action learning (Model 5: α+, α-, κ_group, β). Note: Model 6 (target-level) had lower mean AIC (115.17 vs 117.80) but authors report 57% group-level Akaike weight favoring Model 5.

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** EWA

**Class:** Prediction error learning (dual-source: reward PE + action PE)

**MB / MF / Bayesian:** MF

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- α+ mean = .31, α- mean = .26, κ mean = .15, β mean = .56
- All other algorithmic fields same as Study 1.

**Update rule (LLM generated):**

```text
Materials and Methods, 'Combined reward and action learning' (p. 8-9; also Supplementary Materials 'Computational Models'): Q^i_{t+1} = Q^i_t + α(R_t − Q^i_t) + κ(A_t − Q^i_t); in the winning valenced model the reward learning rate is valence-dependent, 'Reward learning' section: Q^i_{t+1} = Q^i_t + α^{+/−}(R_t − Q^i_t); choice (Supplementary Materials): P_i = e^{Q_i/β} / Σ_{j=1}^{2} e^{Q_j/β}
```

**Social term (LLM generated):**

```text
'Action learning' (Materials and Methods, p. 8; Supplementary Materials): Q^i_{t+1} = Q^i_t + κ(A_t − Q^i_t), 'Observers update their action value Q of a target i at trial t from the observed action A, scaled by the action learning rate κ'; in the winning Model 5 this term updates 'the entire group's Q values' (group-level action learning) rather than only the chosen target
```

**Social parameter(s):** κ (action learning rate) -- captures how much the demonstrator's choice (action toward a social group member) shapes the observer's own valuation; this is the "value shaping" parameter

**Social parameter, fitted value:** κ

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| M1: Basic reward learning | RW | 2 | AIC |
| M2: Valenced reward learning | RW | 3 | AIC |
| M3: Group-level action learning | RW (action) | 2 | AIC |
| M4: Target-level action learning | RW (action) | 2 | AIC |
| M5: Valenced reward + group-level action (WINNING) | Hybrid RW | 4 | AIC |
| M6: Valenced reward + target-level action | Hybrid RW | 4 | AIC |

**Comparison metric:** AIC

**Fitting method:** individual-level-fit

**Fitted data:** choice behavior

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
| 10. Report results transparently | Partial |

## Study methodology, limitations and future directions

**Study design:** experiment (observational-learning conditions: demonstrator group bias, partial vs full reward feedback, human vs computer demonstrator, and demonstrator competence framing)

**Field of study:** Psychology

**Method:** behavioral / online

**Population:** healthy adults

**Sample size:** N = 303 (from 355; 149 women, 149 men, 1 other, 2 nonconforming, 2 unreported; M_age = 40.76, SD = 12.25; MTurk)

**Publication type:** peer-reviewed journal

**Preregistered:** Yes (aspredicted.org/VMI_YSV)

**Role of modeling:** mediator / correlate (A hybrid reward+action-learning model best fit choices, and the action-learning (value-shaping) parameter captured the demonstrator's choice influence that drove observers' acquired group bias and misperceived target reward rates; the competence manipulation moderated how strongly demonstrator bias mapped onto observer bias, reproduced by model simulations.)

**Code / repository:** [https://osf.io/en92m/](https://osf.io/en92m/)

**Limitations (from the paper):**

- Same as overall paper

**Future directions (from the paper):**

None recorded.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: partly; target: social; context: none |
| Algorithmic | parametric; source+target |
| Neural | no imaging |

## Fields flagged low or medium confidence

- winning_model (MEDIUM): Paper designates Model 5 (group-level) as winning via Akaike weights (57% vs 43%), but Table S2 shows Model 6 (target-level) has lower mean AIC in all studies including Study 1
- model_params (MEDIUM): Fitted parameter values (Tables S3, S4) are reported for Model 6 only, not the designated winning Model 5
- wc_10 (MEDIUM): No explicit data/code sharing statement found in paper or supplement

## Task figure

![Task figure](../task_figures/a89810dc3e613b00c.jpg)

Automatically extracted from the paper PDF: the largest image on the page carrying the Figure 1 caption. Occasionally this is the wrong panel.

---

Study ID `a89810dc3e613b00c_s6` · [Open this study on the review website](../index.html#paper/schultner2024l)
