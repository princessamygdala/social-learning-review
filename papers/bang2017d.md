# Bang et al. (2017), Study 4 of 6

**Confidence matching in group decision-making**

Bang, D., Aitchison, L., Moran, R., Herce Castanon, S., Rafiee, B., Mahmoodi, A., Lau, J. Y. F., Latham, P. E., Bahrami, B., & Summerfield, C. (2017). Confidence matching in group decision-making. *Nature Human Behaviour*, *1*, 0117.

2017 · peer-reviewed journal · [DOI: 10.1038/s41562-017-0117](https://doi.org/10.1038/s41562-017-0117)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: none

Studies in this paper: [Study 1](bang2017a.md) · [Study 2](bang2017b.md) · [Study 3](bang2017c.md) · Study 4 · [Study 5](bang2017e.md) · [Study 6](bang2017f.md)

Tags: behavioral, Healthy adults, Psychiatry / Computational psychiatry

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Matching a partner's confidence is a blunt heuristic: it improves joint decisions when a pair's confidence is poorly calibrated but degrades them when calibration is already good. Social alignment of confidence therefore serves coordination rather than accuracy.

**Research question (LLM generated):** Whether aligning one's confidence with a partner's helps or harms the accuracy of joint decisions when the partner's expertise and confidence are covertly manipulated.

**Study focus (LLM generated):** Consequences of confidence matching for group accuracy: matching with covertly simulated partners of manipulated expertise and confidence

**Task description:** Two participants each privately judged which of two visual displays contained a faint target and reported their confidence; both responses were then made public and, when they disagreed, the more confident response settled the group decision. Participants first performed the isolated task, then four social blocks in which they believed they were paired anew with another person present in the room but were in fact paired with computer-generated agents tuned to them in a 2x2 within-subject design; 1,160 trials (200 isolated, 4 x 240 social). Involved deception, with debriefing.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Other (partner); partner's communicated confidence on recent trials. |
| Target (learns about) | Self; own confidence reporting strategy (subjective mapping from probability correct to confidence). |
| f, model | regression or descriptive (no learning rule) |
| θ, parameters | σ (sensory noise; SDT confidence-landscape model, fitted on the isolated block and used to tune the computer partners) |
| θ, social parameter | γ |
| Y, fit to | choice behavior (accuracy, confidence reports) |

## Computational level

**Players:** Multi-agent (dyad), symmetric. Six experiments with varying partners: EXP1–3 real partners; EXP4 computer-generated partners; EXP5–6 anonymous real partners.

**Agent constellation:** Dyadic-interactive

**Topic (LLM generated):** Norms, conformity and collective influence; Mentalizing and social inference; Learning strategies, modalities and selection; Collective decision-making; Competence and reliability as attributes; Confidence and information weighting

**Agent goal:**

- Prediction: Tracking and predicting the simulated partner's mean confidence across the block in order to adjust one's own reports toward it.
- Evaluation: Evaluating the probability that one's own perceptual decision is correct and expressing it as confidence; also post-block evaluation of whether the partner was more accurate and more confident than oneself.
- Action / policy: Selecting the confidence report, with the evidence-to-confidence mapping shifted toward the partner's confidence regardless of the partner's accuracy.

**Partner type:** artificial (Computer-generated partners built from a signal detection model and tuned to each participant; participants were deceived into believing they were paired anew each block with another person present in the room, and were debriefed afterwards (no one reported noticing).)

**Setting:** lab

**Stimuli:** Gabor patches (contrast discrimination), confidence scale (1–6 discrete or continuous), monetary outcomes in EXP5 (proper scoring rule).

### Main results and effect sizes

- Experiment 4 (n = 38, United Kingdom) paired each participant with four covertly computer-generated partners in a 2 x 2 design crossing partner accuracy (low or high) with partner mean confidence (low or high), creating two poorly calibrated and two well-calibrated groups per participant, each over 240 trials after a 240-trial isolated baseline
- Confidence matching occurred against simulated partners: the difference in mean confidence was smaller in the social blocks than before interaction (t(151) = 5.066, P < 0.001, paired)
- Matching helped or hurt depending on initial calibration, with joint accuracy higher than expected for poorly calibrated groups and lower than expected for well-calibrated ones (robust regression on 152 groups, P < 0.001), which is the direct demonstration that the strategy is sub-optimal
- Across all six experiments, how close a pair came to optimal joint accuracy scaled with the similarity of the two members' expertise (n = 82 groups, P < 0.001)

**Effect sizes:**

- t(151) = 5.066, P < 0.001, paired

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (anonymous partner) [social] |
| Source content | action/policy (partner's communicated confidence level) [social] |
| Target type | self [non-social] |
| Target content | action/policy (own confidence reporting function / subjective mapping) [non-social] |

## Algorithmic level

**Winning model:** No separate learning model fitted. The signal-detection 'confidence landscape' model (single free parameter: sensory noise, thresholds fixed by each participant's response distribution) was used to derive the joint accuracy expected before interaction, against which observed joint accuracy was compared as a function of group calibration.

**Family:** regression or descriptive (no learning rule)

**Family, as the paper names it (from the paper):** Rescorla-Wagner

**Class:** Prediction error learning

**MB / MF / Bayesian:** MF

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- σ (sensory noise): fitted per participant; only free parameter of SDT model- γ (adaptation rate): fixed at 0.20 in simulations; governs how much agent adjusts own confidence toward partner's- α (learning rate): fixed at 0.12 in simulations; governs update of estimated partner confidence- Thresholds: determined by observed response distributions, not free parameters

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

**Sample size:** n = 38 (19 female), recruited individually and tested in a large group at private work stations (University of Oxford).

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

Study ID `a95eb220fdbe63dcd_s4` · [Open this study on the review website](../index.html#paper/bang2017d)
