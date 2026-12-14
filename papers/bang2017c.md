# Bang et al. (2017), Study 3 of 6

**Confidence matching in group decision-making**

Bang, D., Aitchison, L., Moran, R., Herce Castanon, S., Rafiee, B., Mahmoodi, A., Lau, J. Y. F., Latham, P. E., Bahrami, B., & Summerfield, C. (2017). Confidence matching in group decision-making. *Nature Human Behaviour*, *1*, 0117.

2017 · peer-reviewed journal · [DOI: 10.1038/s41562-017-0117](https://doi.org/10.1038/s41562-017-0117)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: none

Studies in this paper: [Study 1](bang2017a.md) · [Study 2](bang2017b.md) · Study 3 · [Study 4](bang2017d.md) · [Study 5](bang2017e.md) · [Study 6](bang2017f.md)

Tags: behavioral, Healthy adults, Psychiatry / Computational psychiatry

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** People adjust their own confidence reports toward what their partner has recently expressed, and this alignment is not an artifact of a coarse response scale. Confidence appears to function as a communicative signal that partners bring into a common currency.

**Research question (LLM generated):** Whether partners in a joint perceptual decision converge on each other's expressed confidence even when confidence is reported on a fine-grained continuous scale.

**Study focus (LLM generated):** Confidence matching when confidence is reported on a continuous rather than discrete scale

**Task description:** Two participants each privately judged which of two visual displays contained a faint target and reported their confidence; both responses were then made public and, when they disagreed, the more confident response settled the group decision. Pairs performed only the social task and, unlike the other experiments, indicated confidence on a continuous scale, 384 trials in three blocks.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Other (partner); partner's communicated confidence on recent trials. |
| Target (learns about) | Self; own confidence reporting strategy (subjective mapping from probability correct to confidence). |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | σ (sensory noise; SDT confidence-landscape model); TD model parameters fixed (α = 0.12, γ = 0.20), not fitted |
| θ, social parameter | γ |
| Y, fit to | choice behavior (accuracy, confidence reports) |

## Computational level

**Players:** Multi-agent (dyad), symmetric. Six experiments with varying partners: EXP1–3 real partners; EXP4 computer-generated partners; EXP5–6 anonymous real partners.

**Agent constellation:** Dyadic-interactive

**Topic (LLM generated):** Norms, conformity and collective influence; Learning strategies, modalities and selection; Collective decision-making; Confidence and information weighting

**Agent goal:**

- Prediction: Tracking and predicting the partner's mean confidence from their recent publicly displayed confidence reports.
- Evaluation: Evaluating the probability that one's own perceptual decision is correct and mapping it onto a continuous confidence report.
- Action / policy: Selecting the confidence value to report, with the evidence-to-confidence mapping shifted toward the partner's confidence.

**Partner type:** human (Pairs of real participants recruited and tested together at the University of Oxford; they knew each other beforehand.)

**Setting:** lab

**Stimuli:** Gabor patches (contrast discrimination), confidence scale (1–6 discrete or continuous), monetary outcomes in EXP5 (proper scoring rule).

### Main results and effect sizes

- Experiment 3 (15 pairs, United Kingdom; 384 trials, social task only) replaced the six-point confidence scale with a continuous one and again found partners' mean confidence correlated across pairs (P < 0.001)
- Confidence matching therefore does not depend on the discreteness of the response scale, ruling out an account in which partners coordinate on a small number of shared scale points

**Effect sizes:**

- No effect sizes reported; the paper reports only the significance of the across-pairs correlation in mean confidence (P < 0.001)

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (anonymous partner) [social] |
| Source content | action/policy (partner's communicated confidence level) [social] |
| Target type | self [non-social] |
| Target content | action/policy (own confidence reporting function / subjective mapping) [non-social] |

## Algorithmic level

**Winning model:** Temporal-difference confidence-matching model: c_o(t+1) = c_o(t) + gamma*(c_p(t) - c_o(t)) with the partner-confidence estimate updated as c_p(t+1) = c_p(t) + alpha*(chat_p(t) - c_p(t)). Reported as a simulation with fixed values (alpha = 0.12; gamma = 0.20, chosen to reproduce the observed serial dependence) rather than fitted per participant. A signal-detection model with a single free parameter (sensory noise), with thresholds set from each participant's observed response distribution, WAS fitted to each individual and used to derive expected and optimal joint accuracy.

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Rescorla-Wagner

**Class:** Prediction error learning

**MB / MF / Bayesian:** MF

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- σ (sensory noise): fitted per participant; only free parameter of SDT model- γ (adaptation rate): fixed at 0.20 in simulations; governs how much agent adjusts own confidence toward partner's- α (learning rate): fixed at 0.12 in simulations; governs update of estimated partner confidence- Thresholds: determined by observed response distributions, not free parameters

**Update rule (LLM generated):**

```text
c^o_{t+1} = c^o_t + γ (c^p_t − c^o_t), where γ describes the rate of adaptation and (c^p_t − c^o_t) describes the mismatch between the agent's mean confidence and its estimate of the partner's mean confidence (Methods, 'Learning model', p. 6)
```

**Social term (LLM generated):**

```text
c^p_{t+1} = c^p_t + α (ĉ^p_t − c^p_t), where α describes the rate of learning, ĉ^p_t is the partner's confidence on trial t and (ĉ^p_t − c^p_t) is a prediction error (Methods, 'Learning model', p. 6); c^p then enters c^o_{t+1} = c^o_t + γ (c^p_t − c^o_t)
```

**Social parameter(s):** γ (adaptation rate) — rate at which agent adapts own mean confidence toward estimated partner mean confidence [S]. α (learning rate) — rate at which agent updates estimate of partner's mean confidence [S].

**Social parameter, fitted value:** γ

### Model comparison

- Signal detection model (SDT): used for simulating optimal benchmarks and confidence landscapes
- 1 free parameter (σ, sensory noise)
- thresholds determined by observed response distributions. Not formally compared via model comparison metric.
- Temporal difference learning model: process model for confidence matching
- parameters γ (adaptation rate) and α (learning rate)
- used for qualitative predictions about serial dependence.
- Note: The paper does NOT perform formal model comparison (e.g., BIC/AIC). The SDT model is used for simulation/benchmarking, and the TD learning model is used for qualitative trial-by-trial predictions. Neither is "fit" competitively against alternatives.

**Comparison metric:** None. No formal model comparison conducted. SDT model fit assessed by squared error between observed and model-derived accuracy. TD learning model evaluated qualitatively by whether it predicts observed serial dependence patterns.

**Fitting method:** The SDT model: individual-level-fit (minimized squared error between observed and model-derived accuracy per participant). The TD learning model: simulate-and-compare (simulated predictions compared qualitatively to empirical serial dependence).

**Fitted data:** choice behavior (accuracy, confidence reports)

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | Partial |
| 3. Simulate, simulate, simulate | Yes |
| 4. Fit the parameters | Partial |
| 5. Check parameter recovery | No |
| 6. Check model recovery | No |
| 7. Fit real data and compare models | No |
| 8. Validate the winning model | Partial |
| 9. Analyze the winning model | Partial |
| 10. Report results transparently | Partial |

## Implementation level

**fMRI model type:** none

**Analysis type:** N/A (no neuroimaging)

### Peak coordinates (MNI)

N/A — no neuroimaging

## Study methodology, limitations and future directions

**Field of study:** Psychiatry / Computational psychiatry

**Method:** behavioral

**Population:** healthy adults (18–40)

**Sample size:** n = 30 (University of Oxford, all male), tested in pairs who knew each other beforehand.

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Code / repository:** not reported

**Limitations (from the paper):**

- Authors acknowledge: confidence matching is sub-optimal and can cause miscommunication about who is more likely to be correct
- the strategy is costly when group members differ in expertise
- alternative explanations exist (e.g., maintaining equal influence, avoiding conflict, diffusing responsibility)
- it remains to be seen whether social interaction changes internal probability estimates vs. just the report function
- the learning model parameters were chosen to match observed data rather than formally fitted.

**Future directions (from the paper):**

None recorded.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: social; context: social |
| Algorithmic | parametric; source+target |
| Neural | no imaging |

---

Study ID `a95eb220fdbe63dcd_s3` · [Open this study on the review website](../index.html#paper/bang2017c)
