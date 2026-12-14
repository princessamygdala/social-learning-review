# Gueguen et al. (2025)

**Ventromedial prefrontal cortex lesions disrupt learning to reward others**

Gueguen, M., Cutler, J., Drew, D., Apps, M. A. J., Jeyaretna, D. S., Husain, M., Manohar, S. G., & Lockwood, P. L. (2025). Ventromedial prefrontal cortex lesions disrupt learning to reward others. *Brain*, Advance online publication. https://doi.org/10.1093/brain/awaf056

2025 · peer-reviewed journal · [DOI: 10.1093/brain/awaf056](https://doi.org/10.1093/brain/awaf056)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 4

Tags: Wilson–Collins validated (simulation, parameter and model recovery, posterior predictive checks), lesion · neural, Clinical or lesion, Neuroscience

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Damage to this cortex selectively impairs learning to benefit someone else while leaving learning that benefits no one intact, and it also removes the usual advantage people show when learning for themselves. Within the damaged territory, subgenual cingulate involvement is tied to weaker updating from good outcomes for others and neighboring cingulate gyrus involvement to stronger updating from bad ones, so prosocial learning depends causally on this region and separates by the valence of the outcome rather than being a single capacity.

**Research question (LLM generated):** Whether the ventromedial prefrontal cortex is causally necessary for learning that benefits another person, and whether separate subregions support learning from good versus bad outcomes for others.

**Study focus (LLM generated):** Prosocial reinforcement learning; the causal role of vmPFC and its subregions (sgACC, ACCg) in learning to reward others versus self versus no one.

**Task description:** Participants completed a probabilistic reinforcement learning task choosing between two abstract symbols (75% vs 25% reward probability) across three interleaved recipient conditions: self (bonus for participant), other (bonus for anonymous other), and no one (control; points not converted to money). There were 144 trials total (48 per condition) with binary feedback (0 or 100 points).

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Self; own reward outcomes (points) on chosen symbol in each recipient condition. |
| Target (learns about) | Other (anonymous participant) in prosocial condition; self in self condition; world (no one) in control condition — specifically, which action/symbol maximizes reward for each recipient. |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | alpha_self_posPE, alpha_self_negPE, alpha_other_posPE, alpha_other_negPE, alpha_noone_posPE, alpha_noone_negPE, β (single temperature) |
| θ, social parameter | alpha_self_positive_PE |
| Y, fit to | Choice behavior |

## Computational level

**Players:** Single agent (participant), single-target per condition (self / anonymous other / no one); confederate posed as other participant.

**Agent constellation:** Dyadic-interactive (Participant completes a solo probabilistic reinforcement-learning task (choosing between two abstract symbols) across self/other/no-one recipient conditions. The 'other' (a confederate, met briefly during a one-time role-assignment procedure before the task) does not act, observe, or respond during the learning task itself -- they are simply a passive, fixed recipient of the participant's earned points, so there is no live social partner or target performing actions within the task, matching the Individual definition despite the socially-framed recipient manipulation.)

**Topic (LLM generated):** Affective, moral and prosocial learning; Modulators and contexts of learning; Prosocial and altruistic learning; Brain stimulation

**Agent goal:**

- Prediction: Predicting which of two abstract symbols is the 75% rewarded one in the current recipient condition, driven by separate learning rates for positive and negative prediction errors.
- Evaluation: Updating expected values of the two symbols separately for self, other and no one, with valence-specific learning rates that differed between vmPFC patients and controls.
- Action / policy: Choosing the symbol that maximizes reward for the currently cued recipient on each trial.

**Partner type:** human (Participants were anonymously introduced in person to another 'participant' (Player 2) who received the bonus money from prosocial trials; this person was in fact a paid confederate, and debriefing indicated no participant disbelieved the other player's existence.)

**Setting:** lab

**Stimuli:** Abstract symbols (Agathodaimon font letters), binary point feedback (0 or 100 points), recipient cue text.

**Keywords:** ventromedial prefrontal cortex, brain damage, lesion mapping, social learning, reinforcement learning, computational modelling

### Main results and effect sizes

- Main Results:
- vmPFC patients less accurate for other vs. no one (OR = 0.78, SE = 0.07, Z = -2.89, FDR p = 0.017)
- Group x recipient interaction (other vs. no one): vmPFC vs. HC (OR = 0.76 [0.63, 0.91], Z = -2.91); vmPFC vs. LC (OR = 0.67 [0.52, 0.86], Z = -3.13)
- vmPFC patients lost self-benefitting advantage: self vs. no one accuracy (OR = 0.96, BF01 = 3.61, substantial evidence for null)
- vmPFC patients had lower positive PE learning rates for other vs. no one compared to HC (OR = 0.84 [0.78, 0.91], Z = -4.36) and LC (OR = 0.87 [0.78, 0.97], Z = -2.58)
- vmPFC patients had higher negative PE learning rates for other vs. self compared to HC (OR = 1.06 [1.00, 1.12], Z = 2.11) and LC (OR = 1.13 [1.05, 1.22], Z = 3.16)
- VLSM: sgACC damage (area s24) associated with decreased other-no one positive PE LR difference (peak: +/-4, 20, -4; p = 0.005)
- VLSM: sgACC + ACCg damage associated with other-self negative PE LR difference (ACCg areas 24a'/b'; peak: +/-2, 34, 8; p = 0.017)

**Effect sizes:**

- Main Results:
- vmPFC patients less accurate for other vs. no one (OR = 0.78, SE = 0.07, Z = -2.89, FDR p = 0.017)
- Group x recipient interaction (other vs. no one): vmPFC vs. HC (OR = 0.76 [0.63, 0.91], Z = -2.91); vmPFC vs. LC (OR = 0.67 [0.52, 0.86], Z = -3.13)
- vmPFC patients lost self-benefitting advantage: self vs. no one accuracy (OR = 0.96, BF01 = 3.61, substantial evidence for null)
- vmPFC patients had lower positive PE learning rates for other vs. no one compared to HC (OR = 0.84 [0.78, 0.91], Z = -4.36) and LC (OR = 0.87 [0.78, 0.97], Z = -2.58)
- vmPFC patients had higher negative PE learning rates for other vs. self compared to HC (OR = 1.06 [1.00, 1.12], Z = 2.11) and LC (OR = 1.13 [1.05, 1.22], Z = 3.16)
- VLSM: sgACC damage (area s24) associated with decreased other-no one positive PE LR difference (peak: +/-4, 20, -4; p = 0.005)
- VLSM: sgACC + ACCg damage associated with other-self negative PE LR difference (ACCg areas 24a'/b'; peak: +/-2, 34, 8; p = 0.017)

### Source and target

| Role | Coded value |
|---|---|
| Source type | self [non-social] |
| Source content | outcome (reward/no reward feedback on chosen symbol) [non-social] |
| Target type | other (anonymous participant) [in prosocial condition] [social] |
| Target content | action/policy (which symbol to choose to maximize reward for each recipient) [social/non-social] |

## Algorithmic level

**Winning model:** Rescorla-Wagner with 6 learning rates (separate alpha_positive_PE and alpha_negative_PE for each of 3 recipients: self, other, no one) and 1 beta (6alpha1beta). Q(t+1)(s) = Q(t)(s) + alpha_[valence][recipient] x PE(t); PE(t) = r(t) - Q(t)(s); softmax with single beta.

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Rescorla-Wagner

**Class:** Prediction error learning

**MB / MF / Bayesian:** MF

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- alpha_self_positive_PE [S]: learning rate for positive PEs, self condition
- alpha_self_negative_PE [S]: learning rate for negative PEs, self condition
- alpha_other_positive_PE [S]: learning rate for positive PEs, other condition
- alpha_other_negative_PE [S]: learning rate for negative PEs, other condition
- alpha_no_one_positive_PE: learning rate for positive PEs, no one condition
- alpha_no_one_negative_PE: learning rate for negative PEs, no one condition
- beta: temperature/decision noise parameter (single for all conditions) (Mean fitted values not reported in text or supplement.)

**Update rule (LLM generated):**

```text
Q_{t+1}(s) = Q_t(s) + α_[positive/negative][agent] × PE_t (Eq. 4, Supplement 'Computational modelling'); PE_t = r_t − Q_t(s) (Eq. 2, Supplement); winning model ix – 6α1β
```

**Social term (LLM generated):**

```text
Q_{t+1}(s) = Q_t(s) + α_[positive/negative][agent] × PE_t (Eq. 4, Supplement), with the learning rate indexed by the reward recipient (self, other, no one) so that α_other, positive and α_other, negative govern prosocial learning
```

**Social parameter(s):** alpha_other_positive_PE [S] and alpha_other_negative_PE [S] — learning rates for positive and negative prediction errors specifically when learning to benefit another person. These are the parameters that differentiate prosocial from self-benefitting learning.

**Social parameter, fitted value:** alpha_self_positive_PE

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| 1alpha1beta | RW | 2 | LME/BICint/exceedance probability |
| 3alpha1beta | RW | 4 | LME/BICint/exceedance probability |
| 2alpha(S/O+N)1beta | RW | 3 | LME/BICint/exceedance probability |
| 2alpha(O/S+N)1beta | RW | 3 | LME/BICint/exceedance probability |
| 2alpha(N/S+O)1beta | RW | 3 | LME/BICint/exceedance probability |
| 3alpha3beta | RW | 6 | LME/BICint/exceedance probability |
| 0alpha1beta (WSLS) | Win-stay/lose-shift | 1 | LME/BICint/exceedance probability |
| 0alpha3beta (WSLS) | Win-stay/lose-shift | 3 | LME/BICint/exceedance probability |
| 6alpha_PE_1beta (WINNER) | RW (valence-split) | 7 | LME/BICint/exceedance probability |
| 6alpha_PE_3beta | RW (valence-split) | 9 | LME/BICint/exceedance probability |
| 4alpha_chosen_1beta | RW (chosen/unchosen) | 5 | LME/BICint/exceedance probability |
| 5alpha_chosen_1beta | RW (chosen/unchosen) | 6 | LME/BICint/exceedance probability |
| 6alpha_chosen_3beta | RW (chosen/unchosen) | 9 | LME/BICint/exceedance probability |

**Comparison metric:** Log Model Evidence (LME), exceedance probability (random-effects BMS), integrated BIC (BICint).

**Fitting method:** Individual-level fit (iterative MAP/expectation-maximization, run separately per group).

**Fitted data:** Choice behavior

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | Yes |
| 3. Simulate, simulate, simulate | Yes |
| 4. Fit the parameters | Yes |
| 5. Check parameter recovery | Yes |
| 6. Check model recovery | No |
| 7. Fit real data and compare models | Yes |
| 8. Validate the winning model | Yes |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | Partial |

## Implementation level

**fMRI model type:** none (lesion study with VLSM — voxel-based lesion-symptom mapping using permutation-based TFCE in FSL)

**Analysis type:** whole-brain (permutation-based VLSM with TFCE across all voxels with >= 5 patients damaged, Bonferroni corrected)

**Contrasts:**

- Positive PE learning rates: other - no one (sgACC, area s24)
- Positive PE learning rates: other - self (sgACC + lateral vmPFC, area 13)
- Positive PE learning rates: self - no one (lateral vmPFC, area 13)
- Negative PE learning rates: other - self (ACCg areas 24a'/b' + sgACC areas s24/25)
- Negative PE learning rates: self - no one (area 14c)

**Key regions:** vmPFC, mPFC, ACC, sgACC

**Regions, atlas parcels of the reported peaks (LLM generated):** vmPFC, striatum, ACC

### Peak coordinates (MNI)

| Region | x | y | z |
|---|---:|---:|---:|
| Positive PE, Other - Self (vmPFC/sgACC) | 8 | 32 | -20 |
| Positive PE, Self - No one (lateral vmPFC area 13) | 8 | 26 | -12 |
| Negative PE, Other - Self | 8 | 6 | -16 |

## Study methodology, limitations and future directions

**Study design:** experiment (reward recipient condition (self / other / no one) crossed with participant group (vmPFC lesion vs lesion-control vs healthy-control))

**Field of study:** Neuroscience

**Method:** Behavioral (lesion study with VLSM)

**Population:** mixed (37–76)

**Sample size:** N = 173 (28 vmPFC lesion patients, ages 37-76, mean = 57, 15 females; 21 lesion controls, ages 28-74, mean = 56, 13 females; 124 healthy controls, ages 20-80, mean = 53, 71 females). Groups matched on age, gender, empathy; vmPFC group matched to both controls on cognitive ability and apathy.

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Role of modeling:** outcome / biomarker (Fitted learning rates were used as outcomes compared across groups and recipient conditions: vmPFC patients had lower positive-PE learning rates for other vs no one and higher negative-PE learning rates for other vs self relative to controls.)

**Code / repository:** not reported

**Limitations (from the paper):**

- Both social behaviours and reinforcement learning rely on large networks of interconnected cortical and subcortical regions
- the study investigated location of function within vmPFC but did not examine how these regions interact during prosocial learning
- lesion mapping analyses could reveal additional areas of specialisation with a larger sample
- considerable variability in the structure of vmPFC between individuals means sharp anatomical boundaries cannot be confirmed
- reliance on natural lesions caused by vascular or haemorrhagic pathology leads to correlations among voxels that can bias estimated locations
- no predefined hypothesis about lateralisation so lesions were mirrored
- future studies with larger samples needed to investigate functional lateralisation
- more complex learning tasks with forgetting rates could assess whether prosocial learning impairments become more pronounced.

**Future directions (from the paper):**

- Since sgACC activity has been associated with other types of social learning, future studies could examine the causality of sgACC and the role of oxytocin in these processes.
- In light of the current findings, it would be interesting to see how deep brain stimulation of the sgACC in patients with depression influences prosocial behavior and learning.
- Novel techniques such as focused ultrasound stimulation could be used to target the sgACC and ACCg and further reveal their respective roles in prosocial learning.
- Future studies should also assess whether impairments in prosocial learning differ in more complex learning tasks, for instance when learning about more than two symbols at a time or when having to hold items in working memory.
- It would be important for future research to examine how interconnected regions such as the ventral striatum and amygdala interact with vmPFC during prosocial learning.
- Future studies with larger samples of patients with focal lesions could investigate functional lateralisation of the vmPFC, particularly the sgACC and ACCg in prosocial learning and decision-making.
- It would be important to examine how focal lesions affect the influence of social information such as advice, opinion, and preferences on choices.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: none; target: partly; context: partly |
| Algorithmic | parametric; target |
| Neural | dedicated |

## Fields flagged low or medium confidence

- model_params mean fitted values: LOW — not reported in main text or supplement; only group-level statistical comparisons available
- model recovery (WC rule 6): HIGH confidence it was NOT done — no mention of model confusion matrix
- preregistered: MEDIUM — not mentioned; likely not preregistered
- coordinates: HIGH — extracted from Supplementary Table 9; note these are VLSM peaks (lesion-symptom mapping), not fMRI activation peaks

---

Study ID `ad608a8ef93ad42b6_s1` · [Open this study on the review website](../index.html#paper/gueguen2025a)
