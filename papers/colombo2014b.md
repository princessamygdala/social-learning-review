# Colombo et al. (2014), Study 2 of 2

**Benefits of social vs. non-social feedback on learning and generosity: Results from the Tipping Game**

Colombo, M., Stankevicius, A., & Series, P. (2014). Benefits of social vs. non-social feedback on learning and generosity: Results from the Tipping Game. *Frontiers in Psychology*, *5*, 1154. https://doi.org/10.3389/fpsyg.2014.01154

2014 · peer-reviewed journal · [DOI: 10.3389/fpsyg.2014.01154](https://doi.org/10.3389/fpsyg.2014.01154)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 2

Studies in this paper: [Study 1](colombo2014a.md) · Study 2

Tags: behavioral, Healthy adults, Psychology

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** The benefit of face-based feedback held even when the norm to be learned required tipping less than usual, which argues against explaining it as simple generosity, and it persisted when feedback was made more reliable. Social framing appears to change how readily people take up normative information rather than only shifting how much they give.

**Research question (LLM generated):** Whether the advantage of socially framed feedback for learning a tipping norm reflects learning rather than a general increase in generosity, and whether it depends on how hard the norm is to learn.

**Study focus (LLM generated):** Norm learning; social vs. non-social feedback effects on learning and generosity, with varying norm levels and feedback reliability.

**Task description:** Same Tipping Game as Experiment 1 but with 4 blocks instead of 3, including a block with a below-standard tipping norm (7%) and a block with more reliable feedback, designed to test whether social feedback effects are driven by generosity vs. learning and whether they depend on task difficulty.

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

**Agent constellation:** Individual (Experiment 2 uses the same design as Experiment 1 (static facial-expression vs. tick/cross feedback cues), with an added 4th block and a lower initial norm; no live other agent is involved.)

**Topic (LLM generated):** Norms, conformity and collective influence; Advice, instruction and communicated information; Affective, moral and prosocial learning; Modulators and contexts of learning; Uncertainty and change; Norm learning; Evaluative feedback from an agent; Prosocial and altruistic learning; Uncertainty and change

**Agent goal:**

- Prediction: Predicting whether a chosen tip will yield positive or negative feedback in each service state, under feedback that is unreliable in blocks 1-3 and highly reliable (95%/90%) in block 4.
- Evaluation: Weighing feedback value against the economic cost of tipping (w_out versus w_econ), the trade-off the paper uses to explain the social group's higher tipping.
- Action / policy: Choosing a tip percentage on each of 160 trials.
- Rule acquisition: Acquiring four successive tipping norms (23%, 7%, 23%, 50%) for good and bad service, including one that lies below participants' assumed standard.

**Partner type:** artificial (No interacting partner; the social counterpart exists only as a happy or angry JAFFE facial expression used as feedback, versus tick/cross in the non-social condition.)

**Setting:** lab

**Stimuli:** Restaurant bills (numerical), service quality labels (good/bad), facial expressions (happy/angry from JAFFE database) or tick/cross marks as feedback.

**Keywords:** social/non-social feedback, facial expressions, social norms, tipping behavior, associative learning

### Main results and effect sizes

- Main Results:
- Social feedback had significant effect on tipping in all 4 blocks (MANCOVA: Block 1 F(1,1597)=77.01, eta-p-squared=0.046; Block 2 F(1,1597)=8.11, eta-p-squared=0.005; Block 3 F(1,1597)=10.81, eta-p-squared=0.007; Block 4 F(1,1597)=117.13, eta-p-squared=0.068)
- Social group tipped more by 7.2%, 1.8%, 2.9%, and 10.6% closer to norm in blocks 1-4
- More participants displayed learning in social group (17/20) than non-social group (10/20)
- Significant difference in w_econ between groups (p=0.049, independent two-tailed t-test)

**Effect sizes:**

- Main Results:
- Social feedback had significant effect on tipping in all 4 blocks (MANCOVA: Block 1 F(1,1597)=77.01, eta-p-squared=0.046; Block 2 F(1,1597)=8.11, eta-p-squared=0.005; Block 3 F(1,1597)=10.81, eta-p-squared=0.007; Block 4 F(1,1597)=117.13, eta-p-squared=0.068)
- Social group tipped more by 7.2%, 1.8%, 2.9%, and 10.6% closer to norm in blocks 1-4
- More participants displayed learning in social group (17/20) than non-social group (10/20)
- Significant difference in w_econ between groups (p=0.049, independent two-tailed t-test)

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

- alpha (learning rate, 0 <= alpha <= 1): Social mean = 0.40, Non-social mean = 0.29
- tau (inverse temperature, positive): Social mean = 20.7, Non-social mean = 59.9
- w_out (outcome weight, 0 <= w_out <= w_max): Social mean = 5.68, Non-social mean = 4.51
- w_econ [S] (economic weight, 0 <= w_econ <= 10; sensitivity to economic cost of tipping): Social mean = 0.002, Non-social mean = 0.081

**Update rule (LLM generated):**

```text
Q(state, action)_new = Q(state, action)_old + α(reward − Q(state, action)_old) (Eq. 1, 'A model of the Tipping Game', p. 6); Reward = tanh(w_out r_out − w_econ r_econ) (Eq. 2, p. 6)
```

**Social term (LLM generated):**

```text
Reward = tanh(w_out r_out − w_econ r_econ) (Eq. 2, p. 6), where r_out is the positive (+1) or negative feedback received from the waiter (social group) or the computer (non-social group) and r_econ = Tip/Bill; social vs non-social feedback is a between-group manipulation, not a model term
```

**Social parameter(s):** w_econ -- economic weight parameter capturing sensitivity to the economic cost of tipping. Social feedback group showed significantly lower w_econ (p=0.049), indicating reduced sensitivity to economic costs and more generous tipping.

**Social parameter, fitted value:** w_econ = 0.002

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

**Key regions:** N/A (behavioral study only)

### Peak coordinates (MNI)

N/A (no neuroimaging)

## Study methodology, limitations and future directions

**Study design:** experiment (social vs. non-social feedback type (happy/angry faces vs. tick/cross marks), between-subjects)

**Field of study:** Psychology

**Method:** behavioral

**Population:** healthy adults

**Sample size:** N=40 (20 social condition, 20 non-social condition; 12 males total). University of Edinburgh students, all lived in UK 1+ year. No personality questionnaires administered in this experiment.

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Role of modeling:** outcome / biomarker (The economic weight w_econ differed by feedback condition: participants in the social (faces) group had lower w_econ (less sensitive to economic cost) than the non-social group.)

**Code / repository:** not reported

**Limitations (from the paper):**

- Same as Experiment 1 (limitations discussed in General Discussion covering both experiments).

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
| Algorithmic | parametric; source+target |
| Neural | no imaging |

## Fields flagged low or medium confidence

- `all_models_tested`: LOW confidence -- only one model described; unclear if authors tested alternative models and did not report them, or genuinely only fitted one model.
- `learning_mode` source type: MEDIUM confidence -- the feedback comes from the task/environment, not from a real social agent. In the social condition, faces serve as feedback stimuli but do not represent a real interacting person. Classified as "world" for source type.

## Task figure

![Task figure](../task_figures/ac7c0ebf911382402.jpg)

Automatically extracted from the paper PDF: the largest image on the page carrying the Figure 1 caption. Occasionally this is the wrong panel.

---

Study ID `ac7c0ebf911382402_s2` · [Open this study on the review website](../index.html#paper/colombo2014b)
