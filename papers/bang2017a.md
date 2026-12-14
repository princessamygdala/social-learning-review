# Bang et al. (2017), Study 1 of 6

**Confidence matching in group decision-making**

Bang, D., Aitchison, L., Moran, R., Herce Castanon, S., Rafiee, B., Mahmoodi, A., Lau, J. Y. F., Latham, P. E., Bahrami, B., & Summerfield, C. (2017). Confidence matching in group decision-making. *Nature Human Behaviour*, *1*, 0117.

2017 · peer-reviewed journal · [DOI: 10.1038/s41562-017-0117](https://doi.org/10.1038/s41562-017-0117)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: none

Studies in this paper: Study 1 · [Study 2](bang2017b.md) · [Study 3](bang2017c.md) · [Study 4](bang2017d.md) · [Study 5](bang2017e.md) · [Study 6](bang2017f.md)

Tags: behavioral, Healthy adults, Psychiatry / Computational psychiatry

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Partners adjusted their confidence reports toward each other without their accuracy converging, so what is aligned is the vocabulary of confidence rather than the underlying evidence. This helps groups whose members are poorly calibrated but costs groups that were already well calibrated, since matching discards information about who should be believed.

**Research question (LLM generated):** Whether two people making a joint decision converge on a shared way of expressing confidence, and whether this helps or harms the group.

**Study focus (LLM generated):** Confidence matching in dyadic group decision-making: whether partners converge on a shared confidence scale

**Task description:** Two participants each privately judged which of two visual displays contained a faint target and reported their confidence; both responses were then made public and, when they disagreed, the more confident response settled the group decision. Pairs performed both the social task and an isolated task, order counterbalanced, 320 trials (160 social, 160 isolated).

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Other (partner); partner's communicated confidence on recent trials. |
| Target (learns about) | Self; own confidence reporting strategy (subjective mapping from probability correct to confidence). |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | σ (sensory noise; SDT confidence-landscape model); TD confidence-matching model parameters α = 0.12 and γ = 0.20 fixed in simulation, not fitted |
| θ, social parameter | γ |
| Y, fit to | choice behavior (accuracy, confidence reports) |

## Computational level

**Players:** Multi-agent (dyad), symmetric. Six experiments with varying partners: EXP1–3 real partners; EXP4 computer-generated partners; EXP5–6 anonymous real partners.

**Agent constellation:** Dyadic-interactive (Pairs of participants each independently judge and report confidence, both responses are revealed, and the higher-confidence response is automatically selected as the joint decision with shared feedback; a genuine two-way exchange even though some experiments used computer-generated or anonymous partners.)

**Topic (LLM generated):** Norms, conformity and collective influence; Learning strategies, modalities and selection; Collective decision-making; Confidence and information weighting

**Agent goal:**

- Prediction: Tracking and predicting the partner's mean confidence: the temporal-difference model keeps a running estimate of the partner's mean confidence updated by a prediction error, and participants' confidence on trial t depended on the partner's confidence up to three trials back.
- Evaluation: Evaluating the probability that one's own perceptual decision (which display held the higher-contrast target) is correct, and mapping that internal estimate onto a 1-6 confidence report.
- Action / policy: Selecting the confidence report to emit: the mapping function from internal evidence to reported confidence (r = f(z)) is shifted toward the partner's estimated mean confidence.

**Partner type:** human (Pairs of real participants recruited and tested together at the University of Tehran; they knew each other beforehand.)

**Setting:** lab

**Stimuli:** Gabor patches (contrast discrimination), confidence scale (1–6 discrete or continuous), monetary outcomes in EXP5 (proper scoring rule).

### Main results and effect sizes

- Experiment 1 (30 pairs, Iran; 160 social and 160 isolated trials) found that partners' mean confidence was correlated only when they worked together (social P < 0.001; isolated P = 0.299), and the difference between their mean confidence was smaller in the social than the isolated condition (t(29) = 4.195, P < 0.001, paired), regardless of condition order
- Convergence was not driven by convergence in accuracy: the difference in accuracy was in fact larger in the social condition (t(29) = 2.083, P = 0.046, paired)
- The convergence point varied considerably across pairs, ruling out a simple gravitation toward medium or maximum confidence

**Effect sizes:**

- t(29) = 4.195, P < 0.001, paired; t(29) = 2.083, P = 0.046, paired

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

**Study design:** experiment (social (joint decision) vs isolated vs observe task conditions; manipulated computer-partner accuracy and mean confidence (2x2) in EXP4)

**Field of study:** Psychiatry / Computational psychiatry

**Method:** behavioral

**Population:** healthy adults (18–40)

**Sample size:** n = 60 (University of Tehran, all male, aged 18-40), tested in pairs who knew each other beforehand.

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Role of modeling:** characterization (The learning model's adaptation to the partner's mean confidence (gamma) reproduced convergence in confidence only in the social condition, matching the observed short-range serial dependence.)

**Code / repository:** not reported

**Limitations (from the paper):**

- Authors acknowledge: confidence matching is sub-optimal and can cause miscommunication about who is more likely to be correct
- the strategy is costly when group members differ in expertise
- alternative explanations exist (e.g., maintaining equal influence, avoiding conflict, diffusing responsibility)
- it remains to be seen whether social interaction changes internal probability estimates vs. just the report function
- the learning model parameters were chosen to match observed data rather than formally fitted.

**Future directions (from the paper):**

- It remains to be seen whether social interaction can also change the internal estimate of probability correct, rather than only the mapping function from probability correct to confidence.
- These social hypotheses (that group members may have a different objective than maximizing joint accuracy) can be tested by changing the decision weights assigned to group members and/or by introducing asymmetric payoffs.
- Our results raise the intriguing possibility that under- and overconfidence biases are at least in part of a social nature, reflecting social norms or social strategies.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: social; context: social |
| Algorithmic | parametric; source+target |
| Neural | no imaging |

---

Study ID `a95eb220fdbe63dcd_s1` · [Open this study on the review website](../index.html#paper/bang2017a)
