# Chien et al. (2016)

**Congruence of inherent and acquired values facilitates reward-based decision-making**

Chien, S., Wiehler, A., Spezio, M., & Gläscher, J. (2016). Congruence of inherent and acquired values facilitates reward-based decision-making. *The Journal of Neuroscience*, *36*(18), 5003-5012.

2016 · peer-reviewed journal · [DOI: 10.1523/JNEUROSCI.3084-15.2016](https://doi.org/10.1523/JNEUROSCI.3084-15.2016)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: none

Tags: fMRI · neural, Healthy adults, Neuroscience

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Learning is faster when the value a cue already carries agrees with the value it comes to acquire, so social impressions are not simply overwritten by experience but set a starting expectation that experience must either confirm or fight. The learning rate itself was tracked in the striatum and declined more steeply for cues where prior and learned value agreed.

**Research question (LLM generated):** Whether a pre-existing evaluative response to a face, such as its attractiveness, interacts with learning what that face predicts.

**Study focus (LLM generated):** Reward-based associative learning modulated by inherent value (facial attractiveness); value congruence effects on learning rate

**Task description:** Participants chose between two face stimuli (attractive/unattractive opposite-gender faces) paired with high (70%) or low (30%) reward probability, forming a 2x2 factorial design of attractiveness x reward probability. On each trial, participants selected one face and received monetary win or loss feedback.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Self; monetary win/loss outcome on chosen face cue |
| Target (learns about) | Stimulus-reward associations (expected value of face cues varying in inherent attractiveness) |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | alpha0_congruent, alpha0_incongruent (initial learning rates), b_congruent, b_incongruent (decay constants), 1/τ (inverse temperature), V0_attractive, V0_unattractive (initial values) |
| θ, social parameter | V0 |
| Y, fit to | choice behavior |

## Computational level

**Players:** Single agent (participant), multi-target (8 face cues; 4 per gender)

**Agent constellation:** Individual (Participant repeatedly chooses between two static face images (varying in inherent attractiveness and reward probability) and receives monetary win/loss feedback; faces are passive stimuli, not live or responsive social agents, so this is individual associative/RL learning despite socially-toned stimuli (faces).)

**Topic (LLM generated):** Affective, moral and prosocial learning; Social stimuli as reinforcers

**Agent goal:**

- Prediction: Predicting whether choosing a given face cue will produce a win or a loss, driven by reward prediction errors under a Rescorla-Wagner rule with exponentially decaying, congruence-specific learning rates.
- Evaluation: Maintaining and updating expected values of the eight face cues, including free initial values capturing the inherent value of attractive versus unattractive faces (vmPFC expected value, ventral caudate learning rate).
- Action / policy: Choosing one of the two simultaneously presented face cues via softmax on their expected values.

**Partner type:** none (No social counterpart at any point; the only social element is that the cue stimuli are neutral opposite-gender face photographs drawn from the Braun et al. attractiveness norms.)

**Setting:** lab

**Stimuli:** Opposite-gender face photographs (attractive/unattractive), monetary outcomes (coin win/loss)

**Keywords:** congruence, inherent value, model-based fMRI, reinforcement learning, valuation

### Main results and effect sizes

- Main Results:
- Participants learned acquired values: ME of reward probability (F(1,31) = 108.9)
- Value congruence modulated choice: ME of attractiveness (F(1,31) = 4.323)
- Congruent cues yielded faster response times over time (congruence x time interaction: F(3,93) = 4.963)
- Initial learning rate higher for congruent vs incongruent stimuli (Wilcoxon signed rank = 381, p = 0.028)
- Initial values V0 higher for attractive than unattractive faces (signed rank = 377, p = 0.034)
- LR signal in bilateral ventral caudate: left vStr peak t = 8.68; right vStr peak t = 7.50 (whole-brain FWE)
- Steeper BOLD decline for congruent (slope = -0.386) vs incongruent (slope = -0.186) cues in caudate LR region (p = 0.023)
- EV signal in vmPFC (SVC, peak t = 4.85)
- PPI: LR x RPE interaction activated vmPFC overlapping with EV signal (peak t = 6.26, whole-brain FWE)

**Effect sizes:**

- Main Results:
- Participants learned acquired values: ME of reward probability (F(1,31) = 108.9)
- Value congruence modulated choice: ME of attractiveness (F(1,31) = 4.323)
- Congruent cues yielded faster response times over time (congruence x time interaction: F(3,93) = 4.963)
- Initial learning rate higher for congruent vs incongruent stimuli (Wilcoxon signed rank = 381, p = 0.028)
- Initial values V0 higher for attractive than unattractive faces (signed rank = 377, p = 0.034)
- LR signal in bilateral ventral caudate: left vStr peak t = 8.68; right vStr peak t = 7.50 (whole-brain FWE)
- Steeper BOLD decline for congruent (slope = -0.386) vs incongruent (slope = -0.186) cues in caudate LR region (p = 0.023)
- EV signal in vmPFC (SVC, peak t = 4.85)
- PPI: LR x RPE interaction activated vmPFC overlapping with EV signal (peak t = 6.26, whole-brain FWE)

### Source and target

| Role | Coded value |
|---|---|
| Source type | self [non-social] |
| Source content | outcome (monetary win/loss) [non-social] |
| Target type | other (face stimuli) [social] |
| Target content | stimulus (cue-reward association / expected value) [non-social] |

## Algorithmic level

**Winning model:** RW with 2 decaying LRs (congruent/incongruent: alpha0_c, alpha0_ic, b_c, b_ic) + 2 initial values (V0_attractive, V0_unattractive) + 1 inverse temperature (1/tau); 7 free parameters. alpha(k) = alpha0 * exp(-b*k). DIC = 3810.8

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Rescorla-Wagner

**Class:** Prediction error learning

**MB / MF / Bayesian:** MF

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- alpha0 (initial LR, congruent cues): group posterior mean = 0.125 (95% HPD: 0.001-0.621)
- alpha0 (initial LR, incongruent cues): group posterior mean = 0.053 (95% HPD: 0.001-0.120)
- b (decay constant, congruent cues): group posterior mean = 0.040 (95% HPD: 0.001-0.093)
- b (decay constant, incongruent cues): group posterior mean = 0.028 (95% HPD: 0.001-0.067)
- 1/tau (softmax inverse temperature): group posterior mean = 4.560 (95% HPD: 2.931-6.343)
- V0 (initial value, attractive cues) [S]: group posterior mean = -0.431 (95% HPD: -0.623 to -0.254)
- V0 (initial value, unattractive cues) [S]: group posterior mean = -0.478 (95% HPD: -0.706 to -0.266)

**Update rule (LLM generated):**

$$
V_{t+1} = V_t + \alpha (R_t - V_t)
$$

**Social term (LLM generated):**

```text
Two free initial values V0, one for attractive and one for unattractive images, and two decaying learning rates, one for congruent and one for incongruent stimuli (Results 'Modulation of decision-making by inherent values', p. 5006; Table 4); no separate equation for the attractiveness term in the winning model
```

**Social parameter(s):** MEDIUM — the V0 parameters capture attractiveness bias which is social in origin, but the LR parameters (congruent/incongruent) capture an interaction between social and non-social value rather than a purely social parameter

**Social parameter, fitted value:** V0 = -0.431

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| 1 constant LR | RW | 2 | DIC=4450.7 |
| 1 constant LR + 2 iv | RW | 4 | DIC=4059.6 |
| 1 decaying LR | RW | 3 | DIC=4283.2 |
| 1 decaying LR + 2 iv | RW | 5 | DIC=4030.9 |
| 2 decaying LR (c/ic) + 2 iv | RW | 7 | DIC=3810.8 |
| 2 decaying LR (a/ua) + 2 iv | RW | 7 | DIC=3824.1 |
| epsilon-attractiveness-bias | Bias | 1 | DIC=5750.0 |
| Attractiveness-bonus, 2 decaying LR (c/ic) | RW+bonus | 6 | DIC=3882.0 |
| Association-bias, opposite outcome, 2 decaying LR (c/ic) + 2 iv | RW+association | 7 | DIC=3820.1 |

**Comparison metric:** DIC (Deviance Information Criterion)

**Fitting method:** group-level-fit (hierarchical Bayesian analysis with MCMC via JAGS; individual parameters drawn from group-wise distributions)

**Fitted data:** choice behavior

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

**fMRI model type:** model-based fMRI (parametric regressors) + PPI

**Analysis type:** both (whole-brain FWE for LR; small volume correction with 8mm spheres for EV, reward, RPE based on a priori coordinates; whole-brain FWE for PPI)

**Contrasts:**

- Attractiveness (high > low): vmPFC (-6, 42, -9), t = 4.43, p < 0.001 uncorrected
- rostral cingulate (-6, 50, 30), t = 3.78
- LR parametric modulator: bilateral ventral caudate (whole-brain FWE corrected)
- EV parametric modulator: perigenual vmPFC (SVC, 8mm sphere)
- Reward (win > loss): bilateral NAc (SVC)
- RPE parametric modulator: bilateral ventral putamen (SVC)
- PPI (LR x RPE seed interaction): vmPFC (-4, 42, 9), t = 6.26, whole-brain FWE

**Key regions:** caudate, putamen, vmPFC, mPFC

**Regions, atlas parcels of the reported peaks (LLM generated):** vmPFC, dmPFC, striatum, ACC

### Peak coordinates (MNI)

| Region | x | y | z |
|---|---:|---:|---:|
| Attractiveness (high > low), vmPFC | -6 | 42 | -9 |
| Attractiveness (high > low), Rostral cingulate | -6 | 50 | 30 |
| LR, Left vStr (ventral caudate) | -14 | 14 | -3 |
| LR, Right vStr (ventral caudate) | 16 | 8 | -3 |
| EV, vmPFC | 4 | 28 | 0 |
| Reward, Left vStr (NAc) | -12 | 6 | -12 |
| Reward, Right vStr (NAc) | 8 | 12 | -9 |
| RPE, Left vStr (putamen) | -26 | 6 | 0 |
| RPE, Right vStr (putamen) | 30 | 2 | -6 |
| PPI (LR x RPE), vmPFC | -4 | 42 | 9 |
| PPI (LR x RPE), vmPFC | 0 | 32 | -6 |

## Study methodology, limitations and future directions

**Study design:** experiment (2x2 factorial: facial attractiveness (inherent value, high/low) x reward probability (acquired value, high/low), yielding value congruence vs incongruence)

**Field of study:** Neuroscience

**Method:** fMRI

**Population:** healthy adults (19–34)

**Sample size:** N = 32 (16 female, 16 male); mean age 25.1 +/- 4 years, range 19-34; all from University of Hamburg student population

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Role of modeling:** outcome / biomarker (Fitted decaying learning rates differed by the congruence manipulation, being higher/faster-decaying for value-congruent than incongruent cues, and LR/RPE/EV signals were used as model-based fMRI regressors.)

**Code / repository:** not reported

**Limitations (from the paper):**

- Future research is needed to explore the effect of value congruence with other cues that are not so prone to elicit a gender-specific response"
- "further research should widen the scope of value congruence beyond stable reward contingencies and explore the effects of changes in cue-outcome associations on dynamic LRs

**Future directions (from the paper):**

- Future research is needed to explore the effect of value congruence with other cues that are not so prone to elicit a gender-specific response.
- Further research should widen the scope of value congruence beyond stable reward contingencies and explore the effects of changes in cue-outcome associations on dynamic learning rates.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: none; target: partly; context: social |
| Algorithmic | general; source |
| Neural | shared |

## Task figure

![Task figure](../task_figures/ad0eac35025a13070.jpg)

Automatically extracted from the paper PDF: the largest image on the page carrying the Figure 1 caption. Occasionally this is the wrong panel.

---

Study ID `ad0eac35025a13070_s1` · [Open this study on the review website](../index.html#paper/chien2016a)
