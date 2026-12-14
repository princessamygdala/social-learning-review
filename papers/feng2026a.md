# Feng et al. (2026), Study 1 of 3

**Interactive representations of power and status signals in learning social hierarchies**

Feng, C., Liu, F., Yang, B., Derrington, E., Luo, Y., Qu, C., & Dreher, J.-C. (2026). Interactive representations of power and status signals in learning social hierarchies. Proceedings of the National Academy of Sciences of the United States of America, 123(35), e2532908123. https://doi.org/10.1073/pnas.2532908123

2026 · peer-reviewed journal article · [DOI: 10.1073/pnas.2532908123](https://doi.org/10.1073/pnas.2532908123)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 6

Studies in this paper: Study 1 · [Study 2](feng2026b.md) · [Study 3](feng2026c.md)

Tags: behavioral, Healthy adults, Neuroscience

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Study focus (LLM generated):** Social hierarchy learning: how people acquire knowledge about others' status (prestige earned through contribution to collective earnings) and power (unilateral control over reward allocation), and whether the two dimensions are learned as separable, unitary, or interacting representations

**Task description:** Participants were told they formed a five-member team with four same-gender partners and, over repeated trials, chose between two partners: on status trials ('Please vote') they picked the partner to serve as the team's current earner, and feedback revealed whether that partner's prior time-estimation performance earned the team 20 or 5 monetary units. On power trials ('Please guess') they picked which of two partners controlled how the earned payoff was allocated, and feedback revealed whether that partner held allocation power.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Other (partners); trial-by-trial feedback about each partner's contribution to team earnings (status) and about who controlled allocation (power) |
| Target (learns about) | Other (partners); their relative status and relative power |
| f, model | Rescorla-Wagner or delta rule |
| θ, social parameter | tau_p->s, tau_s->p |
| Y, fit to | Choice behavior (binary partner choices on status and power trials) |

## Computational level

**Players:** Single agent (participant) learning about multiple targets (four partners, crossed high/low status x high/low power); pairwise comparisons on each trial

**Agent constellation:** Social structure-hierarchy

**Topic (LLM generated):** Groups, identity and social structure; Mentalizing and social inference; Social hierarchy and status; Competence and reliability as attributes; Trait and impression learning

**Agent goal:**

- Inference: Inferring each of the four partners' latent standing on two orthogonal hierarchy dimensions: status (whether their prior time-estimation performance earned the team 20 or 5 units) and power (whether they hold unilateral control over allocation of the team payoff).
- Evaluation: Maintaining trial-by-trial status and power value estimates for each partner, which are also expressed in post-learning ratings of status, power, likability, friendliness and trustworthiness.
- Action / policy: Selecting, on each pairwise trial, which partner to vote in as the team's earner or to nominate as the power-holder; the winning interactive choice model (M6) places the cross-dimensional interaction (tau_p->s, tau_s->p) at the level of the choice policy rather than at learning or updating.

**Partner type:** artificial (Participants were told they formed a five-member team with four same-gender partners identified by face photographs, but status and power were experimentally crossed and the feedback sequence was preset by the design, so the partners were scripted rather than real interaction partners. The main text does not state this in so many words; the SI Appendix, which would, is not available in the local papers folder.)

**Setting:** lab

**Stimuli:** Face photographs of four same-gender partners (cartoon avatars shown in the figure for illustration only), verbal cues ('Please vote' / 'Please guess'), and binary performance/power feedback with monetary amounts (20 vs 5 units)

### Main results and effect sizes

- Status trials: participants voted more often for high-status than low-status partners (OR = 3.85, 95% CI [3.59, 4.13])
- Status trials: partners' power also biased the vote (OR = 1.26, 95% CI [1.19, 1.34]), although power was irrelevant to that decision
- Power trials: participants identified high-power partners as the allocator more often (OR = 1.71, 95% CI [1.62, 1.81])
- Power trials: partners' status also biased the judgment (OR = 1.56, 95% CI [1.48, 1.65])
- Cross-dimensional choice weight tau_p->s was greater than zero (t(40) = 2.68, 95% CI [0.20, 1.41], Cohen's d = 0.419)
- Cross-dimensional choice weight tau_s->p was greater than zero (t(40) = 6.59, 95% CI [0.87, 1.64], Cohen's d = 1.03)
- The interactive choice model M6 outperformed the independent, united and other interactive models on LOOIC and WAIC weights

**Effect sizes:**

- OR = 3.85 [3.59, 4.13] (status on status trials); OR = 1.26 [1.19, 1.34] (power on status trials); OR = 1.71 [1.62, 1.81] (power on power trials); OR = 1.56 [1.48, 1.65] (status on power trials); Cohen's d = 0.419 (tau_p->s); Cohen's d = 1.03 (tau_s->p)

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (four team partners) [social] |
| Source content | outcome (status trials: feedback on the chosen partner's time-estimation performance and the resulting team payoff, 20 vs 5 monetary units) and state (power trials: feedback revealing whether the chosen partner held allocation power) [social] |
| Target type | other (each of the four partners) [social] |
| Target content | state (the partner's standing on two hierarchy dimensions, status and power) [social] |

## Algorithmic level

**Winning model:** M6, interactive choice model: separate reinforcement-learning value estimates for status and power, with each trial's choice driven by the task-relevant value plus a weighted contribution of the task-irrelevant value (weights tau_p->s and tau_s->p)

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Rescorla-Wagner reinforcement learning (value updating by prediction error) with an additive cross-dimensional term in the choice rule

**Class:** Prediction error learning with multidimensional value integration at the choice/policy stage

**MB / MF / Bayesian:** MF (model-free reinforcement learning with separate value estimates per hierarchy dimension); fitted in a hierarchical Bayesian framework. Exact equations are stated to be in the SI Appendix Methods, which is not held locally, so the algebraic form could not be verified.

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- Reported in the main text: tau_p->s (weight of power value on choices in status trials) and tau_s->p (weight of status value on choices in power trials). Learning rates and inverse-temperature parameters are implied by the reinforcement-learning family but are not named or given numerically in the main text; the full parameter list and fitted means are stated to be in SI Appendix Table S4, which is not held locally. Greek letters written as words: tau.

**Social parameter(s):** tau_p->s and tau_s->p: cross-dimensional social-influence weights quantifying how much the value estimate on the hierarchy dimension that is irrelevant to the current decision biases choice on the relevant dimension. Both were greater than zero pooled across experiments (tau_p->s: t(98) = 6.59, Cohen's d = 0.663; tau_s->p: t(98) = 6.28, Cohen's d = 0.631). The status and power value estimates themselves are also social quantities.

**Social parameter, fitted value:** tau_p->s, tau_s->p

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| M1 random choice | null/baseline (no learning) | not reported in main text | LOOIC and WAIC weights |
| M2 united learning (one value representation shared by both hierarchy dimensions) | Rescorla-Wagner reinforcement learning | not reported in main text | LOOIC and WAIC weights |
| M3 independent learning (separate status and power values) | Rescorla-Wagner reinforcement learning | not reported in main text | LOOIC and WAIC weights |
| M4 interactive learning (feedback on one dimension updates both values) | Rescorla-Wagner reinforcement learning | not reported in main text | LOOIC and WAIC weights |
| M5 interactive updating (update magnitude on one dimension modulated by the current value of the other) | Rescorla-Wagner reinforcement learning | not reported in main text | LOOIC and WAIC weights |
| M6 interactive choice (separate status and power values, both integrated at choice) - WINNER | Rescorla-Wagner reinforcement learning with cross-dimensional choice weights | not reported in main text | LOOIC and WAIC weights |

**Comparison metric:** Leave-one-out information criterion (LOOIC) and widely applicable information criterion (WAIC), compared via model weights (SI Appendix Fig. S13 and Table S2)

**Fitting method:** Individual-level fit within a group/hierarchical Bayesian scheme (inferred from the use of LOOIC and WAIC weights and of participant-specific parameters as second-level fMRI covariates; the estimation algorithm is not described in the main text and the SI Appendix Methods is not held locally)

**Fitted data:** Choice behavior (binary partner choices on status and power trials)

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | Yes |
| 3. Simulate, simulate, simulate | No |
| 4. Fit the parameters | Yes |
| 5. Check parameter recovery | Yes |
| 6. Check model recovery | No |
| 7. Fit real data and compare models | Yes |
| 8. Validate the winning model | Yes |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | Yes |

## Implementation level

**fMRI model type:** none (behavioral experiment, no neuroimaging)

**Analysis type:** N/A

**Contrasts:**

- N/A (no neuroimaging in this experiment)

**Key regions:** N/A (no neuroimaging in this experiment)

### Peak coordinates (MNI)

N/A (no neuroimaging)

## Study methodology, limitations and future directions

**Field of study:** Neuroscience

**Method:** Behavioral (in-lab)

**Population:** Healthy young adults (Chinese university students) (Young adults; mean age 19.44 years, SD 1.84 (exact range not reported))

**Sample size:** N = 41 (15 male, 26 female); mean age 19.44 years, SD 1.84 (Experiment 1)

**Publication type:** peer-reviewed journal article

**Preregistered:** Not reported (no preregistration statement appears in the main text; the SI Appendix was not available to check)

**Code / repository:** not reported

**Limitations (from the paper):**

- The current operational definitions capture specific aspects of hierarchical structure that are commonly used in laboratory paradigms to induce rank differences under controlled conditions, so the findings should be interpreted within these operational boundaries
- the study did not examine whether neural representations of status and power acquired during learning are re-engaged during the advice-taking phase, or whether such reinstatement contributes to behavioral biases
- interpretations of the retrosplenial cortex result remain tentative given that part of the evidence is based on individual-difference analyses with model-derived parameters in a relatively modest fMRI sample, so they should be considered preliminary
- all three experiments included a greater proportion of female than male participants, and future studies using more balanced samples will be important
- the engagement of mPFC/PCC and amygdala should not be interpreted as fixed mappings onto specific psychological constructs or selective representations of status and power
- advice-taking effects were modest

**Future directions (from the paper):**

None recorded.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: social; context: social |
| Algorithmic | parametric; source+target |
| Neural | no imaging |

## Fields flagged low or medium confidence

- model_params: MEDIUM-to-LOW. Only tau_p->s and tau_s->p are named in the main text; learning rates and choice temperatures are inferred from the model family, and no fitted means are available because SI Appendix Table S4 is not held.
- all_models_tested: MEDIUM. Model names and verbal descriptions are from the main text; n_params and per-model fit values are not reported there.
- how_model_fit: MEDIUM. Hierarchical/individual Bayesian estimation is inferred from the use of LOOIC and WAIC weights and from participant-specific parameters entering second-level fMRI analyses; the main text never states the fitting method.
- model_mb_mf: MEDIUM. Classified as model-free from the verbal description of value updating; no equations were available.
- preregistered: MEDIUM. No preregistration statement in the main text; the SI Appendix could not be checked.
- wc_rule5: MEDIUM. Parameter recovery is asserted in the main text with a pointer to SI Appendix Table S3 (learning task) and Table S7 (influence task); the tables themselves were not available to verify.

---

Study ID `d556629d2278b3f4a_s1` · [Open this study on the review website](../index.html#paper/feng2026a)
