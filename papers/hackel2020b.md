# Hackel et al. (2020), Study 2 of 2

**Reinforcement learning in social interaction: The distinguishing role of trait inference**

Hackel, L. M., Mende-Siedlecki, P., & Amodio, D. M. (2020). Reinforcement learning in social interaction: The distinguishing role of trait inference. *Journal of Experimental Social Psychology*, *88*, 103948. https://doi.org/10.1016/j.jesp.2019.103948

2020 · peer-reviewed journal · [DOI: 10.1016/j.jesp.2019.103948](https://doi.org/10.1016/j.jesp.2019.103948) · [code/repository](https://osf.io/gxdeu/)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 5

Studies in this paper: [Study 1](hackel2020a.md) · Study 2

Tags: preregistered, code available, online, Healthy adults, Psychology

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** The same participants weighted generosity more in the human block and payout more in the slot block, so the difference does not depend on comparing different samples or on stable individual differences. How a target is construed, rather than who is doing the learning, determines which dimension of feedback is extracted.

**Research question (LLM generated):** Whether the shift toward trait-relevant learning appears within the same individuals when they learn about people and machines in turn.

**Study focus (LLM generated):** Trait (generosity) versus reward learning in social vs non-social reinforcement, tested within participants

**Task description:** Participants completed the same fractal-target choice task in two consecutive 60-trial learning blocks, one framed as learning about four human Deciders and one about four slot machines (order counterbalanced, different fractals per block), receiving points-received and point-pool feedback on every trial. The test phase was omitted; liking ratings and strategy/anthropomorphism questionnaires followed each block.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Other (human partners) or world (slot machines); monetary feedback indicating reward amount and proportion shared (generosity) |
| Target (learns about) | Other's trait characteristics (generosity) and reward value (human condition); object's payout value and proportion (slot condition) |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | w_human, w_slot (separate weighting parameters per target type), learning rate(s), β; exact set in Table S7, not available |
| θ, social parameter | *w* |
| Y, fit to | choice behavior |

## Computational level

**Players:** - Study 1: Single agent (participant), multi-target (4 human partners OR 4 slot machines; between-subjects)
- Study 2: Single agent (participant), multi-target (4 humans AND 4 slot machines; within-subjects, counterbalanced)

**Agent constellation:** Group

**Topic (LLM generated):** Mentalizing and social inference; Affective, moral and prosocial learning; Trait and impression learning; Social affiliation and relational value

**Agent goal:**

- Prediction: Predicting the points each target will give and the proportion of its pool it will share on the next trial, within each block.
- Inference: Inferring the generosity (proportion shared) of each of the four human targets and each of the four slot targets.
- Evaluation: Combining reward and generosity estimates through a block-specific weighting parameter w for choice, and rating liking of each target after each block.

**Partner type:** artificial (Both blocks used scripted feedback from matched distributions; one block was framed as four human Deciders and the other as four slot machines, with different fractal images and counterbalanced order.)

**Setting:** online

**Stimuli:** Abstract fractal images, numerical monetary feedback (points received, point pool available)

**Keywords:** Social cognition, Trait, Learning, Reward

### Main results and effect sizes

- Study 2 (122 recruited, 103 analyzed; 47 saw humans first and 56 saw slots first) made the design fully within-participants, with two consecutive 60-trial learning blocks and no test phase, so that the same person encountered both humans and slot machines and the two learning styles could be compared within an individual
- The result replicated: the weighting parameter was higher for humans (median = .55) than slots (median = .39; z = -2.29, p = .02, sign rank), so learning style shifts within a person as they move between social and non-social contexts
- The effect was attenuated relative to Study 1, and an order effect explains why: considering only each participant's first block, the between-subjects pattern matched Study 1 in full size (humans median = .59, slots median = .34; z = -3.09, p = .002, rank sum)
- Explicit evaluations again showed reward mattering more for slots (Reward x Target Type F(1,94) = 3.94, p = .05, eta_p2 = 0.04; slots F(1,94) = 77.57, eta_p2 = 0.45; humans F(1,94) = 46.89, eta_p2 = 0.33), but the Target Type by Generosity interaction was not significant on its own (F(1,94) = 2.63, p = .11) and was qualified by a three-way interaction with block order (F(1,93) = 7.43, p = .008, eta_p2 = 0.07): it held for participants who saw slots first (F(1,51) = 8.40, p = .006, eta_p2 = 0.14) and not for those who saw humans first (F(1,42) = 0.93, p = .34)
- The authors read this carry-over as evidence that the learning style adopted in one context can transfer to another, with initial exposure to humans leading to greater reliance on generosity feedback when subsequently interacting with slots, which is the only result in the paper sensitive to the exclusion rule (it strengthened to F(1,107) = 4.90, p = .03 under a more lenient rule)
- The link between learning and evaluation replicated for both target types (humans r(93) = 0.78; slots r(93) = 0.73)

**Effect sizes:**

- median = .39; z = -2.29, p = .02, sign rank; humans median = .59, slots median = .34; z = -3.09, p = .002, rank sum; Reward x Target Type F(1,94) = 3.94, p = .05, eta_p2 = 0.04; slots F(1,94) = 77.57, eta_p2 = 0.45; humans F(1,94) = 46.89, eta_p2 = 0.33; F(1,94) = 2.63, p = .11; F(1,93) = 7.43, p = .008, eta_p2 = 0.07; F(1,51) = 8.40, p = .006, eta_p2 = 0.14; F(1,42) = 0.93, p = .34; it strengthened to F(1,107) = 4.90, p = .03 under a more lenient rule; humans r(93) = 0.78; slots r(93) = 0.73

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (human partners / "Deciders") — in human condition [social] |
| Source content | outcome (monetary reward amount + proportion of pool shared) [non-social] |
| Target type | other (human partners) — in human condition [social] |
| Target content | state (mental state; trait generosity) + outcome (reward value) — in human condition [social] |

## Algorithmic level

**Winning model:** Same dual-value reward/generosity model as Study 1, fit separately to each learning block with separate w parameters for human and slot targets. Median w = 0.55 (human) vs 0.39 (slot); first block only, w = 0.59 (human) vs 0.34 (slot). Fitted parameters reported only in Table S7 (supplement not available).

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Rescorla-Wagner

**Class:** Prediction error learning (dual-signal)

**MB / MF / Bayesian:** MF

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- α_reward: learning rate for reward value [fitted values in Supplemental Table S1 — not accessible]
- α_generosity: learning rate for generosity/trait feedback [fitted values in Supplemental Table S1 — not accessible]
- *w*: weighting parameter balancing reward (w=0) vs. generosity (w=1) feedback on choice [S] — Study 1: median = 0.57 (human), 0.26 (slot); Study 2: median = 0.55 (human), 0.39 (slot)
- β: inverse temperature (softmax)

**Update rule (LLM generated):**

```text
Q_t = Q_{t−1} + α δ_Rt (1); G_t = G_{t−1} + α δ_Gt (2); δ_Rt = Reward_t − Q_{t−1} (3); δ_Gt = Generosity_t − G_{t−1} (4) (Supplemental Methods 'Computational Model'; 'In Study 2, the same model was fit with two changes. First, there was no test phase. Second, we allowed separate w parameters for humans and slots': parameters α, w_Human, w_Slot, β_Train)
```

**Social term (LLM generated):**

```text
GV = G × Pool (5); EV = w(GV) + (1 − w)Q (6) with separate w_Human and w_Slot (Supplemental Methods)
```

**Social parameter(s):** *w* (weighting parameter) — indicates the relative influence of trait generosity feedback versus monetary reward feedback on choice; higher values reflect greater reliance on social trait inference

**Social parameter, fitted value:** *w* = 0.57

### Model comparison

- [{"name": "Dual-signal RW with weighting parameter w", "family": "Rescorla-Wagner", "n_params": "unknown — at least 4 (α_reward, α_generosity, w, β)", "metric": "not specified in main text"}]
- Note: The paper references model validation from Hackel et al. (2015) and states "full model specification" is in Supplemental Methods. Only one model is described
- no formal model comparison is reported in the main text.

**Comparison metric:** Not reported in main text (model validated in prior work; supplement not accessible)

**Fitting method:** individual-level-fit (implied — separate *w* parameters fitted per participant)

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

**Analysis type:** N/A

**Contrasts:**

- N/A (behavioral study only)

**Key regions:** N/A (behavioral study only)

### Peak coordinates (MNI)

N/A — no neuroimaging

## Study methodology, limitations and future directions

**Field of study:** Psychology

**Method:** online / behavioral

**Population:** healthy adults (M=35.69 (SD=10.85))

**Sample size:** N = 103 analyzed for the computational model (47 saw humans first, 56 saw slots first) from 122 recruited (54 female, 68 male; mean age 33.98, SD 9.72); 19 excluded by the Study 1 criteria; a further 11 excluded from the ratings analyses because of a stimulus display error (ratings ANOVA df imply N approximately 95). Online MTurk sample.

**Publication type:** peer-reviewed journal

**Preregistered:** Yes (Study 1; https://aspredicted.org/te25g.pdf) / Not reported (Study 2)

**Code / repository:** [https://osf.io/gxdeu/](https://osf.io/gxdeu/)

**Limitations (from the paper):**

- Within-subjects design in Study 2 may have led to carry-over effects from first block influencing second block
- generosity learning was not completely unique to social interactions — participants also encoded proportional outcomes from slots
- anthropomorphism may play a role in slot learning
- the mechanisms underlying why social contexts enhance trait learning remain unspecified (could be trait stability expectations, affective reactions to sharing, or other processes)
- individual/cultural differences in dispositional attribution could moderate effects.

**Future directions (from the paper):**

None recorded.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: partly; target: partly; context: none |
| Algorithmic | parametric; source+target |
| Neural | no imaging |

## Fields flagged low or medium confidence

- model_params: MEDIUM — exact number of parameters and fitted values referenced in Supplemental Table S1 which is not accessible
- all_models_tested: MEDIUM — only one model described; paper references prior validation but no comparison models in main text
- model_comparison_metric: LOW — not reported in main text; supplement not accessible
- how_model_fit: MEDIUM — individual-level fitting implied but not explicitly stated in main text
- winning_model formula: MEDIUM — full specification stated to be in Supplemental Methods, not in main text

## Task figure

![Task figure](../task_figures/a9a3417e0682c84d6.jpg)

Automatically extracted from the paper PDF: the largest image on the page carrying the Figure 1 caption. Occasionally this is the wrong panel.

---

Study ID `a9a3417e0682c84d6_s2` · [Open this study on the review website](../index.html#paper/hackel2020b)
