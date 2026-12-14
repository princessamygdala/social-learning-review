# Chung et al. (2018)

**Individual differences and impacts of psychopathological symptoms in observational reward learning**

Chung, D., Won, H. S., Jeong, Y. J., Park, D., & Seon, H. Y. (2018). Individual differences and impacts of psychopathological symptoms in observational reward learning. *Proceedings, APSIPA Annual Summit and Conference 2018*, 483–487.

2018 · conference proceedings (peer-reviewed) · [DOI: 10.23919/APSIPA.2018.8659772](https://doi.org/10.23919/APSIPA.2018.8659772)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 4

Tags: behavioral, Clinical or lesion, Psychiatry / Computational psychiatry

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Information obtained by observation, particularly when the other person's outcome was visible, was weighted more heavily than personally experienced information, especially for losses, and the two learning rates varied partly independently across people. Depressive symptoms were unrelated to any of this, which does not support a link between depression and observational reward learning in this sample.

**Research question (LLM generated):** How learning from watching another person compares with learning from one's own experience, and whether either relates to depressive symptoms.

**Study focus (LLM generated):** Observational reward learning — individual differences in experience-based vs. observation-based reward learning, and associations with psychopathological symptoms (depression).

**Task description:** Participants performed a probabilistic reward learning task where they chose between two fractal images (80/20 reward contingency) across gain and loss sessions, with three intermixed conditions varying the social information available during an observation stage: no observation (Individual learning), observing another participant's choice only (Action only), or observing both the other's choice and outcome (Action + Outcome).

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Self (own choice-outcome experience) and other (observed previous participant's choices and outcomes) |
| Target (learns about) | World; reward contingencies of fractal image options |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | α_self_gain, α_self_loss, α_observe_gain, α_observe_loss, β |
| θ, social parameter | α_observe_gain and α_observe_loss |
| Y, fit to | Choice behavior<br>- Confidence: HIGH |

## Computational level

**Players:** Single agent (participant), single observed other (previous participant)

**Agent constellation:** Dyadic-observation (Participants observed a single previous participant's choice and/or outcome (pre-recorded) during the observation conditions, with no live exchange back to that other agent.)

**Topic (LLM generated):** Learning strategies, modalities and selection; Observational learning; Individual versus social learning trade-off

**Agent goal:**

- Prediction: Predicting which fractal in each pair carries the 80% good-outcome probability, updated from own prediction errors and, in the Action + Outcome condition, from the observed other's prediction errors with separate gain and loss learning rates.
- Action / policy: Choosing one of the two fractals at the action stage after the observation stage, via a softmax over Q-values.

**Partner type:** human (Choices and outcomes attributed to a previous participant on the same fractal sets. The paper does not state whether these were replayed from real prior participants or generated, so the humanness of the source is asserted by instruction rather than documented.)

**Setting:** lab

**Stimuli:** Abstract fractal images, binary probabilistic outcomes (+10/0 points in gain sessions; 0/-10 points in loss sessions)

### Main results and effect sizes

- Main Results:
- Participants learned faster (higher accuracy) in the Action + Outcome condition compared to Individual learning and Action only conditions (model-agnostic)
- Observation-based learning rates were significantly larger than experience-based learning rates (repeated measures ANOVA, F(3, 63) = 7.61)
- The observation > self learning rate difference was more pronounced in loss sessions (paired t-test, t(21) = -2.46)
- Value sensitivity (inverse temperature) positively correlated with Individual learning rate in gain sessions (r = 0.73) and loss sessions (r = 0.52)
- Individual learning rate and observation-based learning rate were negatively correlated in loss sessions (r = -0.45)
- Risk aversion in non-learning task correlated with higher self-learning rate in gain sessions (r = -0.59)
- No association found between depression symptoms (BDI-II) and valuation or learning performance

**Effect sizes:**

- F(3, 63) = 7.61 (learning rates ANOVA)
- t(21) = -2.46 (observe vs self learning rate, loss)
- t(21) = -2.04 (self loss vs self gain learning rate)
- t(21) = -3.65 (observe loss vs observe gain learning rate)
- r = 0.73 (inverse temperature vs. self learning rate, gain)
- r = 0.52 (inverse temperature vs. self learning rate, loss)
- r = -0.45 (self vs. observe learning rate, loss)
- r = -0.59 (risk preference vs. self learning rate, gain)

### Source and target

| Role | Coded value |
|---|---|
| Source type | self [non-social] |
| Source content | outcome (reward feedback from own choices) [non-social] |
| Target type | world [non-social] |
| Target content | stimulus (reward contingencies of fractal image pairs — which option is better) [non-social] |

## Algorithmic level

**Winning model:** Q-learning with 4 learning rates (α_self_gain, α_self_loss, α_observe_gain, α_observe_loss) + 1 inverse temperature (β); Softmax choice rule

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Rescorla-Wagner

**Class:** Prediction error learning

**MB / MF / Bayesian:** MF

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- α_self_gain: learning rate for own experience, gain sessions [S: No]
- α_self_loss: learning rate for own experience, loss sessions [S: No]
- α_observe_gain: learning rate for observed other's prediction error, gain sessions [S]
- α_observe_loss: learning rate for observed other's prediction error, loss sessions [S]
- β (inverse temperature): sensitivity to Q-value differences
- Mean fitted values: Not explicitly reported (figures show distributions but exact means not stated in text)
- Confidence: MEDIUM (parameter structure clear from text; exact fitted values not reported numerically)

**Social parameter(s):** α_observe_gain and α_observe_loss — learning rates for updating Q-values based on the prediction error derived from observing the other participant's choice outcomes, separately for gain and loss sessions.

**Social parameter, fitted value:** α_observe_gain and α_observe_loss

### Model comparison

- Only one learning model described for the learning task
- no formal model comparison reported.
- [{"name": "Q-learning with 4 learning rates", "family": "Q-learning", "n_params": 5, "metric": "N/A — no model comparison"}]
- Confidence: HIGH
- Note: A separate subjective value model was used for the uncertainty task but this is not the learning model.

**Comparison metric:** N/A — no formal model comparison reported for the learning model. Parameters estimated via hierarchical Bayesian estimation (hBayesDM package).

**Fitting method:** Individual-level fit via hierarchical Bayesian estimation

**Fitted data:** Choice behavior
- Confidence: HIGH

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
| 8. Validate the winning model | No |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | Partial |

## Implementation level

**fMRI model type:** none

**Analysis type:** N/A
- Confidence: HIGH

**Contrasts:**

- N/A (behavioral study)

**Key regions:** N/A (behavioral study)

### Peak coordinates (MNI)

N/A (no neuroimaging)

## Study methodology, limitations and future directions

**Study design:** mixed (learning source (individual vs observation) and outcome domain (gain vs loss), within-task conditions)

**Field of study:** Psychiatry / Computational psychiatry

**Method:** Behavioral
- Confidence: HIGH

**Population:** clinical

**Sample size:** N = 22 (after exclusion of 10 from original 32; 14 male, 8 female; age = 22.55 ± 2.24). 2 excluded for experimenter error, 8 for low performance (~50% accuracy in one condition).

**Publication type:** conference proceedings (peer-reviewed)

**Preregistered:** Not reported
- Confidence: HIGH

**Role of modeling:** mediator / correlate (Learning rates were higher for observation than individual learning and higher in loss than gain; value sensitivity and risk aversion correlated with learning rates, whereas depression symptoms were not associated with any parameter.)

**Code / repository:** not reported

**Limitations (from the paper):**

- Authors note: "it could be only inferred that impaired reward responses in major depression may be specific to a learning environment"
- the null finding on depression is consistent with previous studies but acknowledged as limited to mild depression symptoms in a non-clinical sample
- "Future study should follow to understand why social information bias exists in learning and from where such individual differences originate."

**Future directions (from the paper):**

- Future study should follow to understand why social information bias exists in learning and from where such individual differences originate.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: partly; target: none; context: partly |
| Algorithmic | parametric; source |
| Neural | no imaging |

## Fields flagged low or medium confidence

- `doi`: LOW — not reported in the conference proceedings text
- `model_params` (fitted values): MEDIUM — parameter structure clear but exact mean fitted values not numerically reported (only shown in figures)
- `winning_model` formula: MEDIUM — exact equations not written out; described verbally as adaptation of Burke et al. (2010) with modifications
- `effect_size` for depression null finding: MEDIUM — no test statistics reported for null association with BDI-II

---

Study ID `afb6b3e3661811f86_s1` · [Open this study on the review website](../index.html#paper/chung2018a)
