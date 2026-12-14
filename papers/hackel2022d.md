# Hackel et al. (2022), Study 4 of 4

**Context-dependent learning in social interaction: Trait impressions support flexible social choices**

Hackel, L. M., Mende-Siedlecki, P., Loken, S., & Amodio, D. M. (2022). Context-dependent learning in social interaction: Trait impressions support flexible social choices. *Journal of Personality and Social Psychology: Attitudes and Social Cognition, 123*(4), 655–675. https://doi.org/10.1037/pspa0000296

2022 · peer-reviewed journal · [DOI: 10.1037/pspa0000296](https://doi.org/10.1037/pspa0000296) · [code/repository](https://osf.io/496rn/)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 3

Studies in this paper: [Study 1](hackel2022a.md) · [Study 2](hackel2022b.md) · [Study 3](hackel2022c.md) · Study 4

Tags: code available, behavioral, Healthy adults, Psychology

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** The trait advantage held under blocked experience and carried over into stated preferences about whom to approach for emotional support and problem solving, with only a weak reward effect emerging. Impressions built during a learning task transfer to social choices well outside it.

**Research question (LLM generated):** Whether context-dependent trait learning holds when the two contexts are experienced in separate blocks, and whether it shapes whom people would turn to for support.

**Study focus (LLM generated):** Trait versus reward learning when context experience is blocked/consistent, and generalization to social-support preferences

**Task description:** Participants learned about the same four players in a BLOCKED design (84 trials in one context, split into two blocks, followed by 84 trials in the other; order counterbalanced) with reward and competence feedback, then completed the test phase including novel contexts. Afterwards they rated how much they would turn to each player for emotional support, social problem-solving and analytic advice.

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

**Topic (LLM generated):** Mentalizing and social inference; Social exchange; Affective, moral and prosocial learning; Trait and impression learning; Competence and reliability as attributes; Partner choice; Social affiliation and relational value

**Agent goal:**

- Prediction: Predicting each player's competence and point yield in the currently blocked context, and predicting who would be helpful in hypothetical empathy, social problem-solving and analytic-advice scenarios.
- Inference: Inferring each player's math and verbal competence from proportional feedback when the two contexts are experienced in separate blocks.
- Evaluation: Weighting relevant versus irrelevant competence and reward value when choosing a partner, and rating how much one would turn to each player for emotional support versus analytic advice.
- Action / policy: Choosing which player to hire on each test-phase trial across the original and novel contexts.

**Partner type:** artificial (Same four scripted avatars presented as previous Player A participants.)

**Setting:** lab

**Stimuli:** Avatars (gender/race held constant), GRE context labels (math/verbal), point feedback (earned/out of)

**Keywords:** social cognition, learning, reward, context, generalization

### Main results and effect sizes

- With blocked rather than interleaved context experience, test-phase choice still tracked competence in the relevant context (b = .95, SE = .10, z = 9.27) and, less strongly, in the irrelevant context (b = .33, SE = .08, z = 4.00)
- Unlike Studies 1-3 a weak reward effect emerged in the relevant context (b = .14, SE = .05) while remaining absent in the irrelevant context (b = .06, SE = .04, z = 1.46, p = .15)
- Learning phase: reward reinforced choice to a small degree in both the relevant (b = .12, SE = .04, z = 2.75, p = .006) and, marginally, the irrelevant context (b = .16, SE = .08, z = 1.93, p = .05), without evidence of context specificity
- Transfer to social preferences: willingness to seek emotional support was predicted by learned verbal ability (b = .40, SE = .08, chi-sq = 27.82) but not math ability (b = -.02, SE = .08); social problem-solving likewise by verbal ability (b = .51, SE = .09, chi-sq = 34.75) and more weakly by math ability (b = .20)
- Analytic advice was predicted more strongly by math ability (chi-sq = 53.98) than verbal ability (b = .52)

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (ostensible prior players) [social] |
| Source content | outcome (competence proportion + absolute reward points as feedback) [social] |
| Target type | other (ostensible prior players) [social] |
| Target content | state (mental state; trait-level competence) + outcome (reward value) [social] |

## Algorithmic level

**Winning model:** Same hierarchical RL model (alpha; four context-specific choice weights). Trait effects replicated (relevant competence b = .95 vs irrelevant b = .33 in the test phase); unlike Studies 1-3 a weak relevant-context reward effect emerged (b = .14, SE .05).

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

**Sample size:** N = 85 (62 female, 23 male; mean age 19.56, SD 2.05; NYU undergraduates); larger sample recruited for 80% power on individual-difference correlations (r = .3)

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
| Computational | source: social; target: partly; context: partly |
| Algorithmic | parametric; source+target |
| Neural | no imaging |

## Fields flagged low or medium confidence

- alpha parameter value: LOW (not reported in main text; supplement not accessible)
- model_mb_mf: MEDIUM (classified as MF based on incremental PE updating, but authors discuss trait learning as potentially model-based)
- All supplementary tables (S1-S10): cannot verify

---

Study ID `ae6fbb37f4487ff87_s4` · [Open this study on the review website](../index.html#paper/hackel2022d)
