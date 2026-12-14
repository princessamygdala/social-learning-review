# Oguchi et al. (2023)

**Proselfs depend more on model-based than model-free learning in a non-social probabilistic state-transition task**

Oguchi, M., Li, Y., Matsumoto, Y., Kiyonari, T., Yamamoto, K., Sugiura, S., & Sakagami, M. (2023). Proselfs depend more on model-based than model-free learning in a non-social probabilistic state-transition task. *Scientific Reports*, 13, 1419. https://doi.org/10.1038/s41598-023-27609-0

2023 · peer-reviewed journal · [DOI: 10.1038/s41598-023-27609-0](https://doi.org/10.1038/s41598-023-27609-0)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 3

Tags: online, Healthy adults, Psychology

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** A stable social preference is associated with a domain-general difference in learning strategy: more self-interested participants relied more on a model of the task's structure, especially early on when that strategy pays off. This suggests that social orientation is not confined to social settings but is linked to how people learn generally, though the correlational design leaves the direction of that link open.

**Research question (LLM generated):** Whether people who are more self-interested in their social preferences differ in how much they rely on planning rather than habit in a nonsocial learning task.

**Study focus (LLM generated):** Social value orientation and model-based/model-free reinforcement learning; relationship between individual differences in social preferences (proself vs. prosocial) and domain-general learning mechanisms

**Task description:** Participants performed a sequential two-choice Markov decision task (200 trials) with a two-layer tree structure where first- and second-stage choices led probabilistically (70%/30%) to outcome states associated with monetary rewards (0, 10, or 25 yen). Social value orientation was measured separately using the SVO Slider Measure.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Self; reward outcomes in non-social state-transition task |
| Target (learns about) | World; state-action values and transition probabilities in a Markov decision task |
| f, model | hybrid model-based and model-free |
| θ, parameters | α (model-free learning rate), η (model-based learning rate), β (inverse temperature), w (model-based weight) |
| θ, social parameter | w |
| Y, fit to | choice behavior |

## Computational level

**Players:** Single agent (participant), no social partner in task; SVO measured via separate allocation task with anonymous other

**Agent constellation:** Individual (Same paper/file as ac6e6ff32b9164bef (duplicate manifest entry, verified identical source text 'Proselfs depend more on model-based than model-free learning in a non-social probabilistic state-transition task'). Purely non-social two-choice Markov decision task; SVO measured separately via a non-interactive slider task with a hypothetical anonymous partner, no live agent involved.)

**Topic (LLM generated):** Learning strategies, modalities and selection; Motivation and social value orientation; Strategy arbitration and selection

**Agent goal:**

- Prediction: Predicting which second-stage state and which outcome state a first- or second-stage choice will lead to under 70%/30% common/rare transitions.
- Action / policy: Selecting left or right at each of the two stages to maximize monetary reward.
- Rule acquisition: Acquiring the two-layer tree transition structure of the task, which is what allows the model-based component to reach the high-value branch early in the session.

**Partner type:** none (No partner in the learning task; SVO was measured separately by allocation choices concerning an unspecified anonymous other.)

**Setting:** online

**Stimuli:** Geometric figures (abstract), monetary outcomes (0/10/25 yen)

### Main results and effect sizes

- Proself group showed greater model-based dependence (weight w) than prosocial group, especially in the early phase of the session (Block 1: z = 2.19, p = 0.037, Wilcoxon rank-sum test)
- Main effect of social preference on weight w (F[1,82] = 8.96, p = 0.0037)
- Interaction between social preference and block for w in first 80 trials (F[1,79] = 7.37, p = 0.008)
- Proself group earned greater reward in early trials (significant at trials #11, #12, #73)
- Proself group distinguished common vs. rare transitions from Block 1; prosocial group only from Block 3 onward
- GLME: marginal effect of SVO on w (estimate = -5.23 x 10^-3, t = -1.78, p = 0.075)
- Simulation: model-based learner learned state-action values faster than model-free (slope comparison: z = 17.02, p = 6.45 x 10^-65)

**Effect sizes:**

- Weight w: ANOVA main effect of social preference F[1,82] = 8.96, p = 0.0037
- Weight w interaction (first 80 trials): F[1,79] = 7.37, p = 0.008
- Block 1 w comparison: z = 2.19, p = 0.037
- Simulation slope comparison: z = 17.02, p = 6.45 x 10^-65
- (Note: No Cohen's d, r, or other standardized effect sizes reported)

### Source and target

| Role | Coded value |
|---|---|
| Source type | self [non-social] |
| Source content | outcome (monetary reward from state transitions) [non-social] |
| Target type | world (state-transition structure and reward contingencies) [non-social] |
| Target content | state (state-action values / transition probabilities) [non-social] |

## Algorithmic level

**Winning model:** HYBRID (SARSA + FORWARD; 4 params: α [MF learning rate], η [MB learning rate], β [inverse temperature], w [MB/MF weight])

**Family:** hybrid model-based and model-free

**Family, as the paper names it (from the paper):** Hybrid MB/MF

**Class:** Prediction error learning (reward prediction error + state prediction error, combined via weighted hybrid)

**MB / MF / Bayesian:** MB/MF hybrid

**Learning algorithm class (LLM generated):** hybrid RL (model-free + model-based)

**Parameters** ([S] marks a social parameter):

- α (model-free learning rate): controls update strength of SARSA learner. Proself: 0.34 +/- 0.04; Prosocial: 0.33 +/- 0.04 (200-trial fit)
- η (model-based learning rate): controls update strength of transition probability estimates in FORWARD learner. Proself: 0.49 +/- 0.03; Prosocial: 0.48 +/- 0.03
- β (inverse temperature): controls action selection stochasticity via softmax. Proself: 5.21 +/- 0.48; Prosocial: 4.58 +/- 0.55
- w [S] (weight): mixing parameter for MB vs. MF (1 = pure MB, 0 = pure MF). Proself: 0.49 +/- 0.05; Prosocial: 0.40 +/- 0.06
- γ (discount factor): fixed at 1

**Update rule (LLM generated):**

```text
SARSA: Q_SARSA(s, a) ← Q_SARSA(s, a) + α δ_RPE, δ_RPE = r(s′) + γ · Q_SARSA(s′, a′) − Q_SARSA(s, a); FORWARD: T(s, a, s′) ← T(s, a, s′) + η δ_SPE, δ_SPE = 1 − T(s, a, s′), T(s, a, s″) ← (1−η) T(s, a, s″), Q_FWD(s, a) = Σ_{s′} T(s, a, s′) · [E[r(s′)] + max_{a′} Q_FWD(s′, a′)]; HYBRID: Q_HYB(s, a) = w · Q_FWD(s, a) + (1−w) · Q_SARSA(s, a); P(s, a) = exp(β·Q(s, a)) / Σ_{a′} exp(β·Q(s, a′)) (Methods, 'SARSA learner', 'FORWARD learner', 'HYBRID learner', 'Action selection', pp. 12–13)
```

**Social term (LLM generated):**

```text
No social term: the task is non-social (probabilistic state-transition task); social value orientation (proself vs prosocial) is a between-group trait compared on the fitted parameters, chiefly w (Results, 'Model analysis', p. 6)
```

**Social parameter(s):** w (weight) -- the MB/MF mixing parameter. Higher w indicates greater model-based dependence. Proselfs had significantly higher w than prosocials in early learning blocks, linking social value orientation to the balance of learning systems.

**Social parameter, fitted value:** w = 0.49

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| SARSA (model-free) | SARSA/TD learning | 2 | BIC |
| FORWARD (model-based) | Model-based RL (forward planning) | 2 | BIC |
| HYBRID (SARSA + FORWARD) | Hybrid MB/MF RL | 4 | BIC |

**Comparison metric:** BIC (Bayesian Information Criterion)

**Fitting method:** individual-level-fit (MAP estimation per participant per 40-trial block); also validated with fixed-effects analysis (group-level)

**Fitted data:** choice behavior

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | Yes |
| 3. Simulate, simulate, simulate | Partial |
| 4. Fit the parameters | Yes |
| 5. Check parameter recovery | No |
| 6. Check model recovery | No |
| 7. Fit real data and compare models | Yes |
| 8. Validate the winning model | Partial |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | Yes |

## Implementation level

**fMRI model type:** none

**Analysis type:** N/A

**Contrasts:**

- N/A (no neuroimaging)

**Key regions:** N/A (no neuroimaging)

### Peak coordinates (MNI)

N/A (no neuroimaging)

## Study methodology, limitations and future directions

**Study design:** observational

**Field of study:** Psychology

**Method:** behavioral / online

**Population:** healthy adults (18–36)

**Sample size:** N = 183 (1 excluded from 184 for missing data); proself group n = 46 (SVO < 7.82 degrees), prosocial group n = 35 (SVO > 37.48 degrees); ages 18-36 (M = 21.20, SD = 1.67); 92 females, 1 no-answer

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Role of modeling:** outcome / biomarker (Model-based weight w was compared between pre-existing social value orientation groups; proselfs had larger w (more model-based) than prosocials in the early phase of the session.)

**Code / repository:** not reported

**Limitations (from the paper):**

- Online experiment may introduce systematic RT errors up to 30 ms depending on OS and browser
- no control over participant experimental environment
- cannot definitively establish causal relationship between MB/MF learning dependence and SVO
- study conducted with university students in one country, environmental heterogeneity not examined or controlled for
- possible that proselfs were more strongly motivated by monetary rewards than prosocials
- model-free strategies could potentially masquerade as model-based with extensive training

**Future directions (from the paper):**

- Besides the view that arbitration is performed by mixing the two strategies, another view exists: arbitration performed by switching between them
- it will be a matter of future work to determine which one is the appropriate view.
- We used a nonsocial decision-making task... It is important to ask whether the findings here can be extended to social decision-making.
- Our study was conducted with university students in one country and did not examine or control for environmental heterogeneity
- future intercultural studies will be needed in this regard.
- This study examined the correspondence between individual differences in model-based/model-free dependence and social preferences, and thus no definitive claims can be made regarding the causal relationship between the two.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: none; context: partly |
| Algorithmic | parametric; source+target |
| Neural | no imaging |

## Fields flagged low or medium confidence

- effect_size: LOW -- no standardized effect sizes reported; only F-statistics, z-values, and p-values available
- social_param: MEDIUM -- w is not inherently a "social" parameter; it becomes socially relevant only through between-group comparison by SVO
- eligibility_flag: HIGH -- the task is non-social; this is a clear flag

## Task figure

![Task figure](../task_figures/ac75a46c48f334d60.jpg)

Automatically extracted from the paper PDF: the largest image on the page carrying the Figure 1 caption. Occasionally this is the wrong panel.

---

Study ID `ac75a46c48f334d60_s1` · [Open this study on the review website](../index.html#paper/oguchi2023a)
