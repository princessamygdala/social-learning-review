# Colombo et al. (2014), Study 1 of 2

**Benefits of social vs. non-social feedback on learning and generosity: Results from the Tipping Game**

Colombo, M., Stankevicius, A., & Series, P. (2014). Benefits of social vs. non-social feedback on learning and generosity: Results from the Tipping Game. *Frontiers in Psychology*, *5*, 1154. https://doi.org/10.3389/fpsyg.2014.01154

2014 · peer-reviewed journal · [DOI: 10.3389/fpsyg.2014.01154](https://doi.org/10.3389/fpsyg.2014.01154)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 2

Studies in this paper: Study 1 · [Study 2](colombo2014b.md)

Tags: behavioral, Healthy adults, Psychology

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Presenting the same information as a facial reaction rather than an abstract symbol brought people somewhat closer to the underlying norm and made more of them learn at all, indicating that the social packaging of feedback matters and not only its informational content. The authors themselves note the differences were small, so this should be read as a modest effect.

**Research question (LLM generated):** Whether feedback that looks social, such as a face reacting to your behavior, teaches an unfamiliar social norm better than equivalent nonsocial feedback.

**Study focus (LLM generated):** Norm learning; social vs. non-social feedback effects on associative learning of a tipping norm.

**Task description:** Participants played a "Tipping Game" where they imagined being diners in an unfamiliar country. On each trial, they saw the quality of service (good/bad), received a bill, chose a tip percentage (0-100%), and received probabilistic positive or negative feedback (happy/angry face or tick/cross) indicating whether their tip was above or below the underlying social norm.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | World; probabilistic positive/negative feedback on tipping action (social: facial expressions; non-social: tick/cross marks). |
| Target (learns about) | Social norm of tipping (what percentage to tip given service quality). |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | α (learning rate), τ (inverse temperature), w_out (outcome weight), w_econ (economic weight) |
| θ, social parameter | w_econ |
| Y, fit to | choice behavior |

## Computational level

**Players:** Single agent (participant), no interactive partner (feedback from task environment).

**Agent constellation:** Individual ('Social' feedback consists of static facial-expression images (happy/angry face pictures) used as reward/punishment cues, not a live interactive agent. There is no other live agent whose choices are observed or who responds to the participant - the task is single-agent reinforcement learning with socially-themed feedback stimuli.)

**Topic (LLM generated):** Norms, conformity and collective influence; Advice, instruction and communicated information; Affective, moral and prosocial learning; Modulators and contexts of learning; Uncertainty and change; Norm learning; Evaluative feedback from an agent; Prosocial and altruistic learning; Uncertainty and change

**Agent goal:**

- Prediction: Predicting whether a given tip percentage in a given service state will draw positive rather than negative feedback, given probabilistic feedback contingencies (e.g. 80% positive when tip is at or above the norm after good service).
- Evaluation: Trading off the value of positive feedback (weight w_out) against the economic cost of the tip (weight w_econ) in the Q-value of each state-action pair; the social-feedback group's greater generosity is modeled as a lower w_econ.
- Action / policy: Selecting a tip percentage from 0-100% on each trial, via a softmax over the 101 possible actions in each of the two service states.
- Rule acquisition: Acquiring the underlying tipping norm (23% in blocks 1 and 3, 50% in block 2) separately for good and bad service, and revising it when it changes between blocks.

**Partner type:** artificial (No interacting partner. In the social condition the counterpart is present only as a static grayscale JAFFE facial expression (happy or angry) delivered as feedback; in the non-social condition it is a tick or cross. Participants were told the monetary units were fictional and that no actual person would benefit from their tips.)

**Setting:** lab

**Stimuli:** Restaurant bills (numerical), service quality labels (good/bad), facial expressions (happy/angry from JAFFE database) or tick/cross marks as feedback.

**Keywords:** social/non-social feedback, facial expressions, social norms, tipping behavior, associative learning

### Main results and effect sizes

- Main Results:
- Social feedback led to significantly higher tipping than non-social feedback in blocks 2 and 3 (MANCOVA: Block 2 F(1,1557)=20.53, eta-p-squared=0.013; Block 3 F(1,1557)=5.65, eta-p-squared=0.004)
- Block 1 difference was not significant (F(1,1557)=2.53, eta-p-squared=0.002)
- More participants displayed learning in the social group (12/20) than the non-social group (7/19)
- Social group tipped more by 1%, 4.9%, and 8.2% closer to the norm in blocks 1, 2, and 3 respectively
- Significant difference in economic weight parameter w_econ between groups (p=0.019, independent two-tailed t-test)
- Effect sizes were small (authors' own assessment)

**Effect sizes:**

- Main Results:
- Social feedback led to significantly higher tipping than non-social feedback in blocks 2 and 3 (MANCOVA: Block 2 F(1,1557)=20.53, eta-p-squared=0.013; Block 3 F(1,1557)=5.65, eta-p-squared=0.004)
- Block 1 difference was not significant (F(1,1557)=2.53, eta-p-squared=0.002)
- More participants displayed learning in the social group (12/20) than the non-social group (7/19)
- Social group tipped more by 1%, 4.9%, and 8.2% closer to the norm in blocks 1, 2, and 3 respectively
- Significant difference in economic weight parameter w_econ between groups (p=0.019, independent two-tailed t-test)
- Effect sizes were small (authors' own assessment)

### Source and target

| Role | Coded value |
|---|---|
| Source type | world (feedback from environment/task) [social in social condition; non-social in non-social condition] |
| Source content | outcome (positive or negative feedback signal) [non-social] |
| Target type | world (social norm) [social] |
| Target content | state (social norm of tipping -- what percentage to tip) [social] |

## Algorithmic level

**Winning model:** Rescorla-Wagner with modified reward signal: Q-learning with softmax action selection; reward = tanh(w_out * r_out - w_econ * r_econ); 4 parameters: alpha, tau, w_out, w_econ.

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Rescorla-Wagner

**Class:** prediction error learning

**MB / MF / Bayesian:** MF

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- alpha (learning rate, 0 <= alpha <= 1): Social mean = 0.24, Non-social mean = 0.20
- tau (inverse temperature, positive): Social mean = 93.2, Non-social mean = 78.8
- w_out (outcome weight, 0 <= w_out <= w_max): Social mean = 4.43, Non-social mean = 3.82
- w_econ [S] (economic weight, 0 <= w_econ <= 10; sensitivity to economic cost of tipping): Social mean = 0.004, Non-social mean = 0.038

**Update rule (LLM generated):**

```text
Q(state, action)_new = Q(state, action)_old + α(reward − Q(state, action)_old) (1); Reward = tanh(w_out r_out − w_econ r_econ) (2); p(action|state) = exp(τQ(state, action)) / Σ_{i=1}^{N} exp(τQ(state, action_i)) (3) (Modeling section, 'Model', p. 7 of the Frontiers article)
```

**Social term (LLM generated):**

```text
No separate social parameter: r_out is the feedback received (positive feedback magnitude 1, negative feedback magnitude −1), which is a happy or angry face in the social group and a conventional mark in the non-social group; the group difference is tested on the fitted economic weight w_econ in Reward = tanh(w_out r_out − w_econ r_econ) (2) (Modeling results, p. 7 and Table 6)
```

**Social parameter(s):** w_econ -- economic weight parameter capturing sensitivity to the economic cost of tipping. Lower values indicate less concern about spending money on tips (more generous). The significant difference in w_econ between social and non-social groups (p=0.019) was the key finding: social feedback reduced sensitivity to economic costs.

**Social parameter, fitted value:** w_econ = 0.004

### Model comparison

- [{"name": "Rescorla-Wagner with economic/outcome weights", "family": "Rescorla-Wagner", "n_params": 4, "metric": "maximum likelihood"}]
- Note: Only one model was tested. No model comparison was performed.

**Comparison metric:** N/A -- only one model tested; maximum likelihood used for fitting.

**Fitting method:** individual-level-fit (MLE fitted to each participant individually)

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
| 8. Validate the winning model | No |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | Partial |

## Implementation level

**fMRI model type:** none

**Analysis type:** N/A

**Key regions:** N/A (behavioral study only; authors suggest future fMRI work to examine striatal dopamine system and mentalizing networks)

### Peak coordinates (MNI)

N/A (no neuroimaging)

## Study methodology, limitations and future directions

**Study design:** experiment (social vs. non-social feedback type (happy/angry faces vs. tick/cross marks), between-subjects)

**Field of study:** Psychology

**Method:** behavioral

**Population:** healthy adults

**Sample size:** N=40 (20 social condition [7 females], 20 non-social condition [10 females]); 1 excluded from non-social condition for not understanding the task; final N=39. University of Edinburgh students, all lived in UK 1+ year.

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Role of modeling:** outcome / biomarker (The economic weight w_econ differed by feedback condition: participants in the social (faces) group had lower w_econ (less sensitive to economic cost) than the non-social group.)

**Code / repository:** not reported

**Limitations (from the paper):**

- Some neurodevelopmental disorders, including autism, Asperger syndrome and schizophrenia, are known to affect the relative power of social vs. non-social feedback"
- "previous experiments suggest that males and females process some types of social reward differently" and personality traits were not fully measured in Experiment 2
- "the feedback structure made the learning task especially hard" due to high noise in state-action-reward mapping and feedback reliability being independent of distance from norm
- "the stimuli that we used in the social condition of our task did not help us to determine whether the behavioral effects we observed depended on social rather than on only the emotional dimension of facial expressions.

**Future directions (from the paper):**

- One question for further research is whether a domain general, dopamine-based reinforcement learning mechanism can be sufficient for the acquisition of social norms
- examining results from the Tipping Game task using fMRI can be one way to make progress on that question.
- The issues remain to what extent gender differences in reward processing are associated with differences in social learning and decision-making, and how the social dysfunctions observed in people with certain neurodevelopmental disorders is linked to a specific deficit in the processing of social feedback.
- It remains a question for further research how exactly social decision-making and learning are affected by the uncertainty of feedback information.
- In order to identify the role of emotional cues alone, in contrast to facial expressions, on participants' learning and social decision-making, a third condition for our task may employ emotional, non-social reward.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: none; target: not coded; context: partly |
| Algorithmic | general; source+target |
| Neural | no imaging |

## Fields flagged low or medium confidence

- `all_models_tested`: LOW confidence -- only one model described; unclear if authors tested alternative models and did not report them, or genuinely only fitted one model.
- `learning_mode` source type: MEDIUM confidence -- the feedback comes from the task/environment, not from a real social agent. In the social condition, faces serve as feedback stimuli but do not represent a real interacting person. Classified as "world" for source type.

## Task figure

![Task figure](../task_figures/ac7c0ebf911382402.jpg)

Automatically extracted from the paper PDF: the largest image on the page carrying the Figure 1 caption. Occasionally this is the wrong panel.

---

Study ID `ac7c0ebf911382402_s1` · [Open this study on the review website](../index.html#paper/colombo2014a)
