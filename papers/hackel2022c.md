# Hackel et al. (2022), Study 3 of 4

**Context-dependent learning in social interaction: Trait impressions support flexible social choices**

Hackel, L. M., Mende-Siedlecki, P., Loken, S., & Amodio, D. M. (2022). Context-dependent learning in social interaction: Trait impressions support flexible social choices. *Journal of Personality and Social Psychology: Attitudes and Social Cognition, 123*(4), 655–675. https://doi.org/10.1037/pspa0000296

2022 · peer-reviewed journal · [DOI: 10.1037/pspa0000296](https://doi.org/10.1037/pspa0000296) · [code/repository](https://osf.io/496rn/)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 3

Studies in this paper: [Study 1](hackel2022a.md) · [Study 2](hackel2022b.md) · Study 3 · [Study 4](hackel2022d.md)

Tags: code available, behavioral, Healthy adults, Psychology

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Trait impressions generalize in a graded way, extending to novel ability domains according to their similarity to the domain in which the trait was seen, while learned reward value does not transfer at all. Trait learning yields a structured representation that supports inference beyond direct experience, which simple value learning does not.

**Research question (LLM generated):** Whether impressions of another person's competence formed in one domain transfer to domains never observed, in proportion to how similar those domains are.

**Study focus (LLM generated):** Generalization of learned trait impressions to novel contexts (cross-context transfer of competence knowledge)

**Task description:** Learning phase was identical to Study 1 (168 interleaved math/verbal trials with reward and competence feedback), but the 192-trial test phase comprised 24 trials in each of eight contexts: the original math and verbal contexts plus six novel ability domains (history, arts, science, pattern recognition, sports, logic) whose similarity to math and verbal ability had been established in an independent 30-participant pretest. No feedback was given in the test phase.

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

- Prediction: Predicting how well each player would perform in a novel domain (history, arts, science, pattern recognition, sports, logic) that was never experienced with feedback.
- Inference: Inferring players' math and verbal competence from proportional feedback and extrapolating those trait inferences to conceptually similar untrained abilities.
- Evaluation: Valuing the two offered players in a novel context by weighting learned math and verbal competence by the rated similarity of that context to math and to verbal ability.
- Action / policy: Choosing which player to hire on each of the eight context types in the feedback-free test phase.

**Partner type:** artificial (Same four scripted avatars presented as previous Player A participants.)

**Setting:** lab

**Stimuli:** Avatars (gender/race held constant), GRE context labels (math/verbal), point feedback (earned/out of)

**Keywords:** social cognition, learning, reward, context, generalization

### Main results and effect sizes

- Test-phase choice tracked competence in the ability relevant to the current context (b = 1.42, SE = .10, chi-sq = 206.51) more than the irrelevant ability (b = .55, SE = .09, chi-sq = 40.38)
- No effect of reward feedback in the verbal context (b = -.02, SE = .13, chi-sq = .02, p = .89), the math context (b = .02, SE = .11, chi-sq = .02, p = .88), or overall (b = -.05, SE = .08, chi-sq = .53, p = .47)
- Generalization to six novel ability domains: choices tracked learned verbal competence (b = .62, SE = .09, z = 6.74) and math competence (b = .83, SE = .12, z = 6.95), graded by each novel context's pretested similarity to math (b = .37, SE = .08, z = 4.37) and to verbal ability (b = .10, SE = .03, z = 2.96)
- Learned reward value did not generalize to novel contexts (math b = -.01, SE = .03, z = -.36, p = .72; verbal b = -.01, SE = .05, z = -.24, p = .81)
- Context similarity was established in an independent 30-participant pretest

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (ostensible prior players) [social] |
| Source content | outcome (competence proportion + absolute reward points as feedback) [social] |
| Target type | other (ostensible prior players) [social] |
| Target content | state (mental state; trait-level competence) + outcome (reward value) [social] |

## Algorithmic level

**Winning model:** Same hierarchical RL learning model for the learning phase; test-phase generalization analyzed with a mixed-effects logistic regression including point pools, math and verbal competence, context-similarity regressors and their interactions (random slopes iteratively pruned to convergence). Trait competence transferred as a function of context similarity; reward values did not.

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

**Sample size:** N = 51 (22 male, 29 female; mean age 19.86, SD 1.50; NYU undergraduates). Separate stimulus pretest: 30 MTurk raters (not a study).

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

Study ID `ae6fbb37f4487ff87_s3` · [Open this study on the review website](../index.html#paper/hackel2022c)
