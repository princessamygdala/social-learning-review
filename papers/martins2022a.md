# Martins et al. (2022)

**Oxytocin modulates neurocomputational mechanisms underlying prosocial reinforcement learning**

Martins, D., Lockwood, P., Cutler, J., Moran, R., & Paloyelis, Y. (2022). Oxytocin modulates neurocomputational mechanisms underlying prosocial reinforcement learning. *Progress in Neurobiology*, *213*, 102253. https://doi.org/10.1016/j.pneurobio.2022.102253

2022 · peer-reviewed journal · [DOI: 10.1016/j.pneurobio.2022.102253](https://doi.org/10.1016/j.pneurobio.2022.102253)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 2

Tags: Wilson–Collins validated (simulation, parameter and model recovery, posterior predictive checks), fMRI / pharmacological · neural, Healthy adults, Pharmacology, Neuroscience

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Participants learned more slowly on behalf of a stranger than for themselves, and prediction errors during that prosocial learning were carried by subgenual anterior cingulate cortex and its coupling with midbrain, which was not the case for self-directed learning. Oxytocin altered this circuit in a dose-dependent manner that did not follow a simple more-is-better pattern, supporting a partially separate and neurochemically modulable route for learning that benefits others.

**Research question (LLM generated):** Whether learning to obtain rewards for another person relies on distinguishable neural machinery from learning for oneself, and whether oxytocin modulates it.

**Study focus (LLM generated):** Prosocial learning — how intranasal oxytocin (dose-response) modulates reinforcement learning when learning to benefit others vs. oneself.

**Task description:** In a probabilistic reinforcement learning task, participants chose between two abstract symbols (75% vs 25% reward probability) across blocks where points were earned either for themselves (self-oriented) or for a stranger/confederate (prosocial), with feedback on each trial indicating whether the choice was rewarded. This was embedded in a double-blind, placebo-controlled, within-subjects, dose-response design with three doses of intranasal oxytocin (9, 18, 36 IU) and placebo.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Self; own action outcomes (binary reward feedback on chosen symbol) |
| Target (learns about) | Other (stranger/confederate) — which actions maximize reward for other person [prosocial condition]; self — which actions maximize reward for self [self-oriented condition] |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | alpha_self, alpha_prosocial, β |
| θ, social parameter | α_self |
| Y, fit to | Choice behavior (trial-by-trial binary choices) |

## Computational level

**Players:** Single agent (participant), single-target (1 confederate/stranger)

**Agent constellation:** Dyadic-interactive [medium confidence] (Participant learns to benefit a single specific confederate (a stranger introduced at the study start) who is the target of prosocial outcomes, but the confederate never acts or provides feedback during the learning task itself (no live exchange). This is a unidirectional single-target relationship rather than literal observation of the confederate's behavior; Dyadic-observation is the closest available category given only one specific other agent is involved and there is no bidirectional interaction.)

**Topic (LLM generated):** Affective, moral and prosocial learning; Modulators and contexts of learning; Prosocial and altruistic learning; Pharmacological intervention

**Agent goal:**

- Prediction: Learning through trial and error which of two abstract Agathodaimon symbols carries the high (75%) rather than low (25%) probability of a 100-point reward, separately for each new stimulus set.
- Action / policy: Selecting the symbol more likely to be rewarded on each of 16 trials per block, depending on whether the recipient is the participant or the other person.

**Partner type:** human (A real other person who received the money earned in the prosocial blocks; unbeknownst to participants this person was a confederate, met briefly before scanning and rated on an impression scale (rated neutrally).)

**Setting:** lab

**Stimuli:** Abstract symbols (Agathodaimon font letters), binary feedback (win 100 points / win 0 points)

**Keywords:** Intranasal oxytocin, Dose-response, Reinforcement learning, Prosocial behaviour, Subgenual anterior cingulate (sgACC), Mesolimbic pathways

### Main results and effect sizes

- Main Results:
- Self-bias in learning: participants more likely to choose high-reward option for self than other (χ²(1) = 19.459, p_boot < .001)
- Three-way interaction of learning condition × block × treatment (χ²(9) = 23.382, p_boot = .005); low dose prevented prosocial performance decline over blocks
- Winning model M3 (separate α per condition, shared β): iBIC = 11,079.22, exceedance probability = 0.99, R² = 0.69
- Higher learning rates for self-oriented vs prosocial learning (χ²(1) = 5.773, p_boot = .016)
- sgACC specifically encoded PEs during prosocial but not self-oriented learning (prosocial PE parameter estimate = 0.500, 95% CI [0.364, 0.636])
- Learning condition × treatment interaction on sgACC PE encoding (χ²(3) = 16.431, p_boot = .004) — inverted-U dose-response in prosocial condition
- Learning condition × treatment interaction on midbrain PE encoding (χ²(3) = 11.058, p_boot = .011)
- PEs encoded in midbrain–sgACC functional coupling specifically during prosocial learning (χ²(1) = 27.132, p_boot < .001)
- Learning condition × treatment interaction on midbrain–sgACC PPI (χ²(3) = 15.727, p_boot < .001)
- Prosocial PE encoding in sgACC correlated with prosocial learning rate (r(22) = 0.664, p_boot = .001)
- Midbrain–sgACC functional coupling during prosocial PE correlated with prosocial learning rate (r(22) = 0.859, p_boot < .001)
- DCM: Low dose increased excitatory midbrain-to-sgACC forward transmission (expected value = 0.152, Pp = 0.932); High dose decreased midbrain intrinsic connectivity (expected value = −0.034, Pp = 0.901)
- Excitatory midbrain-to-sgACC connection strength correlated with prosocial learning rate (expected value = 0.120, Pp = 0.995)

**Effect sizes:**

- Main Results:
- Self-bias in learning: participants more likely to choose high-reward option for self than other (χ²(1) = 19.459, p_boot < .001)
- Three-way interaction of learning condition × block × treatment (χ²(9) = 23.382, p_boot = .005); low dose prevented prosocial performance decline over blocks
- Winning model M3 (separate α per condition, shared β): iBIC = 11,079.22, exceedance probability = 0.99, R² = 0.69
- Higher learning rates for self-oriented vs prosocial learning (χ²(1) = 5.773, p_boot = .016)
- sgACC specifically encoded PEs during prosocial but not self-oriented learning (prosocial PE parameter estimate = 0.500, 95% CI [0.364, 0.636])
- Learning condition × treatment interaction on sgACC PE encoding (χ²(3) = 16.431, p_boot = .004) — inverted-U dose-response in prosocial condition
- Learning condition × treatment interaction on midbrain PE encoding (χ²(3) = 11.058, p_boot = .011)
- PEs encoded in midbrain–sgACC functional coupling specifically during prosocial learning (χ²(1) = 27.132, p_boot < .001)
- Learning condition × treatment interaction on midbrain–sgACC PPI (χ²(3) = 15.727, p_boot < .001)
- Prosocial PE encoding in sgACC correlated with prosocial learning rate (r(22) = 0.664, p_boot = .001)
- Midbrain–sgACC functional coupling during prosocial PE correlated with prosocial learning rate (r(22) = 0.859, p_boot < .001)
- DCM: Low dose increased excitatory midbrain-to-sgACC forward transmission (expected value = 0.152, Pp = 0.932); High dose decreased midbrain intrinsic connectivity (expected value = −0.034, Pp = 0.901)
- Excitatory midbrain-to-sgACC connection strength correlated with prosocial learning rate (expected value = 0.120, Pp = 0.995)

### Source and target

| Role | Coded value |
|---|---|
| Source type | self [non-social] |
| Source content | outcome (binary reward feedback — 100 points or 0 points) [non-social] |
| Target type | other (stranger / confederate) [prosocial condition] [social] |
| Target content | action/policy (which symbol maximizes reward probability) [non-social] |

## Algorithmic level

**Winning model:** RW with 2 separate learning rates (α_self, α_prosocial) and 1 shared β (M3)

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Rescorla-Wagner

**Class:** Prediction error learning

**MB / MF / Bayesian:** MF

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- α_self [S]: learning rate for self-oriented condition (mean fitted value not explicitly reported as a single number)
- α_prosocial [S]: learning rate for prosocial condition (mean fitted value not explicitly reported as a single number; prosocial < self-oriented per main effect)
- β: inverse temperature / softmax temperature parameter (shared across conditions; mean fitted value not reported as a single number)

**Update rule (LLM generated):**

$$
Q_{t+1}(a) = Q_t(a) + \alpha  \times  [r_t - Q_t(a)]
$$

**Social term (LLM generated):**

```text
Winning model M3 fits α separately for the self-oriented and prosocial learning conditions (α_self, α_prosocial) with one shared β (Section 4.6, Table 2); no separate formula, the social variable enters as which learning rate applies on prosocial (other-benefiting) trials
```

**Social parameter(s):** α_prosocial [S] — separate learning rate capturing the speed of value updating when learning to benefit another person (the stranger/confederate)

**Social parameter, fitted value:** α_self

### Model comparison

- M1: Null model (α fixed at 0, 1 β)
- n_params = 1
- iBIC = 16,845.95
- R² = 0.25
- exceedance probability = 0.00
- M2: 1 shared α, 1 β
- n_params = 2
- iBIC = 11,317.24
- R² = 0.68
- exceedance probability = 0.00
- M3 (winner): α_self, α_prosocial, 1 shared β
- n_params = 3
- iBIC = 11,079.22
- R² = 0.69
- exceedance probability = 0.99
- M4: 1 shared α, β_self, β_prosocial
- n_params = 3
- iBIC = 11,179.32
- R² = 0.66
- exceedance probability = 0.00
- M5: α_self, α_prosocial, β_self, β_prosocial
- n_params = 4
- iBIC = 11,109.93
- R² = 0.67
- exceedance probability ≈ 0.00

**Comparison metric:** Integrated BIC (iBIC, fixed effects), Bayesian model selection exceedance probability (random effects via spm_BMS), R² (squared median choice probability)

**Fitting method:** Individual-level fit via iterative maximum a posteriori (MAP) with expectation-maximization; data pooled across treatment levels

**Fitted data:** Choice behavior (trial-by-trial binary choices)

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | Yes |
| 3. Simulate, simulate, simulate | Yes |
| 4. Fit the parameters | Yes |
| 5. Check parameter recovery | Yes |
| 6. Check model recovery | Yes |
| 7. Fit real data and compare models | Yes |
| 8. Validate the winning model | Yes |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | No |

## Implementation level

**fMRI model type:** Model-based fMRI (parametric regressors from RL model) + PPI + DCM

**Analysis type:** ROI (primary analyses) + whole-brain (exploratory, supplementary)

**Contrasts:**

- PE parametric modulator at outcome phase: self-oriented and prosocial conditions (ROI analyses in sgACC, NAcc, midbrain)
- Expected value parametric modulator at cue phase: self-oriented and prosocial conditions (whole-brain)
- PPI: midbrain seed × PE regressors for self-oriented and prosocial conditions
- DCM: effective connectivity midbrain ↔ sgACC during prosocial blocks, with PE as driving input
- Learning condition × treatment interaction on PE encoding (ROI)
- Learning condition × treatment interaction on midbrain–sgACC PPI

**Key regions:** NAcc, ACC, sgACC, AI, midbrain

### Peak coordinates (MNI)

unavailable — not in main text or supplement. ROI analyses used anatomically defined masks (sgACC: s24/s25 from SPM Anatomy toolbox; NAcc and midbrain from Pauli et al. 2018 atlas). No peak coordinates reported for whole-brain analyses (no clusters survived correction for key contrasts). Supplementary Figs S12 and S13 show whole-brain maps but no coordinate tables are provided.

## Study methodology, limitations and future directions

**Study design:** experiment (intranasal oxytocin dose (placebo / low ~9 IU / medium ~18 IU / high ~36 IU) crossed with learning condition (self-oriented vs prosocial); within-subject crossover)

**Intervention:** intranasal oxytocin dose-response (9/18/36 IU) vs placebo, double-blind crossover

**Field of study:** Pharmacology, Neuroscience

**Method:** fMRI (pharmacological: intranasal oxytocin dose-response)

**Population:** healthy adults (20–34)

**Sample size:** N = 24 healthy males (1 excluded from fMRI for excessive motion; N = 23 for fMRI analyses); mean age 23.8 years (SD = 3.94, range 20–34); within-subjects design (4 sessions per participant)

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Role of modeling:** mediator / correlate (Oxytocin did NOT significantly change the learning-rate or temperature parameters (main effect of treatment and condition x treatment on alpha were non-significant); instead the prosocial learning rate (alpha_prosocial) correlated with individual differences in midbrain-sgACC prediction-error encoding/coupling, which oxytocin modulated dose-dependently, so the parameter served as a behavioral correlate linking to the neural effects rather than being the direct target that shifted.)

**Code / repository:** not reported

**Limitations (from the paper):**

- Findings should not be readily extrapolated to women given known sexual dimorphism in the oxytocin system
- dopamine system was not pharmacologically manipulated so the oxytocin-dopamine interaction hypothesis requires further validation
- BOLD fMRI does not allow direct testing of phasic vs tonic dopamine release hypothesis
- intranasal oxytocin was administered using the PARI SINUS nebuliser which may complicate comparisons with standard nasal spray doses
- task did not include interaction/reciprocity component so findings may not generalise to face-to-face prosocial scenarios
- cannot determine whether oxytocin reaches the brain directly or acts through peripheral mechanisms

**Future directions (from the paper):**

- To better understand the role that method of administration and participant characteristics may play on the effect of intranasal oxytocin on self-oriented learning behavior, it is important that future studies systematically investigate these factors.
- Given the known sexual dimorphism in the oxytocin system, our findings should not be readily extrapolated to women.
- While our findings suggest that oxytocin might interact with the dopamine system, we did not pharmacologically manipulate the dopamine system
- this will require further validation in human studies manipulating both systems at the same time.
- Future studies with concomitant administration of non-brain penetrant antagonists will help to dissect peripheral versus central effects further.
- This hypothesis could be examined in studies measuring how different doses of oxytocin affect the phasic and tonic dopamine release in the brain during social instrumental learning using voltammetry.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: none; target: social; context: social |
| Algorithmic | parametric; target |
| Neural | dedicated |

## Fields flagged low or medium confidence

- `model_params` (MEDIUM): Mean fitted values for α_self, α_prosocial, β not reported as summary statistics (only R² and model comparison metrics provided)
- `coordinates_peak` (HIGH confidence that they are unavailable): No peak coordinates in main text or supplement; ROI analyses used anatomical masks; whole-brain exploratory figures lack coordinate tables

## Task figure

![Task figure](../task_figures/a064d64d158284c23.jpg)

Automatically extracted from the paper PDF: the largest image on the page carrying the Figure 1 caption. Occasionally this is the wrong panel.

---

Study ID `a064d64d158284c23_s1` · [Open this study on the review website](../index.html#paper/martins2022a)
