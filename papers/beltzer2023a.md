# Beltzer et al. (2023)

**Examining social reinforcement learning in social anxiety**

Beltzer, M. L., Daniel, K. E., Daros, A. R., & Teachman, B. A. (2023). Examining social reinforcement learning in social anxiety. *Journal of Behavior Therapy and Experimental Psychiatry*, *80*, 101810. https://doi.org/10.1016/j.jbtep.2022.101810

2023 · peer-reviewed journal · [DOI: 10.1016/j.jbtep.2022.101810](https://doi.org/10.1016/j.jbtep.2022.101810)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 3

Tags: preregistered, behavioral, Clinical or lesion, Psychiatry / Computational psychiatry

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** The expected difference in learning rates was not found; instead, socially anxious participants were worse at later using what they had learned about which faces to avoid, particularly when choosing between two poor options. This locates the difficulty in applying learned social knowledge to decisions rather than in the updating process itself.

**Research question (LLM generated):** Whether socially anxious people learn differently from approving and disapproving facial feedback.

**Study focus (LLM generated):** Social reinforcement learning in social anxiety — how high vs. low socially anxious individuals learn differently from socially rewarding (happy faces) vs. punishing (angry faces) outcomes.

**Task description:** Participants selected between pairs of neutral faces with varying probabilities (80/20, 70/30, 60/40) of changing to a happy (reward) or angry (punishment) face. In the training phase they learned through trial and error which face was more rewarding; in the testing phase faces were recombined into all possible pairs and participants chose the more rewarding face without feedback.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | other; social feedback (happy/angry facial expressions from face stimuli) |
| Target (learns about) | other; reward/punishment contingency of social partners (faces) |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | alpha_R (reward learning rate), alpha_P (punishment learning rate), β (inverse temperature) |
| θ, social parameter | α_R |
| Y, fit to | choice behavior (trial-by-trial choices in training phase) |

## Computational level

**Players:** Single agent (participant), multi-target (6 face stimuli with varying reward contingencies)

**Agent constellation:** Individual [medium confidence] (Task is a probabilistic-selection/bandit paradigm using emotional face images as reward/punishment-signaling stimuli (faces change expression based on a fixed probability schedule); there is no live agent that observes or responds to the participant, so despite the socially-framed stimuli this is structurally single-learner, no-partner learning.)

**Topic (LLM generated):** Advice, instruction and communicated information; Mentalizing and social inference; Evaluative feedback from an agent; Trait and impression learning

**Agent goal:**

- Prediction: Predicting whether a given neutral face will turn happy (reward) or angry (punishment) if chosen, i.e. tracking each face's reinforcement probability.
- Evaluation: Maintaining and updating a Q-value for each face via separate reward and punishment learning rates applied to positive and negative prediction errors.
- Action / policy: Choosing, in the no-feedback testing phase, the face more likely to become happy from every recombined pair (reward learning accuracy) and avoiding the most punishing face (punishment learning accuracy).

**Partner type:** artificial (No live counterpart: static White face photographs from the NimStim and FACES sets, whose happy/angry 'responses' were pre-programmed probabilistic outcomes (80/20, 70/30, 60/40). Participants were told 'one person will become HAPPY when you choose them and the other will become ANGRY', so the stimuli were framed as people.)

**Setting:** lab

**Stimuli:** Static neutral face photographs (NimStim and FACES databases), happy and angry facial expression feedback; White faces, sex-matched to participant (male faces for female participants, female faces for male participants)

**Keywords:** Social anxiety, Reinforcement learning, Probabilistic learning, Avoidance, Punishment, Reward

### Main results and effect sizes

- Main Results:
- No significant group differences in reward or punishment learning rates (SA Group: b = 0.00, CI [-0.02, 0.03], t = 0.45, p = .652; SA Group x PE Valence: b = 0.00, CI [-0.02, 0.02], t = 0.01, p = .994)
- Significant SA Group x Choice Type interaction on testing phase accuracy (OR = 1.17, CI [1.10, 1.25], t = 4.88, p < .001)
- High SA group: punishment learning accuracy (M = 0.78) significantly lower than reward learning accuracy (M = 0.87, OR = 0.50, p < .001)
- High SA group punishment learning accuracy significantly lower than low SA group punishment accuracy (M = 0.88, OR = 0.47, p = .003)
- Discriminability: SA Group x Difficulty interaction (OR = 0.99, p < .001); SA Group x Magnitude interaction (OR = 1.01, p = .001)
- High SA group showed lower accuracy on lose/lose pairs (M = 0.60) vs. low SA group (M = 0.71, OR = 0.60, p = .02)

**Effect sizes:**

- SA Group main effect on accuracy: OR = 0.80, CI [0.65, 0.98]
- SA Group x Choice Type: OR = 1.17, CI [1.10, 1.25]
- Discriminability model: SA Group OR = 0.79, CI [0.68, 0.92]; Marginal R² = 0.146, Conditional R² = 0.277
- Learning rate model: Marginal R² = 0.007, Conditional R² = 0.228
- Group difference on SIAS: d = 4.08

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (neutral face stimuli representing social partners) [social] |
| Source content | outcome (happy face = social reward; angry face = social punishment) [social] |
| Target type | other (social partner's reward/punishment contingency) [social] |
| Target content | stimulus (reward probability of each face) [social] |

## Algorithmic level

**Winning model:** Q-learning with 2 learning rates (α_R for positive PE, α_P for negative PE; 1 β)

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Rescorla-Wagner

**Class:** prediction error learning

**MB / MF / Bayesian:** MF

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- α_R: reward learning rate (applied to positive prediction errors, when outcome better than expected). Group-level posterior distributions reported; individual-level distributions described as relatively wide. No mean fitted values explicitly reported in text. [S] — applied to social reward feedback (happy face).
- α_P: punishment learning rate (applied to negative prediction errors, when outcome worse than expected). No mean fitted values explicitly reported. [S] — applied to social punishment feedback (angry face).
- β: inverse temperature parameter (softmax). No mean fitted value explicitly reported.

**Update rule (LLM generated):**

$$
Q_i(t+1) = Q_i(t) + \alpha _R [r(t) - Q_i(t)]_+ + \alpha _P [r(t) - Q_i(t)]_-
$$

**Social term (LLM generated):**

```text
r(t) = 1 for rewarding (happy) and 0 for punishing (angry) feedback (Methods p. 4): the social feedback enters only as the reinforcement r(t)
```

**Social parameter(s):** α_R (social reward learning rate) and α_P (social punishment learning rate) — both learning rate parameters are inherently social as they weight updating from social reward (happy faces) and social punishment (angry faces) respectively.

**Social parameter, fitted value:** α_R

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| Q-learning with 2 learning rates | Q-learning | 3 | LOOIC (Low SA: 7595.75; High SA: 24068.17) |
| Q-learning with single learning rate | Q-learning | 2 | LOOIC (Low SA: 7601.66; High SA: 24130.49) |

**Comparison metric:** LOOIC (leave-one-out information criterion)

**Fitting method:** group-level-fit (hierarchical Bayesian estimation via hBayesDM package; MCMC sampling simultaneously estimating individual- and group-level parameters)

**Fitted data:** choice behavior (trial-by-trial choices in training phase)

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | Yes |
| 3. Simulate, simulate, simulate | No |
| 4. Fit the parameters | Yes |
| 5. Check parameter recovery | No |
| 6. Check model recovery | No |
| 7. Fit real data and compare models | Yes |
| 8. Validate the winning model | Partial |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | Partial |

## Implementation level

**fMRI model type:** none

**Analysis type:** N/A

**Contrasts:**

- N/A (behavioral study)

**Key regions:** N/A (behavioral study)

### Peak coordinates (MNI)

N/A (no neuroimaging)

## Study methodology, limitations and future directions

**Study design:** observational

**Field of study:** Psychiatry / Computational psychiatry

**Method:** behavioral

**Population:** clinical (18–45)

**Sample size:** N = 157 (n = 114 high social anxiety, n = 43 low social anxiety); ages 18–45; largely non-Hispanic White undergraduates. Training phase data: n = 156 (1 excluded for data saving error). Testing phase data: n = 154 (1 additional excluded per group for technical issues).

**Publication type:** peer-reviewed journal

**Preregistered:** Yes (https://osf.io/4hu8e/)

**Role of modeling:** outcome / biomarker (Q-learning reward and punishment learning rates were compared between pre-existing high vs low social anxiety groups (known-groups comparison); no significant group differences in learning rates were found.)

**Code / repository:** not reported

**Limitations (from the paper):**

- Stimuli were static, White, facial images, which lack important social cues (e.g., movement, sound) and diversity
- participants were largely non-Hispanic, White undergraduates, whose social reinforcement learning may differ from individuals at different developmental stages and those holding more marginalized identities
- an a priori power analysis was not performed to determine sample size for these specific analyses
- using White faces for stimuli limits understanding of social RL across the range of possible sex/gender, racial, and ethnic identities
- analogue rather than clinically diagnosed sample

**Future directions (from the paper):**

- Future studies might consider adding more dynamic stimuli, like short videos of the neutral face becoming a happy or angry face, given prior findings that dynamic, versus static, social cues elicit higher arousal ratings.
- Increasing the importance or personal relevance of the task to participants (e.g., by using faces or names of people in participants' social networks or connecting the outcomes to real-world social reward and rejection) might increase the likelihood of finding meaningful effects.
- Another potential explanation is that the high social anxiety group might have perceived the neutral face stimuli as more aversive... This potential explanation was not tested here, but could be examined empirically in a future study.
- Future studies that use more dynamic stimuli (e.g., video clips), socially anxious samples at different developmental stages (e.g., older adults), and diagnosed samples with more severe social avoidance, may provide additional insight into how social reinforcement learning relates to social anxiety and avoidance.
- Given the mixed results for accuracy across studies using slightly different populations and behavioral tasks, the current finding bears replication.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: social; context: none |
| Algorithmic | parametric; source+target |
| Neural | no imaging |

## Fields flagged low or medium confidence

- model_params: MEDIUM — group-level and individual-level parameter mean fitted values not numerically reported; only qualitative descriptions of posterior distributions provided
- social_param: MEDIUM — both α parameters are social by virtue of the task, but the paper does not explicitly designate them as "social parameters"
- wc_guidelines rule 8: MEDIUM — convergence diagnostics reported but no formal posterior predictive check; scored as Partial

## Task figure

![Task figure](../task_figures/a8286f527041f9a9a.jpg)

Automatically extracted from the paper PDF: the largest image on the page carrying the Figure 1 caption. Occasionally this is the wrong panel.

---

Study ID `a8286f527041f9a9a_s1` · [Open this study on the review website](../index.html#paper/beltzer2023a)
