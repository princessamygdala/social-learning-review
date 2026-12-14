# Fineberg et al. (2018)

**Differential valuation and learning from social and nonsocial cues in borderline personality disorder**

Fineberg, S. K., Leavitt, J., Stahl, D. S., Kronemer, S., Landry, C. D., Alexander-Bloch, A., Hunt, L. T., & Corlett, P. R. (2018). Differential valuation and learning from social and nonsocial cues in borderline personality disorder. *Biological Psychiatry*, *84*(12), 838–845.

2018 · peer-reviewed journal · [DOI: 10.1016/j.biopsych.2018.05.020](https://doi.org/10.1016/j.biopsych.2018.05.020)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 3

Tags: behavioral, Clinical or lesion, Psychiatry / Computational psychiatry

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Patients weighted both the confederate's advice and the nonsocial reward cues more heavily than controls did, yet adjusted their learning rate less when either source became volatile, and remained slower to learn about the adviser throughout. The pattern reads less as a specifically social abnormality than as an inflexible allocation of learning across social and nonsocial sources alike.

**Research question (LLM generated):** Whether borderline personality disorder involves an over-reliance on social information and a failure to adjust learning when the environment becomes unstable.

**Study focus (LLM generated):** Social and nonsocial cue valuation and learning under volatility in borderline personality disorder (BPD). Examining how BPD patients differentially weight social versus nonsocial cues and how learning rates respond to changes in reward volatility.

**Task description:** On each of 290 trials, participants chose between a green and blue card, guided by point values, nonsocial cue reward probabilities, and advice from a confederate (actually computer-controlled). Social and nonsocial reward probabilities and volatility varied orthogonally across the task (the Social Valuation Task; Behrens et al., 2008).

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Other (confederate advice; social) and world (color reward feedback; non-social) |
| Target (learns about) | World (reward contingencies of color cues) and other (trustworthiness of confederate's advice) |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | A (learning rate), τ (inverse temperature) |
| Y, fit to | Choice behavior |

## Computational level

**Players:** Single agent (participant), single target (confederate partner; actually computer-controlled)

**Agent constellation:** Dyadic-observation (Single confederate gives advice across 290 trials with pre-programmed, experimenter-controlled contingencies (Social Valuation Task); the confederate does not adapt to or respond to the participant's choices, so there is no live reciprocal exchange.)

**Topic (LLM generated):** Advice, instruction and communicated information; Modulators and contexts of learning; Uncertainty and change; Source credibility and expertise; Social cue integration; Uncertainty and change

**Agent goal:**

- Prediction: Predicting whether the green or the blue card will be rewarded on the current trial from the recent nonsocial outcome history.
- Inference: Inferring how reliable the confederate's current advice is, including whether recent betrayals (incorrect advice) should lead to refusing the advice.
- Evaluation: Combining point magnitude (difference between green and blue points), nonsocial reward probability and advice into a single value for each card choice.
- Action / policy: Choosing green or blue on each of 290 trials.

**Partner type:** artificial (A trained female confederate was physically present and performed a demonstration task as cover, but the advice stream was computer-controlled on a fixed contingency schedule, and the deception was disclosed at debriefing.)

**Setting:** lab

**Stimuli:** Colored cards (green/blue) with point values, binary advice from confederate, reward feedback

**Keywords:** Associative learning, Borderline personality disorder, Computational psychiatry, Prediction error, Social cognition, Trust

### Main results and effect sizes

- BPD subjects weighted social cues more heavily than control subjects: social reward probability (likelihood ratio chi-square = -5.98, p = .015, group coefficient = 0.12)
- BPD subjects weighted nonsocial cues more heavily: reward probability (likelihood ratio chi-square = -4.03, p = .045, group coefficient = 0.11)
- Blunted learning rate response to nonsocial volatility in BPD (group x condition interaction: F(1,41) = 19.78, p < .001)
- Blunted learning rate response to social volatility in BPD (group x condition interaction: F(2,40) = 5.81, p < .01)
- BPD subjects showed slower social learning across all phases (stable reliable t = 4.02, p < .001; volatile t = 2.90, p < .01; stable misleading t = 3.44, p < .005)
- BPD subjects mentioned confederate more in debriefing (mean BPD = 11.60 vs. control = 4.77; t(21) = -2.67, p = .01)
- Time x group interaction for self-referential language (F = 6.16, p = .02)

**Effect sizes:**

- BPD subjects weighted social cues more heavily than control subjects: social reward probability (likelihood ratio chi-square = -5.98, p = .015, group coefficient = 0.12)
- BPD subjects weighted nonsocial cues more heavily: reward probability (likelihood ratio chi-square = -4.03, p = .045, group coefficient = 0.11)
- Blunted learning rate response to nonsocial volatility in BPD (group x condition interaction: F(1,41) = 19.78, p < .001)
- Blunted learning rate response to social volatility in BPD (group x condition interaction: F(2,40) = 5.81, p < .01)
- BPD subjects showed slower social learning across all phases (stable reliable t = 4.02, p < .001; volatile t = 2.90, p < .01; stable misleading t = 3.44, p < .005)
- BPD subjects mentioned confederate more in debriefing (mean BPD = 11.60 vs. control = 4.77; t(21) = -2.67, p = .01)
- Time x group interaction for self-referential language (F = 6.16, p = .02)

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (confederate game partner) [social] |
| Source content | action/policy (advice about which color to pick) [social] |
| Target type | world [non-social] |
| Target content | state (reward probability of color cues) [non-social] |

## Algorithmic level

**Winning model:** Rescorla-Wagner (delta rule): V(t+1) = V(t) + A * (R(t) - V(t)), with learning rate A and inverse temperature tau, fit separately per phase/cue type using hBayesDM bandit2arm_delta. Additionally, mixed-effects logistic regression models compared cue weighting using Bayes-optimal probability and volatility values from Behrens et al. (2007).

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Rescorla-Wagner

**Class:** Prediction error learning (RW); regression-based cue weighting analysis

**MB / MF / Bayesian:** MF

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- A (learning rate): estimated per subject per phase via hierarchical Bayesian fitting. No single mean reported; plotted in Figure 5. [No social marker — same parameter applied to both social and nonsocial cue phases separately]
- tau (inverse temperature): sensitivity to expected value differences. No mean reported.

**Update rule (LLM generated):**

```text
V(t+1) = V(t) + A * (R(t) − V(t)) (Supplemental Methods, 'Learning model'; hBayesDM bandit2arm_delta; V only updated for the chosen option; softmax with inverse temperature Tau)
```

**Social parameter(s):** No explicitly social parameter. The social dimension is captured by fitting the RW model separately to social vs. nonsocial cue phases rather than through a dedicated social parameter.

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| RW delta (bandit2arm_delta) | Rescorla-Wagner | 2 | hierarchical Bayesian fitting (hBayesDM) |
| Mixed-effects logistic regression (full: group x predictor) | logistic regression | varies | likelihood ratio chi-square |
| Mixed-effects logistic regression (reduced: no interaction) | logistic regression | varies | likelihood ratio chi-square |
| Mixed-effects logistic regression (further reduced: no group) | logistic regression | varies | likelihood ratio chi-square |
| Mixed-effects logistic regression (null: random effects only) | logistic regression | varies | likelihood ratio chi-square |

**Comparison metric:** Likelihood ratio chi-square tests (for regression models). Hierarchical Bayesian estimation (for RW model — no formal model comparison between alternative computational models).

**Fitting method:** Individual-level fit (hierarchical Bayesian via hBayesDM for RW); group-level mixed-effects regression for cue weighting.

**Fitted data:** Choice behavior

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | Partial |
| 3. Simulate, simulate, simulate | No |
| 4. Fit the parameters | Yes |
| 5. Check parameter recovery | No |
| 6. Check model recovery | No |
| 7. Fit real data and compare models | No |
| 8. Validate the winning model | No |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | Partial |

## Study methodology, limitations and future directions

**Study design:** experiment (within-task volatility phases (stable vs volatile) and cue type (social advice vs nonsocial card cues) in the Social Valuation Task; BPD vs control group comparison)

**Field of study:** Psychiatry / Computational psychiatry

**Method:** Behavioral

**Population:** clinical (18–63)

**Sample size:** N = 43 (23 control, 20 BPD); all female; ages 18–63

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Role of modeling:** outcome / biomarker (Learning rates were compared by group and volatility phase; BPD subjects showed a blunted increase in learning rate to both social and nonsocial volatility and slower social learning, while weighting social cues more heavily.)

**Code / repository:** not reported

**Limitations (from the paper):**

- Sample is small and all female, cannot generalize to men
- symptomatic patient group precludes dimensional analysis of symptom burden on behavior
- did not test relationship of task behavior to emotional state via self-reports or physiological arousal
- task does not meet criteria for an "engaged" task per Schilbach et al.
- modeling approach uses mixed-effects regression compared to ideal Bayesian observer rather than individual-level hierarchical model
- future work should use HGF for subject-specific estimates.

**Future directions (from the paper):**

- Future work could model prior beliefs about social and nonsocial cues to test our hypothesis that people with BPD assume higher baseline volatility.
- To examine changes in task behavior over time... we will need interactive tasks that do not rely on deception and are more likely to work in repeated measures.
- Future work should also examine social learning in BPD in settings that engage more realistic, and real-world, relationships.
- Future work will benefit from a larger sample with psychopathology control groups (depression, anxiety, and posttraumatic stress disorder) or a dimensional approach with subjects who vary in intensity of core symptoms.
- Modeling patient behavior using the hierarchical Gaussian filter may also detect subtler between-group differences.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: partly; target: partly; context: partly |
| Algorithmic | general; source+context |
| Neural | no imaging |

## Fields flagged low or medium confidence

- `model_params`: MEDIUM — exact mean fitted values for learning rate and tau not reported numerically (only plotted in figures)
- `social_param`: MEDIUM — no explicitly social parameter; social dimension captured by separate fitting per cue type
- `winning_model`: MEDIUM — the paper uses two complementary approaches (RW for learning rates, mixed-effects regression for cue weighting) rather than a single winning model

---

Study ID `a0b81277f606fe157_s1` · [Open this study on the review website](../index.html#paper/fineberg2018a)
