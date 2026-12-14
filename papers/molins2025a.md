# Molins et al. (2025)

**Late acute stress effects on decision-making: The magnified attraction to immediate gains in the Iowa Gambling Task**

Molins, F., Ben Hassen, N., & Serrano, M. A. (2025). Late acute stress effects on decision-making: The magnified attraction to immediate gains in the Iowa Gambling Task. *Behavioural Brain Research*, *476*, 115279. https://doi.org/10.1016/j.bbr.2024.115279

2025 · peer-reviewed journal · [DOI: 10.1016/j.bbr.2024.115279](https://doi.org/10.1016/j.bbr.2024.115279)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 4

Tags: behavioral, Healthy adults, Neuroscience

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Overall task performance did not differ between stressed and control participants, while the fitted model parameters did, pointing to a shift in the weighting of recent feedback and of losses without a change in outcome. The task is not social, and the combination of a null behavioral effect with very large parameter differences invites caution about how much the parameter estimates should be read into.

**Research question (LLM generated):** Whether acute stress in its later phase changes how people learn from gains and losses in a gambling task.

**Study focus (LLM generated):** Decision-making under late acute stress; reward-seeking and loss aversion in reinforcement learning during the Iowa Gambling Task.

**Task description:** Participants performed the Iowa Gambling Task (IGT), choosing from four card decks over 100 trials. Two decks offered large immediate gains but larger long-term losses (disadvantageous), while two decks offered smaller gains but positive long-term outcomes (advantageous). Feedback (gain/loss) was provided after each choice.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Self; own monetary outcomes (gains/losses from card choices). Source: self. |
| Target (learns about) | World; expected value of card decks / optimal deck selection strategy. Target: world. |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | w, A, α, c, λ, K, ε_pos, ε_neg |
| Y, fit to | choice behavior |

## Computational level

**Players:** Single agent (participant), no social interaction partner during the IGT itself. Stress was induced via TSST-VR (virtual social stress test) prior to the task.

**Agent constellation:** Individual (The Iowa Gambling Task itself has no social partner or target; the virtual-reality stress induction (TSST-VR) beforehand includes a scripted virtual audience/jury, but this is a stressor manipulation prior to and separate from the learning task, not part of the social-learning interaction being modeled.)

**Topic (LLM generated):** Modulators and contexts of learning; Stress and threat inductions

**Agent goal:**

- Evaluation: Learning the expected value of each of the four card decks from experienced gains and losses, with separate gain and loss weighting parameters in the Value-Plus-Perseveration model.
- Action / policy: Selecting which deck to draw from on each of 100 trials, with the VPP perseveration and consistency parameters governing stay/switch policy.

**Partner type:** none (No social counterpart during learning. The only social element is the stress induction, where a virtual jury controlled by the experimenter delivered the TSST-VR speech and arithmetic evaluation before the task.)

**Setting:** lab

**Stimuli:** Card decks (abstract), monetary outcomes (gains and losses in euros)

**Keywords:** Acute stress, Decision-making, Risk-taking, Reward-seeking, Iowa gambling task, Computational model

### Main results and effect sizes

- No significant difference between stress and control groups on IGT total score (F(1,72) = 2.192, p = .143, η²p = .03)
- Both groups showed learning curves across blocks (F(1,72) = 8.102, η²p = .102)
- MANOVA on VPP parameters showed significant group differences in nearly all parameters:
- Reinforcement-learning capacity (w): stress M = 0.49 vs. control M = 0.27 (F(1,72) = 295.89, η²p = .80)
- Memory (A): stress M = 0.07 vs. control M = 0.94 (F(1,72) = 27297.38, η²p = .99)
- Feedback sensitivity (α): stress M = 0.09 vs. control M = 0.25 (F(1,72) = 4120.52, η²p = .98)
- Consistency (c): stress M = 1.22 vs. control M = 0.77 (F(1,72) = 65.52, η²p = .48)
- Loss aversion (λ): stress M = 0.31 vs. control M = 0.61 (F(1,72) = 608.02, η²p = .89)
- Perseveration (K): stress M = 0.27 vs. control M = 0.36 (F(1,72) = 4.11, η²p = .06)
- No significant group differences for ε_pos or ε_neg

**Effect sizes:**

- IG Total: η²p = .03
- Learning curve (main effect of block): η²p = .102
- w: η²p = .80
- A: η²p = .99
- α: η²p = .98
- c: η²p = .48
- λ: η²p = .89
- K: η²p = .06
- ε_neg: η²p = .04
- ε_pos: η²p = .01

### Source and target

| Role | Coded value |
|---|---|
| Source type | self [non-social] |
| Source content | outcome (monetary gains and losses from card choices) [non-social] |
| Target type | world (deck reward contingencies) [non-social] |
| Target content | outcome (expected value of card decks) [non-social] |

## Algorithmic level

**Winning model:** Value-Plus-Perseveration (VPP) model (8 params: w, A, α, c, λ, K, ε_pos, ε_neg); Hierarchical Bayesian estimation.

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Rescorla-Wagner

**Class:** Prediction error learning / value-based decision-making

**MB / MF / Bayesian:** MF

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- w (Reinforcement-learning capacity): range 0–1; stress M = 0.49, control M = 0.27
- A (Memory): range 0–1; stress M = 0.07, control M = 0.94
- α (Feedback sensitivity): range 0–1; stress M = 0.09, control M = 0.25
- c (Consistency): range 0–5; stress M = 1.22, control M = 0.77
- λ (Loss aversion): range 0–5; stress M = 0.31, control M = 0.61
- K (Perseveration): range 0–1; stress M = 0.27, control M = 0.36
- ε_pos (Positive impact on perseveration): stress M = 0.65, control M = 0.52
- ε_neg (Negative impact on perseveration): stress M = 0.34, control M = -0.38  None of these parameters are specifically "social" parameters — the model captures individual reinforcement learning, not social learning per se.

**Social parameter(s):** None. The VPP model does not contain social parameters. Stress is a between-subjects manipulation, not modeled as a parameter.

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| Prospect Valence Learning (PVL) | Reinforcement learning | not specified (fewer than VPP) | LOOIC = 25385.04 |
| Value-Plus-Perseveration (VPP) | Reinforcement learning | 8 | LOOIC = 22316.97 |

**Comparison metric:** LOOIC (Leave-One-Out Information Criterion)

**Fitting method:** individual-level-fit (Hierarchical Bayesian Analysis with hBayesDM package; individual parameters estimated within hierarchical framework)

**Fitted data:** choice behavior

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | Partial |
| 3. Simulate, simulate, simulate | No |
| 4. Fit the parameters | Yes |
| 5. Check parameter recovery | No |
| 6. Check model recovery | No |
| 7. Fit real data and compare models | Yes |
| 8. Validate the winning model | No |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | Partial |

## Implementation level

**fMRI model type:** none

**Analysis type:** N/A

**Contrasts:**

- N/A (behavioral study only)

**Key regions:** N/A (no neuroimaging)

### Peak coordinates (MNI)

N/A (no neuroimaging)

## Study methodology, limitations and future directions

**Study design:** experiment (acute psychosocial stress induction (TSST-VR) vs neutral documentary control, between-groups; IGT tested 35 min post-onset)

**Intervention:** TSST-VR acute stress induction vs neutral-documentary control (between-groups)

**Field of study:** Neuroscience

**Method:** behavioral

**Population:** healthy adults (M=21.2 (SD=3.01))

**Sample size:** N = 73 (stress group N = 35, control group N = 38); age M = 21.2, SD = 3.01; 79.5% women

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Role of modeling:** outcome / biomarker (Fitted VPP parameters were compared between stress and control groups; stressed participants showed lower λ, higher α, higher w, lower A, higher c, and lower K than controls (εpos/εneg did not differ).)

**Code / repository:** not reported

**Limitations (from the paper):**

- Absence of hormonal analysis, particularly cortisol measurement, prevents confirming whether cortisol levels peaked during the decision-making task
- TSST-VR may have lower impact on HPA axis than original TSST
- significant disproportion of women prevents firm sex-based conclusions
- no additional measurements during the waiting period between stressor and IGT to verify differential stress progression
- data will be made available only on request

**Future directions (from the paper):**

- Future research should prioritize replicating these findings, incorporating cortisol measurements and other neurobiological markers to ensure the robustness of the results and clarify the mechanisms involved.
- It would also be important to incorporate additional measurements during the protocol, either just before starting the decision-making task or during it, to verify that the waiting time after the stressor and the questionnaires did not lead to a differential progression in stress levels.
- It is important that future research will specifically address sex differences since sex differences have been shown in both IGT performance and in the stress response.
- Further studies with larger sample sizes could help clarify this result and provide more definitive conclusions.
- Investigating whether stress reduction techniques could lead to more thoughtful and logical decision-making is particularly relevant for individuals with disorders characterized by significant decision-making deficits, such as substance addiction or pathological gambling.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: none; target: partly; context: partly |
| Algorithmic | general; source |
| Neural | no imaging |

## Fields flagged low or medium confidence

- `eligibility_flag`: HIGH confidence — the learning task is clearly non-social (individual IGT with monetary outcomes). The social element is only in the stress induction (TSST-VR), not the learning context.
- `sample_size`: MEDIUM — discrepancy between N=35/38 in abstract and N=37/39 in Table 1
- `model_params` (ε_neg control group): LOW — the extracted text shows "(cid:0) 0.38" which likely represents a negative value (−0.38) but the encoding is ambiguous
- `winning_model` formula: MEDIUM — full mathematical specification not in main text; paper directs to supplement or Worthy et al. (2013) for equations. Supplement not accessible.

---

Study ID `a14d9513d093ee897_s1` · [Open this study on the review website](../index.html#paper/molins2025a)
