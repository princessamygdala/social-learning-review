# Cisler et al. (2019)

**Differential roles of the salience network during prediction error encoding and facial emotion processing among female adolescent assault victims**

Cisler, J. M., Esbensen, K., Sellnow, K., Ross, M., Weaver, S., Sartin-Tarm, A., Herringa, R. J., & Kilts, C. D. (2019). Differential roles of the salience network during prediction error encoding and facial emotion processing among female adolescent assault victims. *Biological Psychiatry: Cognitive Neuroscience and Neuroimaging, 4*(4), 371–380.

2019 · peer-reviewed journal · [DOI: 10.1016/j.bpsc.2018.08.014](https://doi.org/10.1016/j.bpsc.2018.08.014)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: none

Tags: fMRI · neural, Adolescents, Psychiatry / Computational psychiatry, Neuroscience

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Greater assault exposure went with weaker salience network encoding of worse-than-expected outcomes, most clearly in the version of the task using faces, while the same network responded more strongly to fearful faces. The pattern suggests trauma shifts salience resources away from learning about outcomes and toward reacting to social threat, and it was unrelated to current symptom severity.

**Research question (LLM generated):** Whether early-life assault exposure alters prediction error signaling in the salience network, and whether it does so differently for social and nonsocial learning.

**Study focus (LLM generated):** Reinforcement learning and prediction error encoding in trauma-exposed adolescents; comparing salience network engagement during social vs. nonsocial RL tasks and facial emotion processing as a function of early-life assault exposure severity.

**Task description:** Participants completed two three-armed bandit RL tasks (one social with face stimuli, one nonsocial with house stimuli) where they chose among three options with differing reward probabilities (80%, 50%, 20%) that switched every 30 trials (90 trials total), plus a facial emotion processing task with neutral/fearful faces.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | World/other; monetary reward outcomes from chosen option (social: mock person's return; nonsocial: house outcome) |
| Target (learns about) | Stimulus value; expected reward probability of each option (social: trustworthiness/return probability of mock people; nonsocial: reward probability of houses) |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | alpha_pos (learning rate, positive PE), alpha_neg (learning rate, negative PE), β (softmax exploration) |
| Y, fit to | Choice behavior |

## Computational level

**Players:** Single agent (participant), multi-target (3 mock people in social task; 3 houses in nonsocial task)

**Agent constellation:** Group (Social RL task is a three-armed bandit where the 'mock people' are static images functioning as choice options with fixed reward probabilities (as in the nonsocial house-stimuli version); there is no live exchange or responsive agent, so this is coded as Individual despite socially-framed stimuli.)

**Topic (LLM generated):** Mentalizing and social inference; Modulators and contexts of learning; Uncertainty and change; Trust and trustworthiness; Uncertainty and change [medium confidence]

**Agent goal:**

- Prediction: Predicting whether the chosen mock person will return \$20 or \$0 on the investment (or whether the chosen house will be open or locked), generating the positive and negative prediction errors that were the main neural regressors.
- Evaluation: Tracking the expected value of each of the three arms (mock person or house) via a Rescorla-Wagner update with a softmax choice rule, across contingency switches every 30 trials.

**Partner type:** artificial (Three mock people displaying neutral facial expressions, whose returns were generated from preset probabilities (80%, 50%, 20%); no real counterpart. The parallel non-social version replaced them with three houses.)

**Setting:** lab

**Stimuli:** Neutral faces (social RL task), houses (nonsocial RL task), monetary outcomes (\$20 or \$0); fearful and neutral facial expressions (FEP task)

**Keywords:** Adolescence, Early-life trauma, Emotion, Prediction errors, PTSD, Salience network

### Main results and effect sizes

- Assault-exposure severity x task (RL vs. FEP) interaction on SN activity (t = 3.56, p < .001, Bonferroni-corrected p = .007)
- Weakened SN encoding of negative PEs with assault severity: main effect (t = −3.50, p < .001)
- Social RL task: weakened SN encoding of negative PEs (t = −3.86, p < .001)
- Nonsocial RL task: weakened SN encoding of negative PEs (t = −1.74, p = .09)
- FEP: group x facial expression x duration interaction (t = 2.57, p = .011); greater SN response to overt fear in severe assault group (t = 2.09, p = .039)
- CTQ corroborative: weakened SN PE encoding (t = −2.27, p = .026); greater SN FEP response (t = 2.18, p = .03)
- SN vs. FS network opposing engagement during FEP (assault severity x network interaction: t(436) = 2.81, p = .005)
- Strong negative relationship between SN and FS network during FEP (t(225) = −4.53, p < .001)
- No relationship between PTSD symptom severity and SN PE encoding or FEP (all p > .6)

**Effect sizes:**

- Assault-exposure severity x task (RL vs. FEP) interaction on SN activity (t = 3.56, p < .001, Bonferroni-corrected p = .007)
- Weakened SN encoding of negative PEs with assault severity: main effect (t = −3.50, p < .001)
- Social RL task: weakened SN encoding of negative PEs (t = −3.86, p < .001)
- Nonsocial RL task: weakened SN encoding of negative PEs (t = −1.74, p = .09)
- FEP: group x facial expression x duration interaction (t = 2.57, p = .011); greater SN response to overt fear in severe assault group (t = 2.09, p = .039)
- CTQ corroborative: weakened SN PE encoding (t = −2.27, p = .026); greater SN FEP response (t = 2.18, p = .03)
- SN vs. FS network opposing engagement during FEP (assault severity x network interaction: t(436) = 2.81, p = .005)
- Strong negative relationship between SN and FS network during FEP (t(225) = −4.53, p < .001)
- No relationship between PTSD symptom severity and SN PE encoding or FEP (all p > .6)

### Source and target

| Role | Coded value |
|---|---|
| Source type | world (monetary outcomes delivered by mock people or houses) [non-social in nonsocial task; social in social task] |
| Source content | outcome (monetary reward: \$20 or \$0) [non-social] |
| Target type | other (mock people) / world (houses) [social in social task; non-social in nonsocial task] |
| Target content | stimulus value (probability of positive return) [non-social] |

## Algorithmic level

**Winning model:** Risk-sensitive anticorrelated Rescorla-Wagner (A+RS+): V(t+1) = V(t) + δ × α, with separate learning rates for positive and negative PEs (risk-sensitive), updates unchosen options in opposite direction (anticorrelated). Softmax decision rule with exploration/exploitation parameter β.

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Rescorla-Wagner

**Class:** Prediction error learning

**MB / MF / Bayesian:** MF

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- α (learning rate, 0–1) — controls speed of value updating
- For RS+ models: separate α_pos (learning rate for positive PEs) and α_neg (learning rate for negative PEs) [S — in social task context]
- β (softmax exploration/exploitation parameter)
- δ (prediction error = outcome − expected value)
- Anticorrelation: unchosen option values updated in opposite direction

**Update rule (LLM generated):**

```text
V_{t+1} = V_t + δ * α, where V refers to expected value of a chosen action, δ is a prediction error (outcome_t − V_t), and α is a learning rate that ranges from 0-1 [Methods, 'Reinforcement Learning' (main text p. 373) and Supplement 'Reinforcement Learning Model Fitting': 'V t+1 = V t + δ * α']; the winning A+RS+ variant uses a separate α for positive and negative δ and updates the unchosen option in the opposite direction (described in words only, Supplement)
```

**Social parameter(s):** No explicitly social parameter; however, separate tasks (social vs. nonsocial) use same model, and the paper examines differential neural encoding of PEs across social vs. nonsocial contexts.

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| A−RS− | Rescorla-Wagner | 2 | AIC, log-likelihood |
| A−RS+ | Rescorla-Wagner (risk-sensitive) | 3 | AIC, log-likelihood |
| A+RS− | Rescorla-Wagner (anticorrelated) | 2 | AIC, log-likelihood |
| A+RS+ | Rescorla-Wagner (risk-sensitive, anticorrelated) | 3 | AIC, log-likelihood |

**Comparison metric:** AIC and log-likelihood

**Fitting method:** Group-level fit (mean sample parameters used for fMRI analyses) (HIGH — stated: "best-fitting model for the group were carried forward to the functional MRI analyses using mean sample parameters")

**Fitted data:** Choice behavior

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
| 10. Report results transparently | No |

## Implementation level

**fMRI model type:** Model-based fMRI (parametric regressors) via ICA time-course regression — network time courses regressed onto design matrices with parametric modulation by signed PEs (outcome phase) and expected value V (anticipation and decision phases).

**Analysis type:** N/A for standard voxel-wise analysis — ICA-based network analysis (component-level, not voxel-level). Could be considered whole-brain in the sense that ICA was applied to the entire brain volume.

**Contrasts:**

- Signed PE parametric modulation of SN during RL outcome phase (social and nonsocial)
- Expected value (V) parametric modulation during anticipation and decision phases
- FEP: fear vs. neutral × overt vs. covert factorial
- Assault severity × task (RL vs. FEP) interaction
- SN vs. FS network engagement during FEP

**Key regions:** NAcc, caudate, striatum, dACC, ACC, insula, AI, FFA

### Peak coordinates (MNI)

Unavailable — not in main text or supplement. The study used ICA to identify networks rather than voxel-wise analyses, so peak coordinates for the salience network component are not reported as standard MNI coordinates in the main text. Supplement not accessible.

## Study methodology, limitations and future directions

**Study design:** observational

**Field of study:** Psychiatry / Computational psychiatry, Neuroscience

**Method:** fMRI

**Population:** adolescents (11–17)

**Sample size:** N = 60 (30 assault-exposed girls, 30 healthy comparison girls); ages 11–17 years; imaging analyses based on N = 57 (3 excluded for motion/technical error).

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Role of modeling:** outcome / biomarker (Model-derived salience-network encoding of negative PEs decreased with (measured, non-manipulated) assault-exposure severity, most robustly for the social RL task; behavioral learning-rate and softmax-β parameters did not differ significantly by assault severity.)

**Code / repository:** not reported

**Limitations (from the paper):**

- Limited to adolescent girls, generalization to boys not warranted
- possible heterogeneity due to site differences may have obscured effects
- sample heterogeneous with respect to comorbidity and medication use
- selected based on interpersonal traumas — unclear whether similar results expected for noninterpersonal traumas
- FS network analyses were exploratory.

**Future directions (from the paper):**

- The analyses regarding the FS network and alternative network engagement in a control group versus assault group were exploratory, and future research is needed to continue investigating patterns of alternative and opposing network activation among healthy and trauma-exposed youths.
- The study is limited to adolescent girls, and generalization to boys is not warranted.
- The current sample was selected based on interpersonal traumas, and it is not clear whether similar results would be expected among samples exposed to noninterpersonal traumas.
- The utility of SN models of early-life trauma exposure may come from further careful delineation of the SN activity across clinically relevant cognitive domains.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: partly; target: social; context: none |
| Algorithmic | general; source+context |
| Neural | shared |

---

Study ID `a20e877f71fab27e9_s1` · [Open this study on the review website](../index.html#paper/cisler2019a)
