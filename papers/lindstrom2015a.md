# Lindström et al. (2015), Study 1 of 4

**A clash of values: Fear-relevant stimuli can enhance or corrupt adaptive behavior through competition between Pavlovian and instrumental valuation systems**

Lindström, B., Golkar, A., & Olsson, A. (2015). A clash of values: Fear-relevant stimuli can enhance or corrupt adaptive behavior through competition between Pavlovian and instrumental valuation systems. *Emotion*, *15*(5), 668-676. http://dx.doi.org/10.1037/emo0000075

2015 · peer-reviewed journal · [DOI: 10.1037/emo0000075](https://doi.org/10.1037/emo0000075)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 4

Studies in this paper: Study 1 · [Study 2](lindstrom2015b.md) · [Study 3](lindstrom2015c.md) · [Study 4](lindstrom2015d.md)

Tags: behavioral, Healthy adults, Psychology

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** A fear-relevant social stimulus biases choice independently of what is being learned, so it improves behavior when it happens to be the cue worth avoiding and impairs behavior when it is not. The same stimulus property can be adaptive or maladaptive depending only on the structure of the environment.

**Research question (LLM generated):** Whether a threatening facial expression helps or hinders instrumental avoidance learning depending on whether it actually predicts harm.

**Study focus (LLM generated):** Instrumental avoidance learning with threatening versus happy facial expressions as the choice stimuli, testing whether a fear-relevant social stimulus enhances or corrupts adaptive behavior depending on its predictive reliability.

**Task description:** Two-choice instrumental task with probabilistic electric-shock reinforcement; 6 practice then 70 experimental trials with an unannounced contingency reversal at trial 35. Between-subjects: predictive reliability (reliable-to-unreliable vs unreliable-to-reliable); within-subjects: phase. p(shock) = .70 when the fear-relevant stimulus is the reliable predictor, .30 otherwise. Choice stimuli are two photographs of the SAME KDEF model (BM17) with threatening versus happy expressions, so expression rather than identity is manipulated.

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

**Agent constellation:** Individual (Pure individual instrumental avoidance learning task with fear-relevant stimuli (faces, snakes, guns) as image stimuli; no live social partner or target of any kind appears in the task across any of the four experiments, even though some stimulus categories (in-group/out-group faces) are socially themed content.)

**Topic (LLM generated):** Affective, moral and prosocial learning; Modulators and contexts of learning; Uncertainty and change; Social stimuli as reinforcers; Uncertainty and change [medium confidence]

**Agent goal:**

- Prediction: Predicting which of the two facial-expression stimuli currently predicts electric shock (p = .70 versus .30), and re-predicting after the unannounced reversal at trial 35.
- Evaluation: Assigning value to each choice option: the instrumentally learned action value of the threatening-face option is down-weighted at the moment of choice by a fitted Pavlovian term specific to the threatening expression.
- Action / policy: Choosing left or right arrow on each of 70 trials to select one of the two faces so as to minimize shocks, with the Pavlovian bias competing against the instrumental values.

**Partner type:** none (No social counterpart at any point. Faces appear only as choice stimuli in a solo instrumental avoidance task; the depicted model is a photograph, not an interaction partner.)

**Setting:** lab

**Stimuli:** Threatening and happy faces (KDEF), snakes and flowers (equalized images), guns and flowers, racial out-group and in-group faces (NimStim); electric shock as aversive reinforcement.

**Keywords:** fear, preparedness, reinforcement learning, Pavlovian, instrumental learning

### Main results and effect sizes

- Phase x Predictive Reliability interaction, chi-square(1) = 7.67, p < .01

**Effect sizes:**

- chi-square(1) = 7.67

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

**Study design:** experiment (reliability of fear-relevant stimuli as danger predictors (reliable vs unreliable) with mid-task contingency reversal; fear-stimulus category (snakes/threatening faces/guns/out-group faces))

**Field of study:** Psychology

**Method:** behavioral

**Population:** healthy adults (M=26)

**Sample size:** N = 42 (22 female), mean age 26. Powered a priori for Cohen's f approx .45-.50.

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Role of modeling:** outcome / biomarker (The estimated Pavlovian bias parameter was compared across the four fear-stimulus conditions (higher for guns/snakes than out-group faces) and correlated with participants' individual racial bias.)

**Code / repository:** not reported

**Limitations (from the paper):**

- Authors note: inability to identify validated Swedish scales for fear/negative attitudes toward threatening faces or guns, limiting individual difference analyses
- the relationship between individual differences in attitudes and Pavlovian parameter remains unknown for threatening faces and guns
- post-experiment ratings may be confounded by conditioning effects during the experiment
- comparison between ratings and experimental results could only be qualitative
- implicit racial bias (IAT) did not show the same pattern as explicit racial bias.

**Future directions (from the paper):**

- Unfortunately, we could not identify any validated scales in Swedish targeting fear/negative attitudes toward threatening faces or guns, so the relationship between individual differences in attitudes and the Pavlovian parameter remains unknown for these stimuli.
- The lack of a similar correlation for snakes hints that other, as yet unknown, factors may mediate the relationship between individual differences and behavior.
- These findings have implications for understanding how behavioral biases and phobias affect adaptive voluntary behavior.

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

Study ID `a6a9f8812b97f5a58_s1` · [Open this study on the review website](../index.html#paper/lindstrom2015a)
