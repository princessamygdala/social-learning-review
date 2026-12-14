# Will et al. (2017)

**Neural and computational processes underlying dynamic changes in self-esteem**

Will, G.-J., Rutledge, R. B., Moutoussis, M., & Dolan, R. J. (2017). Neural and computational processes underlying dynamic changes in self-esteem. *eLife*, *6*, e28098. https://doi.org/10.7554/eLife.28098

2017 · peer-reviewed journal · [DOI: 10.7554/eLife.28098](https://doi.org/10.7554/eLife.28098)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 3

Tags: fMRI · neural, Healthy adults, Neuroscience

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Self-esteem behaves like a learned quantity, moving with the gap between expected and received approval and weighted toward recent feedback. The errors appear in striatal and subgenual circuitry while the resulting change in self-worth is expressed in ventromedial prefrontal cortex, and people higher in interpersonal vulnerability show amplified insular responses, which gives a mechanistic route from social evaluation to beliefs about the self.

**Research question (LLM generated):** Whether momentary self-esteem is updated by prediction errors about social approval in the way that value is updated by reward.

**Study focus (LLM generated):** Social approval learning / self-esteem updating from social evaluative feedback

**Task description:** Participants received approval (thumbs up) or disapproval (thumbs down) feedback ostensibly from 184 strangers sorted into four groups with different approval rates (85%, 70%, 30%, 15%). On each trial, participants predicted whether a rater would like them, received feedback, and every 2-3 trials reported their current self-esteem on a visual analogue scale.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Other (strangers); approval/disapproval social evaluative feedback |
| Target (learns about) | Self; own social worth (state self-esteem) |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | w0, w1, σ, η, ESV0 (bias), T, γ, ESV_1(1), ESV_4(1) |
| θ, social parameter | \$w_1\$ |
| Y, fit to | choice behavior + self-report ratings (self-esteem) |

## Computational level

**Players:** Single agent (participant), multi-target (184 ostensible strangers; 4 groups based on approval rates)

**Agent constellation:** Group (Feedback is ostensibly derived from 184 strangers sorted into four approval-rate groups; many others provide feedback across the task with no explicit network/graph structure and no strict sequential-chain ordering.)

**Topic (LLM generated):** Self in the social world; Social approval and self-esteem

**Agent goal:**

- Prediction: Predicting on each trial whether the named rater (cued by their group color) will like or dislike the participant, with expected social value per group updated by a learning rate applied to social approval prediction errors.
- Evaluation: Updating momentary self-worth (state self-esteem reported every 2-3 trials) as a weighted, exponentially forgetting sum of recent social approval prediction errors.

**Partner type:** artificial (Feedback was ostensibly from 184 real strangers who had viewed the participant's online character profile, but approval was in fact predetermined by experimenter-assigned group probabilities (85/70/30/15%), i.e. a scripted rather than a live human counterpart.)

**Setting:** lab

**Stimuli:** Names with color-coded group cues, thumbs up/down feedback symbols, visual analogue self-esteem rating scale

### Main results and effect sizes

- Main Results:
- Participants adapted predictions about being liked based on rater group (F(3,117) = 209.47, $\eta_p^2$ = 0.843)
- RW model explained choice behavior (mean \$r^2\$ = 0.40)
- Self-esteem changes depended on both valence (r = 0.18) and expectations (r = -0.06, after regressing out valence)
- Winning self-esteem model captured dynamic changes in self-esteem (mean \$r^2\$ = 0.32)
- SPEs correlated with activity in bilateral ventral striatum/sgACC (Z = 4.65, k = 1172, p = 0.005 FWE)
- Self-esteem updates correlated with vmPFC activity (BA 14m/pgACC; Z = 3.51, k = 868, p = 0.047 FWE)
- Interpersonal vulnerability associated with enhanced SPE responses in left anterior insula (Z = 4.15, k = 5463, p < 0.001 FWE)
- Vulnerability associated with greater insula-vmPFC coupling during self-esteem updates (Z = 5.16, k = 78570, p < 0.001 FWE)
- CCA yielded one significant canonical dimension linking computational parameters to symptoms (Wilks's $\lambda$ = 0.01, canonical correlation = 0.87)

**Effect sizes:**

- $\eta_p^2$ = 0.843 (group effect on predictions); mean \$r^2\$ = 0.40 (RW model fit to choices); mean \$r^2\$ = 0.32 (self-esteem model fit); canonical correlation = 0.87 (CCA); Z = 4.65 (SPE in VS/sgACC); Z = 3.51 (self-esteem update in vmPFC); Z = 4.15 (vulnerability x SPE in insula); Z = 5.16 (vulnerability x insula-vmPFC PPI)

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (184 strangers / raters from 4 groups) [social] |
| Source content | outcome (approval/disapproval feedback) [social] |
| Target type | self [social] |
| Target content | state (self-evaluative belief; state self-esteem) [social] |

## Algorithmic level

**Winning model:** Exponential kernel regression: Self-esteem(t) = \$w_0\$ + \$w_1\$ $\sum_{j=1}^{t} \gamma^{t-j}$ SPE\$_j\$ + $\epsilon$; with SPEs derived from RW model with learning rate $\eta$, bias ESV\$_0\$, temperature T, and initial ESVs. 9 free parameters total.

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Rescorla-Wagner

**Class:** Prediction error learning

**MB / MF / Bayesian:** MF

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- \$w_0\$ (baseline self-esteem): mean = 0.73, SD = 0.16
- \$w_1\$ (weight on SPEs) [S]: mean = 0.04, SD = 0.03
- $\sigma$ (Gaussian noise term): mean = 0.08, SD = 0.04
- $\eta$ (learning rate): mean = 0.04, SD = 0.08
- ESV\$_0\$ (response bias / positive bias parameter) [S]: mean = 0.42, SD = 0.25
- T (decision temperature): mean = 0.12, SD = 0.35
- $\gamma$ (forgetting factor): mean = 0.66, SD = 0.35
- ESV\$_1\$(1) (initial approval belief, most positive group): fitted, value not separately reported
- ESV\$_4\$(1) (initial approval belief, least positive group): fitted, value not separately reported
- Average initial approval beliefs: mean = 0.64, SD = 0.24
- Range initial approval beliefs: mean = 0.34, SD = 0.29

**Update rule (LLM generated):**

```text
Self-esteem(t) = w_0 + w_1 Σ_{j=1}^{t} γ^{t−j} SPE_j + ε (Eq. 1); SPE_t = Social feedback − ESV_t (Eq. 2); ESV^k_{t+1} = ESV^k_t + η SPE_t (Eq. 3); p_L = 1 / (1 + e^{−(ESV/T + ESV_0)}) (Eq. 4) (Results p. 5 for Eq. 1; Materials and methods, 'Computational models', p. 13 for Eqs. 2–4)
```

**Social term (LLM generated):**

```text
SPE_t = Social feedback − ESV_t (Eq. 2), where social feedback was 1 for approval, −1 for disapproval and 0 for 'no feedback', and ESV_t is the expected social approval from the rater's group k (Materials and methods, p. 13)
```

**Social parameter(s):** \$w_1\$ (weight on social prediction errors — captures how strongly SPEs influence self-esteem updates); ESV\$_0\$ (positive bias parameter — captures persistent belief about being liked/disliked, the "extra credit" people give themselves)

**Social parameter, fitted value:** \$w_1\$ = 0.04 (SD = 0.03)

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| Model 1: Learning and positive bias (WINNING) | RW + exponential kernel regression | 9 | BIC = -633 |
| Model 2: Learning, but no bias | RW + exponential kernel regression | 8 | BIC = -378 |
| Model 3: Correct initial beliefs about approval | Exponential kernel regression (no learning) | 7 | BIC = 409 |
| Model 4: Separate term for expectations | RW + exponential kernel regression (separate expectation term) | 10 | BIC = -502 |
| Model 5: Free initial beliefs about approval (self-esteem only) | Exponential kernel regression | 5 | BIC = -5671 |
| Model 6: Outcome valence only (self-esteem only) | Exponential kernel regression (no expectations) | 7 | BIC = -5581 |

**Comparison metric:** BIC (Bayesian Information Criterion), summed across participants

**Fitting method:** individual-level-fit (maximum likelihood fitting with flat priors, parameters fitted per participant)

**Fitted data:** choice behavior + self-report ratings (self-esteem)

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
| 10. Report results transparently | Partial |

## Implementation level

**fMRI model type:** model-based fMRI (parametric regressors) + PPI

**Analysis type:** whole-brain (with PPI using 6mm sphere seed derived from whole-brain analysis)

**Contrasts:**

- SPE parametric modulator at feedback onset → bilateral ventral striatum/sgACC (Z = 4.65, p = 0.005 FWE)
- Self-esteem update parametric modulator at feedback onset → vmPFC (BA 14m/pgACC BA 32pl) (Z = 3.51, p = 0.047 FWE)
- Interpersonal vulnerability x SPE → left anterior insula/IFG (Z = 4.15, p < 0.001 FWE)
- PPI: Insula seed x self-esteem update, modulated by vulnerability → vmPFC (BA 14m) (Z = 5.16, p < 0.001 FWE)

**Key regions:** VS, striatum, vmPFC, mPFC, OFC, ACC, sgACC, insula, AI, IFG

**Regions, atlas parcels of the reported peaks (LLM generated):** striatum, vmPFC

### Peak coordinates (MNI)

| Region | x | y | z |
|---|---:|---:|---:|
| Ventral striatum/sgACC (left peak) | -8 | 21 | -5 |
| Ventral striatum/sgACC (right peak) | 5 | 20 | -8 |
| vmPFC (medial OFC BA 14m / pgACC BA 32pl) | -6 | 33 | -15 |
| Left anterior insula / IFG | -44 | 11 | 9 |
| vmPFC (PPI, insula-vmPFC coupling) | 11 | 32 | -11 |

## Study methodology, limitations and future directions

**Study design:** experiment (expected social approval via feedback probability across rater groups (85/70/30/15% approval))

**Field of study:** Neuroscience

**Method:** fMRI

**Population:** healthy adults (M=23.3)

**Sample size:** N = 40 (from original 44; 4 excluded for falling asleep during scanning); mean age = 23.3, SD = 3.2, 14 male

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Role of modeling:** mediator / correlate (Self-esteem updated via social prediction errors driven by the feedback-probability manipulation; canonical correlation linked the parameters to symptoms, with weight on SPEs (w1) and range of initial approval beliefs loading positively on an 'interpersonal vulnerability' dimension and baseline self-esteem loading negatively.)

**Code / repository:** not reported

**Limitations (from the paper):**

- Authors acknowledge: the study does not disentangle separate contributions of ventral striatum and sgACC to self-related learning through interactions with others
- whether psychiatric patients fall at the extreme end of the "interpersonal vulnerability" dimension remains a question for future research
- the CCA-identified questionnaire weighting needs prospective validation as a predictor of mental health outcomes.

**Future directions (from the paper):**

- A goal for future research is to disentangle the different contributions of ventral striatum and sgACC during learning about the self through interactions with others.
- These findings lead to a new testable hypothesis, namely that self-esteem encompasses a form of learning signal that we use to gauge our social standing in new environments.
- A question for future research is whether psychiatric patients, especially those suffering from internalizing disorders like depression or anxiety, fall at the extreme end of the 'interpersonal vulnerability' dimension that we identified.
- This questionnaire weighting, which relates to both our new self-esteem computational model and the neural responses to social feedback processing, might index risk of future mental health outcomes.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: partly; context: social |
| Algorithmic | parametric; source+target |
| Neural | dedicated |

## Fields flagged low or medium confidence

- coordinates_peak: MEDIUM confidence — main text coordinates extracted; Supplementary file 2 with full activation tables not accessible as a separate file
- wc_guidelines rule 3 (simulate): LOW confidence — no simulation described but cannot fully rule out it was done without reporting
- wc_guidelines rule 10 (transparent reporting): MEDIUM — eLife typically requires data sharing, but no explicit mention in paper text

---

Study ID `af767ae2e8dab68a9_s1` · [Open this study on the review website](../index.html#paper/will2017a)
