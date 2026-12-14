# Chang et al. (2010)

**Seeing is believing: Trustworthiness as a dynamic belief**

Chang, L. J., Doll, B. B., van 't Wout, M., Frank, M. J., & Sanfey, A. G. (2010). Seeing is believing: Trustworthiness as a dynamic belief. *Cognitive Psychology*, *61*(2), 87–105. https://doi.org/10.1016/j.cogpsych.2010.03.001

2010 · peer-reviewed journal · [DOI: 10.1016/j.cogpsych.2010.03.001](https://doi.org/10.1016/j.cogpsych.2010.03.001)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 3

Tags: behavioral, Healthy adults, Behavioral economics / Economics

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** First impressions from a face are not simply overwritten once real behavior is observed; they set the starting point for trust and continue to color judgments even after repeated exchange. Trustworthiness is better treated as a belief that is continuously updated than as a fixed judgment made either from appearance or from evidence alone.

**Research question (LLM generated):** Whether a partner's facial appearance and their actual record of reciprocation are combined into a single belief about trustworthiness that is revised with experience.

**Study focus (LLM generated):** Trust learning — how implicit facial trustworthiness judgments interact with experienced trustworthiness (reciprocation history) to dynamically update trust beliefs in an iterated social exchange.

**Task description:** Participants played a repeated Trust Game as Player A (investor) with four partners (2x2 design: high/low facial trustworthiness crossed with high/low reciprocation probability of 80%/20%) over 15 trials each, deciding how much of a \$10 endowment to invest. Two slot machines served as non-social controls.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Other (partner); facial appearance (implicit trustworthiness cue) and reciprocation outcomes |
| Target (learns about) | Other (partner); trustworthiness as a dynamic belief about probability of reciprocation |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | α_G, α_L, φ (trustworthiness learning rate), h (trustworthiness scaling) |
| θ, social parameter | φ |
| Y, fit to | choice behavior (investment amounts in dollars) |

## Computational level

**Players:** Single agent (participant), multi-target (4 partners: 2 high/low facial trustworthiness x 2 high/low reciprocation probability; plus 2 slot machine controls)

**Agent constellation:** Dyadic-interactive (Repeated Trust Game (investor/trustee) in which the partner's reciprocation is contingent on the participant's investment each trial; a classic two-way live exchange. Participants play sequential blocks with 4 different partners (plus 2 non-social slot-machine controls), which is a multi-partner but still fundamentally dyadic-interactive structure (one partner interacted with at a time, not simultaneous group exposure).)

**Topic (LLM generated):** Mentalizing and social inference; Social exchange; Trust and trustworthiness; Trait and impression learning; Reciprocity

**Agent goal:**

- Prediction: Predicting how likely each of the four partners is to reciprocate an investment, probed behaviorally by the amount invested and explicitly by post-game estimates of reciprocation percentage.
- Inference: Inferring each partner's trustworthiness as a stable attribute from facial appearance before any interaction, and revising that attribution across 15 rounds of reciprocation or betrayal.
- Evaluation: Updating the expected value of investing with each partner from Rescorla-Wagner prediction errors, with the initial value set by implicit facial trustworthiness under the winning Dynamic Belief model.

**Partner type:** artificial (Four 'Player B' partners represented by normed photographs but reciprocating according to fixed 80% or 20% probabilities; the authors note they never checked whether participants believed the partners were real and consider it unlikely, interpreting behavior as 'as if' playing a real partner. Two slot machines served as non-social controls.)

**Setting:** lab

**Stimuli:** Photographs of faces (normed for trustworthiness from Winston stimulus set), slot machine images; monetary outcomes (investment x4, 50% split if reciprocated, \$0 if not)

**Keywords:** Decision-making, Trust, Social learning, Trustworthiness, Reinforcement learning, Face perception

### Main results and effect sizes

- Main Results:
- Main effect of reciprocation probability on investment amount (η² = 0.68; F(1,60) = 125.70)
- Partner type x reciprocation interaction on investment (η² = 0.08; F(2,120) = 5.34)
- Facial trustworthiness effect on first-trial investment (η² = 0.05; F(2,120) = 3.22)
- Interaction persists on last trial (η² = 0.06; F(2,120) = 4.13)
- Post-game trustworthiness ratings: main effect of partner type (η² = 0.10), reciprocation (η² = 0.75), interaction (η² = 0.13)
- Dynamic Belief model best fit in-sample (AIC = 21460.57) and out-of-sample (AIC = 21619.04)
- Model-predicted trustworthiness ratings better predict subjective ratings than normative ratings (β = 0.62 vs. β = 0.13; Williams T2: t(57) = 3.15)

**Effect sizes:**

- Main Results:
- Main effect of reciprocation probability on investment amount (η² = 0.68; F(1,60) = 125.70)
- Partner type x reciprocation interaction on investment (η² = 0.08; F(2,120) = 5.34)
- Facial trustworthiness effect on first-trial investment (η² = 0.05; F(2,120) = 3.22)
- Interaction persists on last trial (η² = 0.06; F(2,120) = 4.13)
- Post-game trustworthiness ratings: main effect of partner type (η² = 0.10), reciprocation (η² = 0.75), interaction (η² = 0.13)
- Dynamic Belief model best fit in-sample (AIC = 21460.57) and out-of-sample (AIC = 21619.04)
- Model-predicted trustworthiness ratings better predict subjective ratings than normative ratings (β = 0.62 vs. β = 0.13; Williams T2: t(57) = 3.15)

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (partner) [social] |
| Source content | outcome (reciprocation vs. defection) and stimulus (facial trustworthiness) [social] |
| Target type | other (partner) [social] |
| Target content | state (mental state; trustworthiness belief / probability of reciprocation) [social] |

## Algorithmic level

**Winning model:** Dynamic Belief model: Gain-Loss RL with dynamic trustworthiness belief update (α_G, α_L, φ, h; 4 params). T_S(t+1) = T_S(t) + φ[Outcome(t) - T_S(t)]; V_S(t+1) = V_S(t) + α_G·δ⁺ + α_L·δ⁻ + h[T_S(t+1)·repay - T_S(t+1)·abuse]

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Rescorla-Wagner

**Class:** Prediction error learning with dynamic belief updating

**MB / MF / Bayesian:** MF

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- α_G (gain learning rate): 0.01 — weight for positive prediction error (reciprocation)
- α_L (loss learning rate): 0.34 — weight for negative prediction error (defection)
- φ (trustworthiness learning rate) [S]: 0.12 — rate at which trustworthiness belief T_S updates based on outcomes
- h (trustworthiness scaling) [S]: 0.45 — scales influence of trustworthiness belief on value update

**Update rule (LLM generated):**

$$
V_S(t + 1) = V_S(t) + \alpha _G \delta ^+ + \alpha _L \delta ^- + h[T_S(t + 1)^{repay} - T_S(t + 1)^{abuse}]
$$

**Social term (LLM generated):**

```text
T_S(t + 1) = T_S(t) + φ[Outcome(t) − T_S(t)] (Eq. 7; Outcome = 1 if partner reciprocates trust, 0 if the partner abuses trust; T_S initialized at the normative facial trustworthiness ratings, high = 0.72, low = 0.5), entering V_S as the bonus h[T_S(t + 1)^repay − T_S(t + 1)^abuse] in Eq. 8
```

**Social parameter(s):** φ (trustworthiness learning rate) — rate at which the belief about a partner's trustworthiness updates based on reciprocation outcomes; h (trustworthiness scaling) — scales how much the trustworthiness belief biases the value update as a bonus/deduction

**Social parameter, fitted value:** φ = 0.12

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| Gain-Loss (baseline) | Rescorla-Wagner | 2 | AIC = 21620.29 (train); 21753.11 (test) |
| GL Initialization | Rescorla-Wagner | 3 | AIC = 21615.64 (train); 21764.75 (test) |
| Confirmation Bias | Rescorla-Wagner | 3 | AIC = 21496.84 (train); 21663.21 (test) |
| Trust Decay | Rescorla-Wagner | 3 | AIC = 21485.47 (train); 21672.25 (test) |
| Dynamic Belief | Rescorla-Wagner | 4 | AIC = 21460.57 (train); 21619.04 (test) |

**Comparison metric:** AIC (with cross-validation: train on odd trials, test on even trials). BIC also reported (consistent results; Dynamic Belief BIC = 6725.86, lowest).

**Fitting method:** group-level-fit (parameters estimated for entire group by minimizing SSE pooled across subjects; individual trial-by-trial sequences used but parameters shared)

**Fitted data:** choice behavior (investment amounts in dollars)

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
| 10. Report results transparently | No |

## Implementation level

**fMRI model type:** none

**Analysis type:** N/A

**Key regions:** N/A — no neuroimaging data collected.

### Peak coordinates (MNI)

N/A — no neuroimaging.

## Study methodology, limitations and future directions

**Study design:** experiment (partner facial trustworthiness (high/low) crossed with experienced reciprocation probability (80% vs 20%), within-subjects)

**Field of study:** Behavioral economics / Economics

**Method:** behavioral

**Population:** undergraduates (M=18.67 (SD=1.38))

**Sample size:** N = 61 (64 recruited, 3 excluded for not understanding the task); mean age = 18.67 (SD = 1.38); 79% female. Undergraduate psychology participant pool, University of Arizona.

**Publication type:** peer-reviewed journal

**Preregistered:** No (not reported; published 2010, pre-registration uncommon)

**Role of modeling:** characterization (Facial trustworthiness entered the RL models as an initial trust belief/bonus; the winning Dynamic Belief model updated a trustworthiness belief from feedback, characterizing how initial impressions and experience jointly shape trust rather than testing a parameter that varied by a between-group manipulation.)

**Code / repository:** not reported

**Limitations (from the paper):**

- Did not ask participants whether they believed they were playing a "real person"
- photographs were dated
- limited to implicit trustworthiness signals (facial appearance) rather than explicit moral information
- small number of trials per condition limits individual parameter estimation stability
- group-level parameter estimation due to collinearity between parameters.

**Future directions (from the paper):**

- did not ask whether participants believed they were playing a real person
- limited number of trials (N=8)
- parameters interpreted with caution

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: social; context: social |
| Algorithmic | parametric; target |
| Neural | no imaging |

## Fields flagged low or medium confidence

- model_params confidence: MEDIUM — parameters reported from group-level fit with caution noted by authors about limited trials
- wc_guidelines Rule 3: MEDIUM — simulation shown post-hoc but unclear if done pre-fitting
- ecological_validity: MEDIUM — inferred from task description and discussion

---

Study ID `a6e4643b5be9b53d0_s1` · [Open this study on the review website](../index.html#paper/chang2010a)
