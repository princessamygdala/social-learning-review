# Hackel et al. (2022), Study 1 of 4

**Context-dependent learning in social interaction: Trait impressions support flexible social choices**

Hackel, L. M., Mende-Siedlecki, P., Loken, S., & Amodio, D. M. (2022). Context-dependent learning in social interaction: Trait impressions support flexible social choices. *Journal of Personality and Social Psychology: Attitudes and Social Cognition, 123*(4), 655–675. https://doi.org/10.1037/pspa0000296

2022 · peer-reviewed journal · [DOI: 10.1037/pspa0000296](https://doi.org/10.1037/pspa0000296) · [code/repository](https://osf.io/496rn/)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 3

Studies in this paper: Study 1 · [Study 2](hackel2022b.md) · [Study 3](hackel2022c.md) · [Study 4](hackel2022d.md)

Tags: code available, behavioral, Healthy adults, Psychology

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** When choosing partners, people track domain-specific competence and bind it to the context in which it was displayed, while the rewards those partners happened to deliver carry little weight. Learning about people is organized around inferred traits rather than around accumulated payoff.

**Research question (LLM generated):** Whether people learn about others' traits in a context-sensitive way, and whether that differs from learning how rewarding those others are.

**Study focus (LLM generated):** Context-dependent trait (competence) versus reward learning; trait impressions supporting flexible partner choice

**Task description:** Participants played a hiring game in which, on each trial, a context cue (math or verbal GRE) appeared, two of four avatars representing ostensible previous players were shown, and the participant hired one and saw both the points won and the proportion of the available pool earned (competence) in that context. After 168 interleaved learning trials they completed 192 test-phase trials with point pools displayed and no feedback, then rated each player's verbal ability, math ability and overall intelligence.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | other's performance feedback (competence proportion and reward points) |
| Target (learns about) | other's context-specific trait competence and reward value |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | α, β_Q, relevant, β_Q, irrelevant, β_C, relevant, β_C, irrelevant |
| θ, social parameter | beta_C_relevant and beta_C_irrelevant |
| Y, fit to | choice behavior |

## Computational level

**Players:** Single agent (participant), multi-target (4 ostensible prior players)

**Agent constellation:** Group (The participant simultaneously tracks reward value and trait-competence for 4 ostensible prior players across repeated trials/contexts; the players are pre-programmed and do not respond to the participant, and there is no explicit network or hierarchy structure, so this is a multi-target group-exposure design rather than a single-partner dyad.)

**Topic (LLM generated):** Mentalizing and social inference; Social exchange; Trait and impression learning; Competence and reliability as attributes; Partner choice

**Agent goal:**

- Prediction: Predicting the proportion of the available point pool each player will earn on an upcoming math versus verbal trial, and the number of points that will be delivered.
- Inference: Inferring each player's context-specific trait competence (math ability versus verbal ability) from the proportion of available points earned across repeated interactions.
- Evaluation: Computing the value of each player in the currently cued context, integrating separately learned reward values (QV, QM) and competence values (CV, CM) through separate choice weights in the softmax.
- Action / policy: Selecting which of the two displayed players to hire on the current math or verbal trial.

**Partner type:** artificial (Four avatars presented as previous 'Player A' participants who had answered GRE questions; in fact all feedback was generated from fixed average competence/reward values plus Gaussian noise (SD 0.15 competence, 7.5 reward), so the counterparts were scripted, not real people.)

**Setting:** lab

**Stimuli:** Avatars (gender/race held constant), GRE context labels (math/verbal), point feedback (earned/out of)

**Keywords:** social cognition, learning, reward, context, generalization

### Main results and effect sizes

- Study 1 Learning: Competence feedback reinforced choices globally (b = .45, SE = .04, z = 11.91); Competence x Context interaction (b = .27, SE = .04, z = 7.49); competence within same context (b = .72, SE = .05, z = 13.42); competence in different context (b = .18, SE = .05, z = 3.62); no reward effect (b = .02, SE = .04, z = .65); trait > reward (chi-sq = 68.50)
- Study 1 Computational Model: Competence same context (beta = 1.68, SE = .11, z = 15.00); competence different context (beta = .69, SE = .13, z = 5.28); difference z = 4.88; reward same context (beta = -.08, SE = .10, z = -.83, ns); reward different context (beta = .14, SE = .10, z = 1.40, ns); trait > reward z = 14.63
- Study 1 Test Phase: Relevant competence (b = 1.78, SE = .18, z = 9.83); irrelevant competence (b = .58, SE = .12, z = 4.76); context-dependent > global (chi-sq = 30.38); no reward effects (relevant b = .07, ns; irrelevant b = -.02, ns)
- Study 2 replicates Study 1 pattern
- Study 3: Generalization to novel contexts -- math competence x similarity to math (b = .37, SE = .08, z = 4.37); verbal competence x similarity to verbal (b = .10, SE = .03, z = 2.96); double dissociation (chi-sq = 18.20); no reward generalization
- Study 4 Test Phase: Relevant competence (b = .95, SE = .10, z = 9.27); irrelevant competence (b = .33, SE = .08, z = 4.00); context-dependent > global (chi-sq = 22.70); weak reward effect in relevant context (b = .14, SE = .05, z = 2.51); context-dependence of competence > rewards (chi-sq = 13.82)
- Study 4 Social Preferences: Verbal prioritization differs by scenario type (F(2,168) = 10.42, eta-sq-p = .11); empathy scenario verbal prioritization (d = .43); social problem-solving (d = .29); no reward generalization to social scenarios (F(2,168) = .38, eta-sq-p = .005, ns)

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (ostensible prior players) [social] |
| Source content | outcome (competence proportion + absolute reward points as feedback) [social] |
| Target type | other (ostensible prior players) [social] |
| Target content | state (mental state; trait-level competence) + outcome (reward value) [social] |

## Algorithmic level

**Winning model:** Hierarchically fit RL model with context-specific reward values (QV, QM) and competence values (CV, CM), a single learning rate alpha shared by reward and competence prediction errors, and four separate softmax choice weights (beta_Q, relevant; beta_Q, irrelevant; beta_C, relevant; beta_C, irrelevant). Competence relevant beta = 1.68 (SE .11) vs irrelevant beta = 0.69 (SE .13); reward betas not different from zero.

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Rescorla-Wagner

**Class:** prediction error learning

**MB / MF / Bayesian:** MF

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- alpha: learning rate (shared for reward and competence updating)
- beta_Q_relevant [S context-dependent]: choice weight for reward value in relevant context
- beta_Q_irrelevant [S context-dependent]: choice weight for reward value in irrelevant context
- beta_C_relevant [S context-dependent]: choice weight for competence in relevant context
- beta_C_irrelevant [S context-dependent]: choice weight for competence in irrelevant context  Mean fitted values: Study 1: beta_C_relevant = 1.68, beta_C_irrelevant = .69, beta_Q_relevant = -.08, beta_Q_irrelevant = .14; Study 2: beta_C_relevant = 1.57, beta_C_irrelevant = .73, beta_Q_relevant = .11, beta_Q_irrelevant = .29. Alpha values not reported in main text. Studies 3 and 4 report mixed-effects regression coefficients rather than model choice weights, so no fitted betas are available for those studies from the paper.

**Update rule (LLM generated):**

```text
Q_relevant, t = Q_relevant, t−1 + α δ_R, relevant, t (Eq. 1); C_relevant, t = C_relevant, t−1 + α δ_C, relevant, t (Eq. 2); δ_R, relevant, t = Reward_t − Q_relevant, t−1 (Eq. 3); δ_C, relevant, t = Competence_t − C_relevant, t−1 (Eq. 4) (Study 1, 'Computational Model of Learning', pp. 661–662)
```

**Social term (LLM generated):**

```text
Competence (trait) value track C_relevant, t = C_relevant, t−1 + α δ_C, relevant, t with δ_C, relevant, t = Competence_t − C_relevant, t−1 (Eqs. 2, 4), entering choice through separate weights: p_i, t = exp(β_Q, relevant Q_relevant, i, t + β_Q, irrelevant Q_irrelevant, i, t + β_C, relevant C_relevant, i, t + β_C, irrelevant C_irrelevant, i, t) / Σ_j exp(...) (Eq. 5, p. 662)
```

**Social parameter(s):** beta_C_relevant and beta_C_irrelevant -- choice weights for context-specific trait competence, capturing how much trait impressions (vs. rewards) drive partner choice within and across domains.

**Social parameter, fitted value:** beta_C_relevant and beta_C_irrelevant

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| Hybrid reward-trait RL (context-specific) | Rescorla-Wagner | 5 | Wald tests on parameters |

**Comparison metric:** No formal model comparison (only 1 computational model tested). Parameters tested against zero using Wald tests. Linear contrasts of coefficients used to compare trait vs. reward choice weights.

**Fitting method:** group-level-fit (hierarchical model fitting population distribution from all subjects, analogous to mixed-effects regression; Daw, 2011)

**Fitted data:** choice behavior

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | No |
| 3. Simulate, simulate, simulate | No |
| 4. Fit the parameters | Yes |
| 5. Check parameter recovery | No |
| 6. Check model recovery | No |
| 7. Fit real data and compare models | No |
| 8. Validate the winning model | Partial |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | Yes |

## Implementation level

**fMRI model type:** none

**Analysis type:** N/A (no neuroimaging)

**Key regions:** N/A (purely behavioral studies)

### Peak coordinates (MNI)

N/A

## Study methodology, limitations and future directions

**Study design:** experiment (orthogonal within-subject manipulation of each player's reward value vs trait competence across math and verbal contexts (contexts interleaved or blocked across studies))

**Field of study:** Psychology

**Method:** behavioral (Studies 1-4; all behavioral, no neuroimaging)

**Population:** undergraduates

**Sample size:** N = 50 (10 male, 40 female; mean age 18.94, SD 0.91; NYU undergraduates)

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported (no mention of preregistration in the paper)

**Role of modeling:** characterization (Fitted choice weights indexed how strongly the manipulated reward vs trait feedback in the relevant vs irrelevant context drove hiring choices, characterizing that competence (especially context-relevant) guided choice whereas reward value did not.)

**Code / repository:** [https://osf.io/496rn/](https://osf.io/496rn/)

**Limitations (from the paper):**

- Authors acknowledge: reward learning may be impeded by rapid context alternations (Studies 1-3)
- existing accounts of model-based learning are silent on how trait knowledge may be used or generalized in a context-dependent manner
- task uses economically framed feedback rather than naturalistic social interaction
- the learning mechanisms studied are domain-general rather than unique to social interaction
- global trait impressions (halo effects) may reflect lay beliefs about trait correlations rather than true generalization

**Future directions (from the paper):**

- Future work could test how such lay beliefs about traits influence learning and choice on the basis of those traits.
- The potential interplay of model-based/model-free learning processes and reward- and trait-based impressions remains fertile ground for future work on interaction-based social cognition.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: partly; context: partly |
| Algorithmic | parametric; source+target |
| Neural | no imaging |

## Fields flagged low or medium confidence

- alpha parameter value: LOW (not reported in main text; supplement not accessible)
- model_mb_mf: MEDIUM (classified as MF based on incremental PE updating, but authors discuss trait learning as potentially model-based)
- All supplementary tables (S1-S10): cannot verify

---

Study ID `ae6fbb37f4487ff87_s1` · [Open this study on the review website](../index.html#paper/hackel2022a)
