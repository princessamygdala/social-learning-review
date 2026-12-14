# Schultner et al. (2024), Study 1 of 6

**Transmission of social bias through observational learning**

Schultner, D. T., Lindström, B. R., Cikara, M., & Amodio, D. M. (2024). Transmission of social bias through observational learning. *Science Advances*, *10*(26), eadk2030. https://doi.org/10.1126/sciadv.adk2030

2024 · peer-reviewed journal · [DOI: 10.1126/sciadv.adk2030](https://doi.org/10.1126/sciadv.adk2030) · [code/repository](https://osf.io/en92m/)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 3

Studies in this paper: Study 1 · [Study 2](schultner2024h.md) · [Study 3](schultner2024i.md) · [Study 4](schultner2024j.md) · [Study 5](schultner2024k.md) · [Study 6](schultner2024l.md)

Tags: Wilson–Collins validated (simulation, parameter and model recovery, posterior predictive checks), preregistered, code available, online, Healthy adults, Psychology

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Observers picked up their demonstrator's preference for one group over another even though group membership carried no information about reward, and they did so without being able to report that the demonstrator had any preference. Bias can be transmitted through behavior alone, below the level of anything the observer could articulate or explicitly endorse.

**Research question (LLM generated):** Whether a group bias can be transmitted to an observer purely by watching a biased person's choices and their outcomes.

**Study focus (LLM generated):** Observational learning of social group bias / prejudice transmission via value shaping

**Task description:** Participants observed a demonstrator's choices between members of two social groups (avatars) in a probabilistic learning task and the resulting reward feedback, then made their own incentivized choices between group members in a test phase without feedback.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Other (demonstrator's biased choice actions) + world (reward outcomes from group member targets) |
| Target (learns about) | Social group members' reward value; group-level preference |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | alpha_pos, alpha_neg, κ (group-level action learning rate), β |
| θ, social parameter | κ |
| Y, fit to | choice behavior (test phase choices) |

## Computational level

**Players:** Single agent (observer/participant), multi-target (8 avatars from 2 groups; yoked to 1 demonstrator)

