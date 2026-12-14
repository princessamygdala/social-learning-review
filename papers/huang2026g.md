# Huang et al. (2026)

**Deciding for others diminishes model-based decision-making but depends on individual prosociality**

Huang, Y., Du, X., & Zhen, S. (2026). Deciding for others diminishes model-based decision-making but depends on individual prosociality. *npj Science of Learning*. Advance online publication. https://doi.org/10.1038/s41539-025-00397-0

2026 · peer-reviewed journal (article in press) · [DOI: 10.1038/s41539-025-00397-0](https://doi.org/10.1038/s41539-025-00397-0)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 3

Tags: Wilson–Collins validated (simulation, parameter and model recovery, posterior predictive checks), online, Healthy adults, Neuroscience

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** People planned through the task structure less when the payoff went to a stranger, and this was accounted for largely by the time they were willing to invest before responding rather than by a change in how outcomes were used. More prosocially oriented participants showed less of a drop, so the self-other difference looks like allocation of effort rather than a limit on the capacity to plan for others.

**Research question (LLM generated):** Whether deciding on behalf of another person reduces the use of a model of the task's structure.

**Study focus (LLM generated):** Prosocial model-based decision-making; self-other differences in model-based vs. model-free reinforcement learning; modulation by social value orientation (SVO)

**Task description:** Participants completed a modified two-step reinforcement learning task in which they chose between spaceships (stage 1) that deterministically led to planets (stage 2) where drifting reward outcomes were delivered. They completed blocks for themselves and blocks for an anonymous future participant, with outcomes converted to monetary bonuses for the respective recipient.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Self; own reward outcomes on chosen planet/alien |
| Target (learns about) | State-action values (which spaceship-planet mapping yields higher rewards); for self vs. anonymous other |
| f, model | hybrid model-based and model-free |
| θ, parameters | beta_MB, beta_MF, α, π (choice stickiness), ρ (response stickiness), a (boundary), t0 (non-decision time); each estimated separately for Self and Other conditions (7 x 2); λ fixed at 1 |
| θ, social parameter | α |
| Y, fit to | Choice behavior + response times (jointly modeled) |

## Computational level

**Players:** Single agent (participant), single target (anonymous future participant); within-subject self/other manipulation

**Agent constellation:** Individual [medium confidence] (Participant completes a two-step RL task alone; in 'other' blocks outcomes are monetary bonuses for an anonymous future participant, but that recipient never acts, provides no information, and never appears in the task in any interactive capacity. No live partner or observed agent exists, so coded as Individual despite the socially-framed recipient manipulation.)

**Topic (LLM generated):** Affective, moral and prosocial learning; Learning strategies, modalities and selection; Prosocial and altruistic learning; Strategy arbitration and selection; Motivation and social value orientation

**Agent goal:**

- Action / policy: Selecting which spaceship (first stage) and which alien (second stage) to choose in order to maximize reward for the current beneficiary, with model-based and model-free contributions weighted by w.
- Simulation / planning: Using a mental model of the two-step transition structure (which spaceship leads to which planet) to plan first-stage choices given drifting second-stage reward probabilities.

**Partner type:** human (An anonymous future participant who would receive the points earned in the other-related blocks; no interaction, no identifying information, and the recipient would know nothing about the decider. Three participants who disbelieved the recipient was real were excluded.)

**Setting:** lab

**Stimuli:** Spaceships (abstract), planets with aliens, scalar reward outcomes (0–9 points), drifting Gaussian random walks

### Main results and effect sizes

- Self > Other total rewards: d = 0.75, t(91) = 6.68, 95% CI [26.64, 49.16]
- Self > Other model-based weight (RLDDM): d = 0.71, t(91) = 6.06, 95% CI [0.09, 0.17]
- Self > Other model-free learning rate: d = 0.29, t(91) = 2.28, 95% CI [0.01, 0.14]
- No self-other difference in model-free weight: d = 0.06, t(91) = 0.46
- Non-decision time higher for self: d = 0.47, t(91) = 4.71, 95% CI [0.02, 0.05]
- No self-other difference in decision boundary: d = 0.18, t(91) = -1.65
- Self-other difference in MB weight partially mediated by non-decision time difference
- SVO negatively correlated with self-other difference in MB weight: r(92) = -0.23, 95% CI [-0.42, -0.03]
- Model-agnostic: MB behavioral signature × SelfOther: b = 0.17, 95% HDI [0.13, 0.21]; MF × SelfOther: b = 0.08, 95% HDI [0.02, 0.14]
- SVO modulated self-other MB difference: b(PrevOutcome×SelfOther×SVO) = -0.05, 95% HDI [-0.09, -0.01]

### Source and target

| Role | Coded value |
|---|---|
| Source type | self [non-social] |
| Source content | outcomes (reward points from aliens on planets) [non-social] |
| Target type | other (anonymous future participant) — and self [social] |
| Target content | state-action values / reward contingencies (which spaceship leads to higher-paying planet) [non-social] |

## Algorithmic level

**Winning model:** RLDDM — hybrid MB/MF RL + drift-diffusion model (14 params: β_MB, β_MF, α, π, ρ, a, t₀ × 2 conditions [Self, Other]; λ fixed at 1)

**Family:** hybrid model-based and model-free

**Family, as the paper names it (from the paper):** Drift-diffusion

**Class:** Prediction error learning (MF) + forward planning (MB) with evidence accumulation

**MB / MF / Bayesian:** MB/MF hybrid

**Learning algorithm class (LLM generated):** hybrid RL (model-free + model-based)

**Parameters** ([S] marks a social parameter):

- β_MB (model-based weight; unbounded): Self M = 0.37 ± 0.16; Other M = 0.24 ± 0.20 [S — indexes social context difference]
- β_MF (model-free weight; unbounded): comparable across conditions
- α (model-free learning rate; 0–1): Self M = 0.65 ± 0.22; Other M = 0.57 ± 0.28 [S]
- π (choice stickiness): no self-other difference
- ρ (response stickiness): no self-other difference
- a (decision boundary; >0): no self-other difference
- t₀ (non-decision time; >0): Self M = 0.28 ± 0.07 s; Other M = 0.24 ± 0.09 s
- λ (eligibility trace decay): fixed at 1
- Total: 14 free parameters (7 per condition)

**Update rule (LLM generated):**

```text
Methods, 'Computational modelling analysis: Reinforcement Learning Drift-Diffusion Model (RLDDM)': δ_{1, t} = Q_MF(s_{2, t}, a_{2, t}) − Q_MF(s_{1, t}, a_{1, t}); δ_{2, t} = r_t − Q_MF(s_{2, t}, a_{2, t}); Q_MF(s_{1, t}, a_{1, t}) = Q_MF(s_{1, t}, a_{1, t}) + αδ_{1, t} + αλδ_{2, t}; Q_MF(s_{2, t}, a_{2, t}) = Q_MF(s_{2, t}, a_{2, t}) + αδ_{2, t} (λ = 1); Q_MB(s_{1, t}, a_{1, t}) = Σ_{s_2} T(s_2 | s_1, a_1) Q_MB(s_2, a_2); Q_MB(s_{2, t}, a_{2, t}) = Q_MF(s_{2, t}, a_{2, t}); evidence accumulation dx = v dt + σ dξ, ξ ~ Normal(0,1); drift v_{a_{1, t}=a_1|s_{1, t}} = β_MB Q_MB(s_{1, t}, a_1) + β_MF Q_MF(s_{1, t}, a_1) + π·ch(a_1) + ρ·resp(a_1)
```

**Social term (LLM generated):**

```text
Methods (same section): 'To capture the potential self-other differences in the model parameters, we allowed all parameters to vary between two conditions, resulting in a total of 14 parameters with 7 parameters for each condition ... Notably, in the other condition, we set β_MB(Other) = β_MB(Self) + β_MB(Other−Self) for both model-based weights and model-free weights, where self-other differences were explicitly set as the parameters to be estimated'; no social variable enters the learning rule itself
```

**Social parameter(s):** β_MB(Other-Self) — the self-other difference in model-based weight, which captures the reduction in model-based strategy use when deciding for others. Also α_Other — model-free learning rate for Other condition.

**Social parameter, fitted value:** α = 0.65 (SD = 0.22)

### Model comparison

- Only one RLDDM reported
- no alternative models compared. The paper compared model-agnostic (hierarchical Bayesian logistic regression) with the RLDDM but did not pit multiple computational models against each other.

**Comparison metric:** N/A — only one computational model was fitted. Model validation via parameter recovery (Spearman r > 0.86 for all params) and posterior predictive check.

**Fitting method:** Individual-level fit (MAP estimation using genetic algorithms, 10 random initializations per participant)

**Fitted data:** Choice behavior + response times (jointly modeled)

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | No |
| 3. Simulate, simulate, simulate | Yes |
| 4. Fit the parameters | Yes |
| 5. Check parameter recovery | Yes |
| 6. Check model recovery | No |
| 7. Fit real data and compare models | No |
| 8. Validate the winning model | Yes |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | Partial |

## Study methodology, limitations and future directions

**Study design:** experiment (recipient of decisions: deciding for self vs for an anonymous other in a two-step task, within-subject)

**Field of study:** Neuroscience

**Method:** Behavioral (online/lab, not specified as online; no neuroimaging)

**Population:** healthy adults (18–39)

**Sample size:** N = 92 (from 107 recruited; 58 female, 32 male, 2 unindicated; ages 18–39, M = 24.52, SD = 3.93). 15 excluded for missing SVO data, excessive invalid trials, disbelief in other condition, or random responding.

**Publication type:** peer-reviewed journal (article in press)

**Preregistered:** Not reported

**Role of modeling:** outcome / biomarker (RLDDM parameters were compared between self and other conditions: deciding for others reduced model-based weight and model-free learning rate; non-decision time partially mediated the model-based-weight difference, and SVO modulated the self-other gap (prosocials showed smaller gaps).)

**Code / repository:** not reported

**Limitations (from the paper):**

- Did not explore how mental model learning processes differ for self vs. other
- only examined model use, not model acquisition
- Dual-system MB/MF distinction may not capture the full spectrum of strategies, especially under high decision noise for others
- Mechanisms underlying SVO–MB link are speculative (inequality aversion vs. cognitive control accounts not disentangled)
- Only one recipient type (anonymous stranger) — cannot speak to effects of social distance or closeness
- Task length constraints prevented including additional recipients (e.g., close others, charities)

**Future directions (from the paper):**

- It remains important for future work to test how SVO modulates behavior across contexts with varying levels of social distance.
- Future studies could adapt a variant of the two-step task and use behavioral representational similarity analyses to directly examine the quality of mental model learning for oneself vs others.
- Future studies could incorporate more strategies, such as higher-order perseveration, and variants of DDM, like the Levy flight model, into the computational models to uncover the underlying decision-making processes.
- Whether the two potential cognitive mechanisms drive the link between SVO and prosocial model-based decision-making together or separately remains an open question, and further investigation is required to disentangle these mechanisms.
- Future studies can directly include more recipients, such as close others and a charity, and make use of a between-subject design to address whether model-based decision-making varies with closeness.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: partly; context: partly |
| Algorithmic | parametric; source+target |
| Neural | no imaging |

## Fields flagged low or medium confidence

- `model_comparison_metric`: N/A (only one model) — HIGH confidence
- `preregistered`: Not reported — MEDIUM confidence (could be preregistered but not stated)
- `all_models_tested`: Only one model described — HIGH confidence this is complete

---

Study ID `a937c70ec9653c074_s1` · [Open this study on the review website](../index.html#paper/huang2026g)
