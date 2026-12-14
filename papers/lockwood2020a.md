# Lockwood et al. (2020)

**Model-free decision making is prioritized when learning to avoid harming others**

Lockwood, P. L., Klein-Flügge, M. C., Abdurahman, A., & Crockett, M. J. (2020). Model-free decision making is prioritized when learning to avoid harming others. *Proceedings of the National Academy of Sciences*, *117*(44), 27719–27730. https://doi.org/10.1073/pnas.2010890117

2020 · peer-reviewed journal · [DOI: 10.1073/pnas.2010890117](https://doi.org/10.1073/pnas.2010890117) · [code/repository](https://osf.io/3stp9/files/)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 5

Tags: Wilson–Collins validated (simulation, parameter and model recovery, posterior predictive checks), code available, fMRI · neural, Healthy adults, Neuroscience

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Learning to avoid hurting someone else leaned more on simple, retrospective model-free updating than learning to avoid one's own pain did, while deliberative model-based learning was comparable across recipients. Moral learning is not simply more effortful or more calculated than self-interested learning, and the reliance on model-free updating for others tracked participants' unwillingness to endorse harm in moral dilemmas, linking the algorithm used to expressed moral attitudes.

**Research question (LLM generated):** Whether people rely on model-free or model-based learning when the outcome to be avoided is harm to another person rather than harm to themselves.

**Study focus (LLM generated):** Harm avoidance learning; moral learning; model-free vs. model-based learning for self vs. other

**Task description:** Participants completed a two-stage decision-making task (hybrid of Daw et al. 2011 and Kool et al. 2016) in which first-stage choices probabilistically led to one of two second-stage states (70% common, 30% rare transitions), where a second choice led to either shock or no-shock outcomes for either themselves or an anonymous stranger. The probability of shock at each second-stage option drifted over time (drift rate 0.2, bounded 0–1); 10% of accumulated shocks were delivered to the relevant recipient post-scan.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Self; own action outcomes (pain/no-pain feedback from two-stage task). Source: self. |
| Target (learns about) | Self (pain avoidance for self) and other (pain avoidance for anonymous stranger). Target: self / other. |
| f, model | hybrid model-based and model-free |
| θ, parameters | α_Pain, α_NoPain, β, ρ, ω_Self, ω_Other (λ fixed = 1) |
| θ, social parameter | ωSelf |
| Y, fit to | choice behavior |

## Computational level

**Players:** Single agent (participant as decider), single target (anonymous stranger as receiver)

**Agent constellation:** Dyadic-interactive [medium confidence] (The participant is the sole actor in the two-step task; a real anonymous stranger passively accrues the resulting shock/no-shock outcomes but never makes choices or responds within the task itself, matching the spec's 'single partner's outcomes' case for Dyadic-observation rather than a full back-and-forth interactive dyad.)

**Topic (LLM generated):** Affective, moral and prosocial learning; Learning strategies, modalities and selection; Harm and harm avoidance; Strategy arbitration and selection

**Agent goal:**

- Prediction: Predicting whether a second-stage option will deliver a shock or no shock, with drifting probabilities, generating the model-free prediction errors tracked in thalamus/caudate.
- Evaluation: Valuing first-stage actions by the pain they cause, separately weighted for self and for the other (the winning model split the model-based/model-free weight omega into omega_Self and omega_Other).
- Action / policy: Choosing which fractal to select at the first stage, i.e. whether to stay or switch after a shock outcome.
- Simulation / planning: Model-based prospective use of the 70/30 first-to-second-stage transition structure to work out which first-stage fractal leads to the currently safer second-stage state.

**Partner type:** human (A real, anonymous other participant assigned to the 'receiver' role by a coin-flip and ball-draw procedure; the pair wore colored gloves and waved to each other through a doorway so identity, age and gender stayed concealed. 10% of accumulated shocks were actually delivered to the receiver after the session.)

**Setting:** lab

**Stimuli:** Abstract fractal images, colored zones indicating second-stage states, shock/no-shock outcome symbols, instruction cues for recipient (self/other)

**Keywords:** moral, learning, model-free, prediction error, neuroimaging

### Main results and effect sizes

- Participants showed both model-free (main effect of outcome on stay/switch, d = 0.77) and model-based (outcome x transition interaction, d = −0.53) learning
- Model-free learning was prioritized for other relative to self (outcome x recipient interaction, d = −0.39, P = 0.027)
- No difference in model-based learning between self and other (BF01 = 5.1, substantial evidence for null)
- Winning model ω parameter was lower for other (0.45) than self (0.55), t(35) = 2.41, P = 0.02, d = 0.40
- Ventral striatum bilaterally tracked model-free prediction errors for both self and other (no difference between conditions)
- Thalamus/caudate distinguished model-free prediction errors for other > self (P = 0.033 FWE-SVC)
- sgACC tracked model-free influence at choice time for other (stay > switch after no pain; P = 0.028 FWE whole-brain corrected)
- sgACC–dlPFC connectivity increased during switch vs. stay after no pain for other (P = 0.039 FWE whole-brain corrected)
- Rejection of instrumental harm correlated with model-free learning for others (r = 0.37, P = 0.026)
- Outcome sensitivity in moral judgments correlated with model-free moral behavior (r = −0.37, P = 0.029) and thalamus/caudate PE signal (r = 0.385, P = 0.027)

**Effect sizes:**

- Model-free behavior (main effect of outcome): d = 0.77, CI [0.17, 0.42]
- Model-based behavior (outcome x transition): d = −0.53, CI [−0.23, −0.05]
- Model-free x recipient interaction: d = −0.39, CI [−0.12, −0.008]
- ω self vs. other: d = 0.40 (self ω = 0.55, other ω = 0.45), 95% CI [0.06, 0.74]
- Perseverance ρ self vs. other: d = 0.40, 95% CI [0.06, 0.74]
- Thalamus PE for other: d = 0.39, 95% CI [0.04, 0.74]; PE for self: d = −0.50, 95% CI [−0.85, −0.14]
- sgACC-model-free behavior correlation: r = 0.36, P = 0.039, 95% CI [0.02, 0.62]
- Instrumental harm rejection x model-free: r = 0.37, P = 0.026, 95% CI [0.05, 0.62]
- dlPFC-sgACC connectivity x instrumental harm endorsement: r = 0.43, P = 0.012, 95% CI [0.11, 0.68]
- Outcome sensitivity x model-free behavior: r = −0.37, P = 0.029, 95% CI [−0.04, −0.62]
- Outcome sensitivity x thalamus PE: r = 0.385, P = 0.027, 95% CI [0.05, 0.64]
- Outcome sensitivity x sgACC: r = −0.374, P = 0.035, 95% CI [−0.04, −0.64]

### Source and target

| Role | Coded value |
|---|---|
| Source type | self (own actions and their consequences) [non-social] |
| Source content | outcome (pain or no pain delivered to self or other) [social/non-social] |
| Target type | other (stranger/receiver) [social] |
| Target content | outcome (harm avoidance — which actions lead to pain vs. no pain for others) [social] |

## Algorithmic level

**Winning model:** Hybrid MB/MF with 6 parameters: separate αPain, αNoPain, single β, single ρ, λ=1 (fixed), separate ωSelf and ωOther. When fitted separately per condition: 5-parameter model (αPain, αNoPain, β, ρ, ω) with λ=1. When fitted jointly across conditions: 6-parameter model with shared αPain, αNoPain, β, ρ but separate ωSelf, ωOther.

**Family:** hybrid model-based and model-free

**Family, as the paper names it (from the paper):** Hybrid MB/MF

**Class:** Prediction error learning (MB/MF arbitration)

**MB / MF / Bayesian:** MB/MF hybrid

**Learning algorithm class (LLM generated):** hybrid RL (model-free + model-based)

**Parameters** ([S] marks a social parameter):

- αPain: learning rate for pain outcomes; mean = 0.35 (joint fit)
- αNoPain: learning rate for no-pain outcomes; mean = 0.35 (joint fit)
- β: inverse temperature (softmax); mean = 3.81 (joint fit M6)
- ρ: perseverance parameter; mean = 0.63 (joint fit M6)
- ωSelf [S]: model-free/model-based weighting for self; mean = 0.55 (higher = more model-based)
- ωOther [S]: model-free/model-based weighting for other; mean = 0.45 (lower = more model-free)
- λ: eligibility trace; fixed at 1

**Update rule (LLM generated):**

```text
SI Appendix 'Detailed description of full 7-parameter model' (pp. 5–6): Q_MF(s_{i, t}, a_{i, t}) = Q_MF(s_{i, t}, a_{i, t}) + α_i δ_{i, t}; δ_{i, t} = r_{i, t} + Q_MF(s_{i+1, t}, a_{i+1, t}) − Q_MF(s_{i, t}, a_{i, t}); Q_MF(s_{1, t}, a_{1, t}) = Q_MF(s_{1, t}, a_{1, t}) + α_1 λ δ_{2, t}; Q_MB(s_A, a_j) = P(s_B | s_A, a_j) max_{a∈{a_B, a_C}} Q_MF(s_B, a) + P(s_C | s_A, a_j) max_{a∈{a_B, a_C}} Q_MF(s_C, a); Q_net(s_A, a_j) = ω Q_MB(s_A, a_j) + (1 − ω) Q_MF(s_A, a_j); P(a_{i, t} = a | s_{i, t}) = exp(β[Q_net(s_{i, t}, a) + ρ rep(a)]) / Σ_{a'} exp(β[Q_net(s_{i, t}, a') + ρ rep(a')])
```

**Social term (LLM generated):**

```text
Main text Methods (p. 27724) and SI: winning joint model M6 has 'α_Pain, α_NoPain, β, and ρ shared but ω split into ω_Self and ω_Other' in Q_net = ω Q_MB + (1 − ω) Q_MF; self ω = 0.55, other ω = 0.45
```

**Social parameter(s):** ωOther — model-free/model-based weighting parameter specific to learning for the other person. Lower ω indicates more model-free (less model-based) learning. ωOther = 0.45 was significantly lower than ωSelf = 0.55 (P = 0.02, d = 0.40), indicating prioritization of model-free learning when avoiding harm to others.

**Social parameter, fitted value:** ωSelf = 0.55

### Model comparison

- Fitted separately for self and other:
- M1 (7-param): αStage1, αStage2, βStage1, βStage2, ρ, λ, ω — BICint = 19400 (self), 15800 (other)
- M2 (6-param): αStage1, αStage2, βStage1, βStage2, ρ, λ=1, ω — BICint = 19000 (self)
- M3 (5-param): α, β, ρ, λ, ω — BICint = 14300 (self)
- M4 (4-param): α, β, ρ, λ=1, ω — BICint = 13600 (self)
- M5 (5-param, winning): αPain, αNoPain, β, ρ, λ=1, ω — XP = 0.9999 (self), 0.9588 (other)
- Fitted jointly across self/other:
- M5 (5-param): shared ω — BICint = 22175
- M6 (6-param, winning): separate ωSelf, ωOther — BICint = 22151
- M7 (7-param): separate ρSelf, ρOther, ωSelf, ωOther — BICint = 22225

**Comparison metric:** BICint (integrated BIC), exceedance probability (XP) via SPM's spm_BMS

**Fitting method:** individual-level-fit (hierarchical Bayesian / MAP estimation with expectation-maximization)

**Fitted data:** choice behavior

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | Yes |
| 3. Simulate, simulate, simulate | Yes |
| 4. Fit the parameters | Yes |
| 5. Check parameter recovery | Yes |
| 6. Check model recovery | No |
| 7. Fit real data and compare models | Yes |
| 8. Validate the winning model | Partial |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | Yes |

## Implementation level

**fMRI model type:** model-based fMRI (parametric regressors) / PPI

**Analysis type:** both (whole-brain with small-volume correction for a priori ROIs)

**Contrasts:**

- GLM1: Model-free prediction error at outcome (VS, bilateral
- main effect)
- GLM1: Other PE > Self PE (thalamus/caudate)
- GLM2: Stay vs. switch after no pain for other (sgACC)
- GLM3: Model-free (outcome) regressor at choice for other (sgACC, confirmatory)
- GLM4 (PPI): sgACC seed, switch vs. stay after no pain for other → dlPFC connectivity
- GLM5 (PPI control): sgACC seed, switch vs. stay after no pain for self (null)
- Inverse value difference at first-stage choice (dACC/pre-SMA, bilateral inferior parietal, middle frontal gyrus)
- State prediction error at second-stage (dorsal ACC)

**Key regions:** VS, caudate, striatum, dlPFC, ACC, sgACC, TPJ, AI, thalamus

**Regions, atlas parcels of the reported peaks (LLM generated):** striatum, ACC, dlPFC, TPJ

### Peak coordinates (MNI)

| Region | x | y | z |
|---|---:|---:|---:|
| Ventral striatum (PE, self + other) | 10 | 12 | −4 |
| Thalamus (other PE > self PE) | 16 | −18 | 0 |
| Thalamus/caudate (pain ROI) | 12 | −2 | 4 |
| Thalamus/caudate (meta-analysis ROI) | 10 | −4 | 4 |
| sgACC (stay > switch after no pain, other) | −2 | 36 | 6 |
| sgACC (GLM3, model-free for other) | 0 | 36 | 6 |
| dlPFC (PPI with sgACC, switch > stay, no pain, other) | −46 | 38 | 26 |
| Dorsal ACC (state PE) | −6 | 10 | 52 |
| TPJ (switch > stay after no pain, other) | 54 | −38 | 34 |

## Study methodology, limitations and future directions

**Study design:** experiment (recipient of shock outcome (self vs other) within-subject in a two-step model-based/model-free aversive learning task)

**Field of study:** Neuroscience

**Method:** fMRI

**Population:** healthy adults (18–36)

**Sample size:** N = 41 recruited; N = 36 for behavioral analyses (16 female, 20 male, age 18–36); N = 34 for parametric fMRI analyses (16 female, 18 male); N = 33 for stay/switch fMRI analysis

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Role of modeling:** outcome / biomarker (The MB/MF weighting omega was lower for other (0.45) than self (0.55), indicating more model-free learning when avoiding harming others; degree of model-free learning for others correlated with individual differences in moral judgment (rejection of instrumental harm).)

**Code / repository:** [https://osf.io/3stp9/files/](https://osf.io/3stp9/files/)

**Limitations (from the paper):**

- The study specifically designed the decider to never meet or have information about the receiver, which controls for reputation and reciprocity but does not examine how social knowledge of others influences moral learning
- people might become more model-based for familiar others
- the task variant used matched success rates for model-based and model-free strategies, meaning a purely model-based learner could learn over time that the model-based strategy is not worth the effort and come to masquerade as model-free, though this was not observed at the group level
- the two-step task assesses relative balance of MB/MF but a hybrid strategy is the most common behavior
- future studies should investigate whether findings generalize across different learning settings that impose different costs and benefits on model-based and model-free learning
- individual difference analyses are exploratory and should be tested in larger samples.

**Future directions (from the paper):**

- However, these arguments do not completely rule out alternative explanations and future studies could use optimized designs to manipulate cognitive effort or social uncertainty to test how these influence model-free learning.
- Whether the prioritization of model-free learning extends to other kinds of social decisions, such as acting to obtain rewards for others, avoiding monetary losses, or even social decision making in nonhuman species, is an important topic for future study.
- It could be that people become more model-based for others in such situations, such as choosing on behalf of a romantic partner or sibling, which could be tested in future studies.
- Future studies should investigate whether the findings reported here generalize across different kinds of learning settings that impose different costs and benefits on model-based and model-free learning.
- In particular, it would be worthwhile to probe how model-free learning relates to utilitarian and deontological moral judgments using measures that can dissociate the two.
- Overall, these findings provide exploratory evidence linking model-free learning to individual differences in moral judgments, effects that should be tested more extensively in larger samples.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: social; context: social |
| Algorithmic | parametric; source+target |
| Neural | dedicated |

## Fields flagged low or medium confidence

- model_comparison (tables S1-S4): MEDIUM — supplement tables were extracted from .txt with formatting issues; exact BICint values for some models read from partially garbled table text
- analysis_type: HIGH — explicitly stated as whole-brain FWE-corrected with SVC for a priori ROIs
- learning_mode: HIGH — clearly described in text
- all coordinates: HIGH — explicitly reported in main text and supplement
- wc_guidelines rule 8 (validate winning model): MEDIUM — no formal posterior predictive check but extensive control analyses performed

## Task figure

![Task figure](../task_figures/a3820794865baaf9c.jpg)

Automatically extracted from the paper PDF: the largest image on the page carrying the Figure 1 caption. Occasionally this is the wrong panel.

---

Study ID `a3820794865baaf9c_s1` · [Open this study on the review website](../index.html#paper/lockwood2020a)
