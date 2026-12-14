# Cooper et al. (2012)

**Human dorsal striatum encodes prediction errors during observational learning of instrumental actions**

Cooper, J. C., Dunne, S., Furey, T., & O'Doherty, J. P. (2012). Human dorsal striatum encodes prediction errors during observational learning of instrumental actions. *Journal of Cognitive Neuroscience*, *24*(1), 106–118. https://doi.org/10.1162/jocn_a_00114

2012 · peer-reviewed journal · [DOI: 10.1162/jocn_a_00114](https://doi.org/10.1162/jocn_a_00114)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 3

Tags: fMRI · neural, Healthy adults, Neuroscience

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Learning action values by observation recruited prediction error signals in dorsal caudate, while learning from one's own actions engaged more ventral striatal regions. Observational learning of what to do therefore uses reinforcement machinery, but at a partly separate striatal locus, which argues against it being a simple replay of the first-person system.

**Research question (LLM generated):** Whether prediction errors generated while watching another person act are carried by the same striatal machinery as prediction errors from acting oneself.

**Study focus (LLM generated):** Observational learning — whether dorsal striatum encodes reward prediction errors during observational instrumental learning (learning action-reward associations by watching another person) as it does during experiential instrumental learning.

**Task description:** Participants were scanned with fMRI while observing a confederate via live video performing an instrumental two-armed slot machine task for liquid juice rewards (Observed condition) and while performing a similar instrumental task themselves for their own rewards (Experienced condition). Test trials assessed observational learning by having participants choose on the confederate's slot machines without feedback.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Other (confederate); observed confederate's instrumental choices and reward outcomes on slot machine task. Also self (own outcomes in experiential condition). |
| Target (learns about) | World; action-reward contingencies (which slot machine arm yields higher reward probability). |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | α_experienced, β_experienced, α_observed, β_observed (SARSA/RW fitted separately to Experienced-instrumental and Test choices; group-level pooled) |
| θ, social parameter | Separate observational learning rate |
| Y, fit to | choice behavior (instrumental trials); response times (noninstrumental trials) |

## Computational level

**Players:** Single agent (participant), single observed agent (confederate outside scanner); non-interactive — participant observes but does not interact with confederate.

**Agent constellation:** Dyadic-observation

**Topic (LLM generated):** Learning strategies, modalities and selection; Observational learning

**Agent goal:**

- Prediction: Predicting the reward outcome (juice versus neutral solution) of each slot-machine arm, both for one's own actions and for the observed confederate's actions, generating the reward prediction errors regressed against BOLD.
- Action / policy: Learning which arm of each two-armed slot machine to select, tested on Test trials where participants chose on the confederate's machines without feedback.

**Partner type:** human (A real confederate seated outside the scanner, seen over live video and introduced in person; unknown to the participant, the confederate's response box was disconnected and the observed choices were computer-generated (higher-probability arm chosen 70% of the time).)

**Setting:** lab

**Stimuli:** Two-armed slot machine cues (color-coded by condition), liquid juice rewards (blackcurrant) vs. tasteless neutral solution, visual outcome signals (green/gray squares), live video feed of confederate.

### Main results and effect sizes

- Right dorsal caudate positively correlated with observational instrumental prediction errors (Z = 3.94, p < .05 corrected for dorsal striatal volume)
- Right nucleus accumbens positively correlated with experiential instrumental prediction errors (Z = 3.19, p < .05 corrected for striatal volume)
- Left dorsal putamen positively correlated with experiential instrumental prediction errors (Z = 3.87, p = .055 corrected)
- Bayesian model comparison: 99.67% exceedance probability that dorsal caudate activation reflected RL prediction errors vs. static outcome response during observational instrumental trials
- Dorsal caudate showed main effect of instrumental > noninstrumental (F(1, 63) = 12.65, p < .005) but no experience/observation main effect or interaction
- Left ventral putamen correlated with experiential noninstrumental prediction errors (Z = 3.24, p < .05 corrected)
- No ventral striatal activation for observational prediction errors in either instrumental or noninstrumental conditions
- RL model fit Experienced instrumental choices better than baseline (BIC = 968.26 vs. 1039.72) and Test instrumental choices better than baseline (BIC = 508.58 vs. 512.93)

**Effect sizes:**

- Observational instrumental PE in R dorsal caudate: Z = 3.94 (20 voxels)
- Experiential instrumental PE in R NAcc: Z = 3.19 (16 voxels)
- Experiential instrumental PE in L dorsal putamen: Z = 3.87 (14 voxels)
- Experiential noninstrumental PE in L ventral putamen: Z = 3.24 (13 voxels)
- Bayesian exceedance probability for RL vs. baseline in dorsal caudate (observed instrumental): 99.67%
- Cue liking ANOVA: F(7, 98) = 15.25, p < .001
- Reward vs. neutral outcome liking: t(14) = 5.29, p < .001

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (confederate) [social] |
| Source content | outcome (reward/neutral outcome delivered to confederate) [social] |
| Target type | world (slot machine action-reward contingencies) [non-social] |
| Target content | action/policy (which arm of slot machine yields higher reward probability) [non-social] |

## Algorithmic level

**Winning model:** SARSA RL model for instrumental trials (α_exp = 0.38, α_obs = 0.26, β fitted); Rescorla-Wagner for noninstrumental trials (α_exp = 0.18, α_obs = 0.53, β fitted). Group-level pooled learning rates. V(a) ← V(a) + α(O_t - V(a)); softmax action selection for instrumental trials.

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Rescorla-Wagner

**Class:** Prediction error learning

**MB / MF / Bayesian:** MF

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- α (learning rate, experiential instrumental) = 0.38- α (learning rate, observational instrumental) = 0.26- α (learning rate, experiential noninstrumental) = 0.18- α (learning rate, observational noninstrumental) = 0.53(note: model fit was nonsignificant for this condition)
- β (softmax inverse temperature / choice stochasticity) — fitted but value not reported- V(a) — action value, updated via δ_t = O_t - V(a); V(a) ← V(a) + α × δ_t
- Initial values set to 0 for all actions

**Update rule (LLM generated):**

$$
V_a^{t+1} = V_a^t + \alpha  \delta ^t ; \delta ^t = (O^t - V_a^t)
$$

**Social term (LLM generated):**

```text
No separate social equation: 'For Observed cues, values, and prediction errors were based on the observed confederate outcomes', i.e. O^t in δ^t = (O^t − V_a^t) is the confederate's outcome, with a separately fitted Observed learning rate α (Experienced = 0.38, Observed = 0.26 for instrumental trials; Methods, p. 6)
```

**Social parameter(s):** Separate observational learning rate (α_obs) — learning rate applied when computing prediction errors from observed (confederate's) outcomes rather than directly experienced outcomes. α_obs = 0.26 for instrumental, 0.53 for noninstrumental.

**Social parameter, fitted value:** Separate observational learning rate = 0.26

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| SARSA RL model | SARSA/Rescorla-Wagner | 2 | BIC |
| Baseline (equal probabilities) | Null | 0 | BIC |
| Saturated model | Saturated | one per trial | BIC |
| Last-action imitation | Heuristic | 1 | BIC |
| Last-outcome imitation | Heuristic | 1 | BIC |

**Comparison metric:** BIC (Bayesian Information Criterion); also Bayesian model selection (exceedance probability) for neural model comparison.

**Fitting method:** group-level-fit (single pooled learning rate for entire group, MLE)

**Fitted data:** choice behavior (instrumental trials); response times (noninstrumental trials)

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | Partial |
| 3. Simulate, simulate, simulate | No |
| 4. Fit the parameters | Yes |
| 5. Check parameter recovery | No |
| 6. Check model recovery | No |
| 7. Fit real data and compare models | Yes |
| 8. Validate the winning model | Partial |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | Partial |

## Implementation level

**fMRI model type:** model-based fMRI (parametric regressors) — trial-by-trial prediction errors from RL model used as parametric modulators at outcome onset; chosen values as parametric modulators at cue onset.

**Analysis type:** ROI (dorsal and ventral striatal ROIs, hand-drawn, divided at z = 0; also whole-brain at p < .001 with no significant results) — both

**Contrasts:**

- Observed instrumental prediction error > baseline (dorsal caudate: Z = 3.94)
- Experienced instrumental prediction error > baseline (NAcc: Z = 3.19
- dorsal putamen: Z = 3.87)
- Experienced noninstrumental prediction error > baseline (ventral putamen: Z = 3.24)
- 2 × 2 ANOVA on dorsal caudate betas: instrumental > noninstrumental (F(1,63) = 12.65, p < .005)
- Bayesian model comparison: RL PE model vs. static outcome model (exceedance prob. = 99.67%)

**Key regions:** VS, NAcc, caudate, putamen, ACC

**Regions, atlas parcels of the reported peaks (LLM generated):** striatum

### Peak coordinates (MNI)

| Region | x | y | z |
|---|---:|---:|---:|
| Right dorsal caudate (observed instrumental PE) | 21 | 17 | 7 |
| Left dorsal caudate (observed instrumental PE, subthreshold) | -15 | 14 | 7 |
| Right nucleus accumbens (experienced instrumental PE) | 9 | 11 | -4 |
| Left dorsal putamen (experienced instrumental PE) | -24 | -1 | 10 |
| Left ventral putamen (experienced noninstrumental PE) | -21 | 5 | -4 |

## Study methodology, limitations and future directions

**Study design:** experiment (learning mode (observed vs experienced) crossed with instrumental vs non-instrumental, within-subject)

**Field of study:** Neuroscience

**Method:** fMRI

**Population:** healthy adults

**Sample size:** N = 16 (10 women, 6 men; M age = 22.19 years; 19 scanned, 1 excluded for head motion, 2 excluded for no evidence of learning)

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Role of modeling:** mediator / correlate (Model-derived reward prediction errors, entered as fMRI parametric regressors, correlated with dorsal striatum (caudate) activity during both observational and experiential instrumental learning, with separate learning rates fit for the observed vs experienced conditions.)

**Code / repository:** not reported

**Limitations (from the paper):**

- Participants did not exhibit strong behavioral evidence of learning in the noninstrumental observed condition
- the high observed noninstrumental learning rate should be interpreted with caution
- the lack of relationship between learning performance and dorsal caudate activation should be qualified by relatively low variation in learning performance after screening out nonlearners
- the ventral striatal null finding for observational PE may relate to differences in sensory involvement and subjective reward between experienced and observed outcomes
- task variations (liquid vs. monetary rewards, separate vs. shared cue sets) may affect observational learning computations
- the study did not find prediction error activation in dorsomedial PFC, possibly due to incentive domain, task design, or task demands.

**Future directions (from the paper):**

- Perhaps including the affective responses generated by the observed partner in response to the cues or outcomes could enhance behavioral learning in the noninstrumental condition
- this is an important direction for future research on observational conditioning.
- Future studies should test how these task variations affect the computations supporting observational learning.
- Another important question for future research is how dorsomedial pFC (including anterior cingulate) may be involved in observational learning.
- These regions may also be promising targets for study with more complex computational models than the simple RL model employed here, such as models explicitly modeling beliefs about others' mental states.
- Another important direction for future study will be to understand the contributions of different subregions of the dorsal striatum to different learning processes
- more research in humans is needed to clearly distinguish their functions.
- Future work will be necessary to directly compare and contrast counterfactual and observational learning signals, which both recruit dorsal striatum.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: partly; target: none; context: partly |
| Algorithmic | parametric; source+target |
| Neural | shared |

## Fields flagged low or medium confidence

- β (softmax parameter): value not reported in paper — LOW confidence on exact fitted value
- α_obs noninstrumental = 0.53: authors note model fit was nonsignificant, interpret with caution — MEDIUM
- Supplement: referenced at external URL (www.odohertylab.org/supplementary/), not available as local file; only contains Figure S1 (RT distributions) — MEDIUM

---

Study ID `a941675f73ddb4a9d_s1` · [Open this study on the review website](../index.html#paper/cooper2012a)
