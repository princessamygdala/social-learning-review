# Lindström et al. (2015), Study 4 of 4

**A clash of values: Fear-relevant stimuli can enhance or corrupt adaptive behavior through competition between Pavlovian and instrumental valuation systems**

Lindström, B., Golkar, A., & Olsson, A. (2015). A clash of values: Fear-relevant stimuli can enhance or corrupt adaptive behavior through competition between Pavlovian and instrumental valuation systems. *Emotion*, *15*(5), 668-676. http://dx.doi.org/10.1037/emo0000075

2015 · peer-reviewed journal · [DOI: 10.1037/emo0000075](https://doi.org/10.1037/emo0000075)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 4

Studies in this paper: [Study 1](lindstrom2015a.md) · [Study 2](lindstrom2015b.md) · [Study 3](lindstrom2015c.md) · Study 4

Tags: behavioral, Healthy adults, Psychology

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** There was no bias on average; it emerged only in participants who reported more racial bias, and an implicit measure did not track it. Whether a social category functions as a threat cue during learning is a property of the individual learner's attitudes rather than a general effect of the category.

**Research question (LLM generated):** Whether racial outgroup faces bias instrumental avoidance learning, and whether this depends on the learner's own racial attitudes.

**Study focus (LLM generated):** Instrumental avoidance learning with racial out-group versus in-group faces as the choice stimuli, and whether explicit racial bias moderates the effect.

**Task description:** Two-choice instrumental task with probabilistic electric-shock reinforcement; 6 practice then 70 experimental trials with an unannounced contingency reversal at trial 35. Between-subjects: predictive reliability (reliable-to-unreliable vs unreliable-to-reliable); within-subjects: phase. p(shock) = .70 when the fear-relevant stimulus is the reliable predictor, .30 otherwise. Two male NimStim faces (actors 23 and 40), equally neutral in expression, differing in race.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | World; aversive outcome (electric shock) on chosen stimulus. Non-social. |
| Target (learns about) | Stimulus-action values (which stimulus to avoid). The stimuli themselves include social stimuli (faces) but the learning target is action selection, not social inference. |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | α, β, Pavlovian_i (stimulus-specific Pavlovian bias) |
| θ, social parameter | Pavlovian_i |
| Y, fit to | choice behavior |

## Computational level

**Players:** Single agent (participant), no social interaction partner. Four between-subjects experiments varying stimuli: Exp 1 (threatening vs. happy faces), Exp 2 (snakes vs. flowers), Exp 3 (guns vs. flowers), Exp 4 (out-group vs. in-group faces). Two additional independent rating samples.

**Agent constellation:** Individual

**Topic (LLM generated):** Groups, identity and social structure; Affective, moral and prosocial learning; Modulators and contexts of learning; Uncertainty and change; Prejudice and intergroup bias; Social stimuli as reinforcers; Uncertainty and change [medium confidence]

**Agent goal:**

- Prediction: Predicting which of the two faces (racial out-group versus in-group) currently predicts electric shock (p = .70 versus .30), and re-predicting after the unannounced reversal at trial 35.
- Evaluation: Assigning value to each choice option: the instrumental action value of the out-group face is down-weighted at choice by a fitted Pavlovian term whose magnitude tracks the participant's explicit racial bias.
- Action / policy: Choosing between the out-group and in-group face on each of 70 trials so as to minimize shocks.

**Partner type:** none (No social counterpart; the racial in-group and out-group faces are choice stimuli in a solo instrumental avoidance task, never interaction partners.)

**Setting:** lab

**Stimuli:** Threatening and happy faces (KDEF), snakes and flowers (equalized images), guns and flowers, racial out-group and in-group faces (NimStim); electric shock as aversive reinforcement.

**Keywords:** fear, preparedness, reinforcement learning, Pavlovian, instrumental learning

### Main results and effect sizes

- NO overall Phase x Predictive Reliability effect
- Phase x Predictive Reliability x Racial Bias, chi-square(1) = 3.91, p < .05: present above the sample mean on the Modern Racism Scale (n = 20), absent below it (n = 28)
- Race IAT showed no such pattern (p = .18)
- Explicit racial bias correlated with the fitted Pavlovian parameter (r = .30, p = .037, 95% CI [.017, .538])

**Effect sizes:**

- chi-square(1) = 3.91 (three-way); r = .30, 95% CI [.017, .538] (racial bias x Pavlovian parameter)

### Source and target

| Role | Coded value |
|---|---|
| Source type | world [non-social] |
| Source content | outcome (electric shock; aversive reinforcement) [non-social] |
| Target type | world (stimulus-action values) [non-social] |
| Target content | action/policy (which stimulus to select to avoid shock) [non-social] |

## Algorithmic level

**Winning model:** Stimulus-bias Q-learning model (Q-learning with Pavlovian bias parameter; 3 params: alpha, beta, Pavlovian_i)

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Rescorla-Wagner

**Class:** Prediction error learning with Pavlovian-instrumental competition

**MB / MF / Bayesian:** MF

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- alpha (learning rate): determines how much prediction error updates action value. Mean fitted value not reported in main text.
- beta (noise/temperature parameter): softmax inverse temperature. Mean fitted value not reported in main text.
- Pavlovian_i [S]: stimulus-specific Pavlovian bias parameter that down-weights instrumental value of the fear-relevant stimulus at choice. Mean fitted values by stimulus type shown in Figure 4 (approximate from figure: guns ~0.25, snakes ~0.24, threatening faces ~0.15, out-group faces ~0.10).

**Update rule (LLM generated):**

```text
Q_Fear-relevant(t + 1) = Q_Fear-relevant(t) + α ∗ (R_Fear-relevant(t) − Q_Fear-relevant(t)) (Results, 'Characterizing the Pavlovian Influence of Fear-Relevant Stimuli', Eq. 1)
```

**Social term (LLM generated):**

```text
P_Fear-relevant(t) = e^{(Q_Fear-relevant(t) − Pavlovian_i)/β} / (e^{(Q_Fear-relevant(t) − Pavlovian_i)/β} + e^{Q_Neutral(t)/β}) (Eq. 2; Pavlovian_i = stimulus-specific Pavlovian bias, estimated for social fear-relevant stimuli, i.e. threatening faces and out-group faces, as well as snakes and guns)
```

**Social parameter(s):** Pavlovian_i [S] -- captures the magnitude of Pavlovian bias elicited by fear-relevant stimuli, including social stimuli (threatening faces, out-group faces). Higher values indicate stronger Pavlovian avoidance bias.

**Social parameter, fitted value:** Pavlovian_i

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| No-bias model (standard Q-learning) | Q-learning | 2 | AIC |
| Stimulus-bias model | Q-learning + Pavlovian bias | 3 | AIC |
| Changing-bias model | Q-learning + learnable Pavlovian bias | unknown (likely 3-4) | AIC |
| Learning Bias 1 | Q-learning + enhanced learning rate | unknown | AIC |
| Learning Bias 2 | Q-learning + enhanced learning rate (variant) | unknown | AIC |

**Comparison metric:** AIC (compared via paired-samples t-tests on individual AIC values)

**Fitting method:** individual-level-fit (maximum-likelihood estimation per participant)

**Fitted data:** choice behavior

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
| 8. Validate the winning model | No |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | Partial |

## Study methodology, limitations and future directions

**Field of study:** Psychology

**Method:** behavioral

**Population:** healthy adults (M=26)

**Sample size:** N = 48 (34 female), mean age 26. Deliberately larger, because larger individual differences and a smaller average effect were predicted.

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Code / repository:** not reported

**Limitations (from the paper):**

- Authors note: inability to identify validated Swedish scales for fear/negative attitudes toward threatening faces or guns, limiting individual difference analyses
- the relationship between individual differences in attitudes and Pavlovian parameter remains unknown for threatening faces and guns
- post-experiment ratings may be confounded by conditioning effects during the experiment
- comparison between ratings and experimental results could only be qualitative
- implicit racial bias (IAT) did not show the same pattern as explicit racial bias.

**Future directions (from the paper):**

None recorded.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: none; target: social; context: social |
| Algorithmic | parametric; target |
| Neural | no imaging |

## Fields flagged low or medium confidence

- all_models_tested: MEDIUM -- alternative model details (n_params, exact formulas) only in inaccessible OSMs
- model_params (mean fitted values for alpha, beta): LOW -- not reported in main text; may be in OSMs
- wc_guidelines rules 3, 5, 6, 8: MEDIUM -- cannot confirm presence/absence in supplement
- Pavlovian parameter mean values by stimulus: MEDIUM -- estimated from Figure 4, not tabulated in main text

## Task figure

![Task figure](../task_figures/a6a9f8812b97f5a58.jpg)

Automatically extracted from the paper PDF: the largest image on the page carrying the Figure 1 caption. Occasionally this is the wrong panel.

---

Study ID `a6a9f8812b97f5a58_s4` · [Open this study on the review website](../index.html#paper/lindstrom2015d)