**Agent constellation:** Dyadic-observation (Participant passively observes one yoked demonstrator's choices and reward feedback interacting with group-member targets; the demonstrator does not respond to or interact with the observer at all.)

**Topic (LLM generated):** Groups, identity and social structure; Learning strategies, modalities and selection; Mentalizing and social inference; Norms, conformity and collective influence; Group attributes and stereotypes; Prejudice and intergroup bias; Intergroup impression formation; Observational learning; Credit assignment in social settings; Social transmission and cascades

**Agent goal:**

- Prediction: Predicting whether a given group-member target will share a point (reward) if chosen.
- Inference: Inferring a target player's value/sharing tendency from the demonstrator's decision to select them, which produced the misperception that the demonstrator-preferred group shared more often.
- Evaluation: Assigning subjective reward value Q to individual targets and to their social group from observed demonstrator actions (action learning rate kappa) and observed target feedback (reward learning rate alpha).
- Action / policy: Choosing which of two paired players to interact with on each of up to 96 test-phase trials to maximize a cash bonus.

**Partner type:** mixed (The demonstrator was a real prior participant whose recorded choices were replayed; the eight target 'players' were avatars described as past participants but with experimenter-programmed sharing rates (30/70, 40/60, 60/40, 70/30).)

**Setting:** lab

**Stimuli:** Avatars representing social group members (blue/green group cues), binary monetary feedback ("Shared +1" or "Shared 0")

### Main results and effect sizes

- Observers acquired demonstrators' group bias (group effect: β = 0.30, Wald z = 2.63)
- Observers also learned individual reward rates (reward effect: β = 1.15, Wald z = 7.14)
- Demonstrator bias predicted observer bias (β = 0.41, r = .29)
- Observers misperceived group difference in sharing rates (β = 3.50, t = 2.40)
- Observers unaware of demonstrator group preference (BF = 0.047, supporting null)
- (Mis)perceived player rewards more strongly predicted own preferences than perceived demonstrator preferences (F = 21.7)

**Effect sizes:**

- Group effect on choice: β = 0.30, SE = 0.12
- Reward effect on choice: β = 1.15, SE = 0.16
- Demonstrator-observer bias correlation: r = .29
- Misattributed group sharing difference: β = 3.50, SE = 1.43
- BF for null (no awareness of demonstrator group preference) = 0.047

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

- α+ (positive reward learning rate) [0,1]: Mean = .34, Median = .19 (Study 1, Model 6 reported; Model 5 not separately reported)
- α- (negative reward learning rate) [0,1]: Mean = .29, Median = .08
- κ (action learning rate) [S] [0,1]: Mean = .13, Median = .02
- β (inverse temperature) [0.01, 100]: Mean = .56, Median = .12  Note: Table S3/S4 report parameters for Model 6 (target-level), not Model 5 (group-level). The paper designates Model 5 as winning by Akaike weights but only reports fitted parameters for Model 6.

**Update rule (LLM generated):**

```text
Materials and Methods, 'Combined reward and action learning' (p. 8-9; also Supplementary Materials 'Computational Models'): Q^i_{t+1} = Q^i_t + α(R_t − Q^i_t) + κ(A_t − Q^i_t); in the winning valenced model the reward learning rate is valence-dependent, 'Reward learning' section: Q^i_{t+1} = Q^i_t + α^{+/−}(R_t − Q^i_t); choice (Supplementary Materials): P_i = e^{Q_i/β} / Σ_{j=1}^{2} e^{Q_j/β}
```

**Social term (LLM generated):**

```text
'Action learning' (Materials and Methods, p. 8; Supplementary Materials): Q^i_{t+1} = Q^i_t + κ(A_t − Q^i_t), 'Observers update their action value Q of a target i at trial t from the observed action A, scaled by the action learning rate κ'; in the winning Model 5 this term updates 'the entire group's Q values' (group-level action learning) rather than only the chosen target
```

**Social parameter(s):** κ (action learning rate) -- captures how much the demonstrator's choice (action toward a social group member) shapes the observer's own valuation; this is the "value shaping" parameter

**Social parameter, fitted value:** κ (range 0–1)

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| M1: Basic reward learning | RW | 2 | AIC |
| M2: Valenced reward learning | RW | 3 | AIC |
| M3: Group-level action learning | RW (action) | 2 | AIC |
| M4: Target-level action learning | RW (action) | 2 | AIC |
| M5: Valenced reward + group-level action (WINNING) | Hybrid RW | 4 | AIC |
| M6: Valenced reward + target-level action | Hybrid RW | 4 | AIC |

**Comparison metric:** AIC (Akaike Information Criterion), Akaike weights

**Fitting method:** individual-level-fit (Nelder-Mead optimization with 50 random starting points per participant)

**Fitted data:** choice behavior (test phase choices)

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

**Method:** behavioral / online (lab-based for Study 1)

**Population:** undergraduates

**Sample size:** N = 290 (from 336 recruited; 156 women, 64 men, 1 other, 69 unreported; M_age = 19.42, SD = 1.26; NYU undergraduates)

**Publication type:** peer-reviewed journal

**Preregistered:** Yes (Study 1: aspredicted.org/blind.php?x=6zi6fz)

**Role of modeling:** mediator / correlate (A hybrid reward+action-learning model best fit choices, and the action-learning (value-shaping) parameter captured the demonstrator's choice influence that drove observers' acquired group bias and misperceived target reward rates; the competence manipulation moderated how strongly demonstrator bias mapped onto observer bias, reproduced by model simulations.)

**Code / repository:** [https://osf.io/en92m/](https://osf.io/en92m/)

**Limitations (from the paper):**

- reliance on experimental tasks that, while permitting rigorous tests of our behavioral and computational hypotheses, presented only a minimal form of social interaction to observers"
- authors note findings are consistent with more ecologically valid designs

**Future directions (from the paper):**

None recorded.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: partly; target: partly; context: partly |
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

Study ID `a89810dc3e613b00c_s1` · [Open this study on the review website](../index.html#paper/schultner2024g)
