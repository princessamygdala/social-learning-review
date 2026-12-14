# Arbel et al. (2024)

**Adaptive empathic response selection is sensitive to multiple dimensions of social interaction**

Kozakevich Arbel, E., Shamay-Tsoory, S. G., & Hertz, U. (2024). Adaptive empathic response selection is sensitive to multiple dimensions of social interaction. *Communications Psychology*, *2*, 112. https://doi.org/10.1038/s44271-024-00164-8

2024 · peer-reviewed journal (registered report) · [DOI: 10.1038/s44271-024-00164-8](https://doi.org/10.1038/s44271-024-00164-8) · [code/repository](https://osf.io/sa9z6/)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 2

Tags: Wilson–Collins validated (simulation, parameter and model recovery, posterior predictive checks), preregistered, code available, online, Healthy adults, Psychology

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Deciding how to comfort someone is learned by trial and error, and the learning is tied to context rather than applied globally. A change of person is treated as the strongest signal to start learning afresh, with the emotion involved and its cause treated as weaker signals, which suggests that empathic strategies are organized primarily around individual people rather than around types of distress.

**Research question (LLM generated):** Whether people learn which empathic response helps a distressed person in a context-bound way, and which features of the situation they treat as signaling that what worked before may no longer apply.

**Study focus (LLM generated):** Adaptive empathy — how different dimensions of social distress scenarios (person identity, emotional state, cause of distress) shape empathic response learning and generalization across interactions.

**Task description:** Participants received text messages from a simulated friend in distress and chose between two empathic response strategies (reappraisal or distraction), learning through feedback (emoji changing to relieved or remaining distressed) which response was more effective (80% contingency). Across two blocks, one social dimension (person identity, emotional state, or cause of distress) changed between blocks while others remained constant, allowing assessment of dimension-sensitive versus dimension-insensitive learning.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Other (distressed friend); feedback outcome (emoji indicating whether empathic response relieved distress) |
| Target (learns about) | Other (distressed person); which empathic response strategy (reappraisal vs distraction) is effective given social context dimensions |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | α (learning rate), β (inverse temperature), p0 (initial Q-value) |
| θ, social parameter | The state definition itself is the key social parameter |
| Y, fit to | Choice behavior (trial-by-trial empathic response selections) |

## Computational level

**Players:** Single agent (participant), single target (simulated friend in distress; 2 instances across blocks)

**Agent constellation:** Dyadic-interactive [medium confidence] (Closest fit: participant chooses an empathic response toward a single simulated friend target and receives scripted emoji feedback about the friend's relief; the friend is a single non-network, non-hierarchical target that does not make independent live choices or dynamically respond, so the exchange is non-reciprocal despite the participant's action nominally affecting the target.)

**Topic (LLM generated):** Affective, moral and prosocial learning; Empathy and vicarious experience; Prosocial and altruistic learning

**Agent goal:**

- Prediction: Predicting which of the two empathic responses is more likely to relieve this target's distress on the current trial.
- Action / policy: Selecting between the reappraisal and the distraction message on each interaction.
- Rule acquisition: Deciding which dimension of the scenario (person identity, emotional state, cause of distress) defines a new learning state, i.e. when a change means starting the contingency afresh rather than carrying learning over.

**Partner type:** artificial (Simulated friends represented by avatars sending scripted instant-message-style distress texts, with distress-relief feedback delivered by a scripted 0.8 contingency rather than by a real person.)

**Setting:** online

**Stimuli:** Text-based instant messaging scenarios, avatars, emoji feedback (sad/angry → relieved or unchanged), two emotion regulation strategies (reappraisal text, distraction text)

### Main results and effect sizes

- Dimension-sensitive model fit better than dimension-insensitive model in all three conditions:
- Person condition: BIC_DS = 49.43, BIC_DI = 53.40 (V = 2413, z = 6.33, r = 0.512, 95% CI [0.39, 0.62], p < .001)
- Emotion condition: BIC_DS = 52.77, BIC_DI = 53.81 (V = 4121, z = 2.43, r = 0.201, 95% CI [0.05, 0.35], p = .015)
- Cause condition: BIC_DS = 52.82, BIC_DI = 54.49 (V = 3640, z = 3.48, r = 0.287, 95% CI [0.14, 0.43], p < .001)
- Person dimension showed largest effect: dimension sensitivity significantly higher in person (M = 3.97) than cause (M = 1.67; d = 0.32, 95% CI [0.12, 0.54]) and emotion (M = 1.04; d = 0.46, 95% CI [0.29, 0.63])
- Significant three-way interaction (condition × block × trial-number) for person condition (β_std = −0.166, OR = 0.847, 95% CI [0.719, 0.997], p = .046)
- Marginal effect of cognitive empathy on dimension sensitivity in emotion condition only (β_std = 0.143, t(143) = 1.729, p = .086, η² = 0.02)
- No significant association between cognitive empathy and dimension sensitivity in person or cause conditions

**Effect sizes:**

- r = 0.512 (person), r = 0.201 (emotion), r = 0.287 (cause) for model comparison; d = 0.46 (person vs emotion), d = 0.32 (person vs cause) for dimension sensitivity comparison; Cohen's d = 0.49 (person, t-test), d = 0.27 (emotion, t-test), d = 0.29 (cause, t-test)

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (distressed target person) [social] |
| Source content | outcome (feedback — whether empathic response relieved target's distress) [social] |
| Target type | other (distressed person) [social] |
| Target content | action/policy (which emotion regulation strategy — reappraisal vs distraction — is effective for this person/emotion/cause) [social] |

## Algorithmic level

**Winning model:** Dimension-sensitive Q-learning (3 params: α, β, p₀; 2 states per dimension instance, 2 actions)

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Rescorla-Wagner

**Class:** Prediction error learning

**MB / MF / Bayesian:** MF

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- α (learning rate; 0 < α < 1): degree of Q-value updating. Person DS: M = 0.307 ± 0.026; Emotion DS: M = 0.257 ± 0.025; Cause DS: M = 0.324 ± 0.028
- β (inverse temperature; 0 < β < 1 stated but fitted values suggest unbounded): stochasticity of decisions. Person DS: M = 5.955 ± 0.436; Emotion DS: M = 6.663 ± 0.488; Cause DS: M = 6.057 ± 0.463
- p₀ (prior / initial Q-value): initial value for Q(S, A). Person DS: M = 0.335 ± 0.017; Emotion DS: M = 0.428 ± 0.018; Cause DS: M = 0.381 ± 0.019

**Update rule (LLM generated):**

$$
Q(S,A)_0 = p_0
$$

**Social term (LLM generated):**

```text
No separate social parameter: the social content is in the state definition, 'The dimension-insensitive model included only one state and two actions ... without the dimension context', whereas the dimension-sensitive model defines a separate state for each instance of the person, emotion or cause dimension (Methods, p. 6); R_t is the friend's distress relief (emoji feedback) after the chosen empathic response
```

**Social parameter(s):** The state definition itself is the key social parameter — the dimension-sensitive model creates separate states for different instances of a social dimension (different persons, emotions, or causes), while the insensitive model treats all as one state. No single named social parameter; the social component is in the model structure (state space).

**Social parameter, fitted value:** The state definition itself is the key social parameter

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| Dimension-insensitive Q-learning | Q-learning | 3 | BIC |
| Dimension-sensitive Q-learning (person) | Q-learning | 3 | BIC |
| Dimension-sensitive Q-learning (emotion) | Q-learning | 3 | BIC |
| Dimension-sensitive Q-learning (cause) | Q-learning | 3 | BIC |

**Comparison metric:** BIC (Bayesian Information Criterion), compared within-subjects using both paired two-tailed t-test and Wilcoxon signed-rank test.

**Fitting method:** Individual-level fit (parameters optimized by minimizing negative log-likelihood per participant)

**Fitted data:** Choice behavior (trial-by-trial empathic response selections)

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | Partial |
| 3. Simulate, simulate, simulate | Yes |
| 4. Fit the parameters | Yes |
| 5. Check parameter recovery | Yes |
| 6. Check model recovery | Yes |
| 7. Fit real data and compare models | Yes |
| 8. Validate the winning model | Partial |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | Yes |

## Implementation level

**fMRI model type:** none

**Analysis type:** N/A (no neuroimaging)

**Contrasts:**

- N/A (no neuroimaging)

**Key regions:** N/A (no neuroimaging)

### Peak coordinates (MNI)

N/A (no neuroimaging)

## Study methodology, limitations and future directions

**Study design:** experiment (which social dimension changes between the two learning blocks (person vs emotion vs cause of distress), between-subjects; reversal of the effective empathic response across blocks)

**Field of study:** Psychology

**Method:** Behavioral (online)

**Population:** healthy adults

**Sample size:** N = 550 recruited; N = 446 after exclusions (person condition n = 153, emotion condition n = 146, cause condition n = 147); ages ~42 ± 13; approximately equal men/women. Pilot: N = 60 recruited, n = 51 analyzed. Online (Prolific, UK and USA).

**Publication type:** peer-reviewed journal (registered report)

**Preregistered:** Yes (Registered Report — Stage 1 protocol accepted in principle 8 May 2024; protocol at https://doi.org/10.6084/m9.figshare.25827334.v1)

**Role of modeling:** mediator / correlate (Relative fit of the dimension-sensitive vs dimension-insensitive model (BIC difference) indexed sensitivity that differed by which dimension was manipulated (person most salient) and was tested for association with trait cognitive empathy.)

**Code / repository:** [https://osf.io/sa9z6/](https://osf.io/sa9z6/)

**Limitations (from the paper):**

- Capturing learning patterns in a complex setting obliged us to use a simplified experimental version of social interactions"
- "the study used a computerised task with predefined responses, and the participants were 'forced' to choose a response instead of typing one"
- "this may limit the ecological validity of our results"
- "our study was limited to studying only three dimensions, and two empathic response strategies"
- "Although we focused on only three dimensions of social interaction, further studies might address other contextual cues

**Future directions (from the paper):**

- Future studies may use a more ecological design, where the communication is face-to-face but still well defined in terms of responses or written communication, which allows more free expression while not compromising the operationalization of the construct studied.
- Further studies might address other contextual cues, such as distress intensity (high vs low), the type of relationship between the regulator and the target (close friend vs therapy client), types of targets (child vs colleague) or age (child vs adult).
- We chose two emotion-regulation strategies which are frequently compared in the literature (reappraisal vs distraction), however, other emotion-regulation strategies can be explored, such as emotional validation vs problem-solving.
- Future research on empathic accuracy and relationship satisfaction might expand the current understanding... to include additional factors beyond the individual and the positive/negative emotion. These factors could involve the type of situation (e.g. professional, physical, financial) and/or the type of emotion (e.g. anger, sadness, disgust, fear).

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: partly; target: social; context: none |
| Algorithmic | parametric; target |
| Neural | no imaging |

## Fields flagged low or medium confidence

- β constraint (MEDIUM): Text states 0 < β < 1 but fitted values are >> 1; likely a typo (should be 0 < β or β > 0)
- social_param (MEDIUM): No single named social parameter; the social distinction is in the model structure (state space definition)

---

Study ID `ac490d4a134a2a23a_s1` · [Open this study on the review website](../index.html#paper/kozakevicharbel2024a)
