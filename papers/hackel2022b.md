# Hackel et al. (2022), Study 2 of 4

**Context-dependent learning in social interaction: Trait impressions support flexible social choices**

Hackel, L. M., Mende-Siedlecki, P., Loken, S., & Amodio, D. M. (2022). Context-dependent learning in social interaction: Trait impressions support flexible social choices. *Journal of Personality and Social Psychology: Attitudes and Social Cognition, 123*(4), 655–675. https://doi.org/10.1037/pspa0000296

2022 · peer-reviewed journal · [DOI: 10.1037/pspa0000296](https://doi.org/10.1037/pspa0000296) · [code/repository](https://osf.io/496rn/)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 3

Studies in this paper: [Study 1](hackel2022a.md) · Study 2 · [Study 3](hackel2022c.md) · [Study 4](hackel2022d.md)

Tags: code available, behavioral, Healthy adults, Psychology

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Providing a rationale for context-varying payoffs did not make reward learning context-dependent in the way trait learning was. The asymmetry between traits and rewards is therefore not simply a matter of participants lacking a reason to segment reward information by context.

**Research question (LLM generated):** Whether reward learning about partners becomes context-sensitive when participants are given an explicit reason why rewards vary by context.

**Study focus (LLM generated):** Context-dependent trait versus reward learning, with instructions that explicitly rationalize context-varying rewards

**Task description:** Procedure identical to Study 1 (168 interleaved math/verbal learning trials with reward and competence feedback, 192 test-phase trials without feedback), except that instructions explained that each player's point pools were set by a 'good' or 'bad' slot machine assigned separately per context, giving an explicit rationale for context-specific rewards. Post-task ratings additionally probed context-specific 'wealth', overall 'luck' and generosity impressions.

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

**Agent constellation:** Group

**Topic (LLM generated):** Mentalizing and social inference; Social exchange; Trait and impression learning; Competence and reliability as attributes; Partner choice

**Agent goal:**

- Prediction: Predicting the proportion of the available point pool each player will earn, and the size of the point pool assigned to that player, in the cued context.
- Inference: Inferring each player's math and verbal competence, and (newly tested here) whether reward feedback supports a corresponding inference of context-specific 'wealth' or global 'luck'.
- Evaluation: Weighting relevant versus irrelevant competence and reward values of the two offered players when deciding whom to hire.
- Action / policy: Choosing which of the two displayed players to hire on each math or verbal trial.

**Partner type:** artificial (Same four scripted avatars presented as previous Player A participants; feedback generated from fixed averages plus noise.)

**Setting:** lab

**Stimuli:** Avatars (gender/race held constant), GRE context labels (math/verbal), point feedback (earned/out of)

**Keywords:** social cognition, learning, reward, context, generalization

### Main results and effect sizes

- Learning: main effect of competence (b = .47, SE = .04, z = 10.83); competence x context interaction (b = .21, SE = .05, z = 4.22); competence reinforced choice in the same context (b = .68, SE = .07, z = 10.16) and more weakly in the other context (b = .26, SE = .07)
- No reward effect on learning (b = .05, SE = .04, z = 1.24, p = .22) and no reward x context interaction (z = -.42, p = .67), despite instructions explicitly attributing point pools to a per-context 'good' or 'bad' slot machine
- Computational model: competence weighted more in the relevant context (beta = 1.57, SE = .12, z = 13.04) than the irrelevant one (beta = .73, SE = .08, z = 9.36); reward carried no weight in the relevant context (beta = .11, SE = .07, z = 1.57, p = .12) and a small weight in the irrelevant one (beta = .29, SE = .09), which the authors treat cautiously
- Test phase: choice tracked competence in the relevant context (b = 1.58, SE = .14, z = 11.63) and in the irrelevant context (b = .77), with no effect of reward in either (b = .01, z = .15, p = .88; b = .06, z = .68, p = .50)
- Trait ratings tracked displayed competence in the verbal (b = .88, SE = .10, chi-sq = 84.59) and math (b = .91, SE = .07, chi-sq = 149.86) contexts

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (ostensible prior players) [social] |
| Source content | outcome (competence proportion + absolute reward points as feedback) [social] |
| Target type | other (ostensible prior players) [social] |
| Target content | state (mental state; trait-level competence) + outcome (reward value) [social] |

## Algorithmic level

**Winning model:** Same hierarchical RL model (alpha; four choice weights). Competence same-context beta = 1.57 (SE .12) vs different-context beta = 0.73 (SE .08); a small different-context reward effect (beta = .29) the authors themselves treat cautiously.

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

**Field of study:** Psychology

**Method:** behavioral

**Population:** undergraduates

**Sample size:** N = 50 (33 female, 17 male; mean age 19.14, SD 1.70; University of Delaware undergraduates, course credit)

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported (no mention of preregistration in the paper)

**Code / repository:** [https://osf.io/496rn/](https://osf.io/496rn/)

**Limitations (from the paper):**

- Authors acknowledge: reward learning may be impeded by rapid context alternations (Studies 1-3)
- existing accounts of model-based learning are silent on how trait knowledge may be used or generalized in a context-dependent manner
- task uses economically framed feedback rather than naturalistic social interaction
- the learning mechanisms studied are domain-general rather than unique to social interaction
- global trait impressions (halo effects) may reflect lay beliefs about trait correlations rather than true generalization

**Future directions (from the paper):**

None recorded.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: partly; context: none |
| Algorithmic | parametric; source+target |
| Neural | no imaging |

## Fields flagged low or medium confidence

- alpha parameter value: LOW (not reported in main text; supplement not accessible)
- model_mb_mf: MEDIUM (classified as MF based on incremental PE updating, but authors discuss trait learning as potentially model-based)
- All supplementary tables (S1-S10): cannot verify

---

Study ID `ae6fbb37f4487ff87_s2` · [Open this study on the review website](../index.html#paper/hackel2022b)
