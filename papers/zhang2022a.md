# Zhang et al. (2022)

**A causal role of the human left temporoparietal junction in computing social influence during goal-directed learning**

Zhang, L., Kandil, F. I., Zhao, K., Fu, X., Lamm, C., Hilgetag, C. C., & Gläscher, J. (2025). A causal role of the human temporoparietal junction in computing social influence during goal-directed learning [Preprint]. Research Square. https://doi.org/10.21203/rs.3.rs-7836223/v1

2022 · preprint · [DOI: 10.21203/rs.3.rs-7836223/v1](https://doi.org/10.21203/rs.3.rs-7836223/v1) · [code/repository](https://github.com/lei-zhang/SIT_TMS)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 4

Tags: preprint, code available, stimulation · neural, Healthy adults, Neuroscience

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Disrupting the left temporoparietal junction reduced how much dissent from others shifted people's decisions while leaving intact their use of what others' choices revealed about value. The weighing of social consensus and the extraction of information from others' behavior are therefore separable, and only the former depends causally on this region.

**Research question (LLM generated):** Whether the left temporoparietal junction is causally required to turn others' disagreement into a change of one's own choice.

**Study focus (LLM generated):** Social influence learning / social influence on goal-directed learning

**Task description:** Participants made an initial choice between two abstract fractals in a probabilistic reversal learning task, then observed the choices of four simulated intelligent computer algorithms, and were allowed to adjust their final choice before receiving a binary reward outcome. The task included multiple reward contingency reversals (every 8-12 trials) to maintain uncertainty and incentivize learning from others.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Group (4 simulated co-players); others' choices (dissenting social information) and others' choice histories (observational learning) |
| Target (learns about) | World; optimal choice in a probabilistic reversal learning environment |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | α, β(V_self), β(V_other), β(bias), β(V_chosen − V_unchosen), β(N_against) |
| θ, social parameter | beta |
| Y, fit to | Choice behavior (Choice 1: which option selected; Choice 2: switch/stay) |

## Computational level

**Players:** Single agent (participant), multi-target (4 computer algorithms simulating intelligent co-players)

**Agent constellation:** Group (On each trial the participant observes and adjusts their choice in response to 4 co-players simultaneously (framed to participants as other players, though implemented as simulated computer algorithms); multiple simultaneous others with no explicit network or hierarchy structure among them.)

**Topic (LLM generated):** Norms, conformity and collective influence; Learning strategies, modalities and selection; Modulators and contexts of learning; Conformity and majority influence; Observational learning; Brain stimulation

**Agent goal:**

- Prediction: Predicting which of two abstract fractals is currently the rewarded option across reversals occurring every 8-12 trials.
- Evaluation: Combining value from direct fictitious-update reinforcement learning (V_self) with vicarious value from the four players' recent choice preferences (V_other) into the option value for Choice 1.
- Action / policy: Deciding at Choice 2 whether to switch or stay, as a function of group dissension N_against against the distinctiveness of one's own value estimates (V_chosen - V_unchosen).

**Partner type:** artificial (Four co-players that participants were told were intelligent computer algorithms able to learn from reward and from others' choices; they were in fact simulated from the authors' earlier fitted model.)

**Setting:** lab

**Stimuli:** Abstract fractals (3 pairs, counterbalanced), binary reward/punishment outcomes, human face icons representing computer algorithms

### Main results and effect sizes

- Main Results:
- Stimulation x consensus interaction on choice switch probability (F(4,180) = 3.90, eta-squared not reported; significant interaction)
- Left TPJ disruption reduced choice switch probability relative to right TPJ in 4:0 consensus condition (t(64) = 3.587, Tukey corrected)
- Left TPJ disruption reduced beta(N_against) relative to right TPJ (t(60) = 4.407, Tukey corrected) and vertex (t(60) = 2.626, Tukey corrected)
- No difference across stimulation sites for beta(V_other) (F(1,30) = 3.718; BF10 = 0.106, supporting null)
- Left TPJ disruption weakened predictability of beta(N_against) on switch probability (b = 0.063 vs vertex b = 0.109 vs rTPJ b = 0.084; Wald test lTPJ vs vertex: Bonferroni-corrected significant)
- Left TPJ stimulation increased RT in 4:0 consensus condition (beta_lTPJ x consensus_4:0 = 0.197)

**Effect sizes:**

- Main Results:
- Stimulation x consensus interaction on choice switch probability (F(4,180) = 3.90, eta-squared not reported; significant interaction)
- Left TPJ disruption reduced choice switch probability relative to right TPJ in 4:0 consensus condition (t(64) = 3.587, Tukey corrected)
- Left TPJ disruption reduced beta(N_against) relative to right TPJ (t(60) = 4.407, Tukey corrected) and vertex (t(60) = 2.626, Tukey corrected)
- No difference across stimulation sites for beta(V_other) (F(1,30) = 3.718; BF10 = 0.106, supporting null)
- Left TPJ disruption weakened predictability of beta(N_against) on switch probability (b = 0.063 vs vertex b = 0.109 vs rTPJ b = 0.084; Wald test lTPJ vs vertex: Bonferroni-corrected significant)
- Left TPJ stimulation increased RT in 4:0 consensus condition (beta_lTPJ x consensus_4:0 = 0.197)

### Source and target

| Role | Coded value |
|---|---|
| Source type | group (4 computer algorithms simulating other players) [social] |
| Source content | action/policy (others' choices, specifically dissenting choices) [social] |
| Target type | world (which option is more rewarding) [non-social] |
| Target content | outcome (reward contingencies via value updating) [non-social] |

## Algorithmic level

**Winning model:** M4: Fictitious RL (direct learning) + others' action preference (social learning) + social influence for choice adjustment. 6 params per condition: alpha (learning rate), beta(V_self), beta(V_other), beta(bias), beta(V_chosen - V_unchosen), beta(N_against)

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Rescorla-Wagner

**Class:** Prediction error learning + social influence integration

**MB / MF / Bayesian:** MF

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- alpha: learning rate for fictitious RL update (lTPJ: 0.25 [0.15, 0.38]; Vertex: 0.30 [0.20, 0.41]; rTPJ: 0.23 [0.12, 0.33])
- beta(V_self): weight for direct learning values (lTPJ: 1.85; Vertex: 1.73; rTPJ: 1.92)
- beta(V_other) [S]: weight for social learning values (lTPJ: 0.45; Vertex: 0.43; rTPJ: 0.50)
- beta(bias): switching bias/intercept (lTPJ: -2.06; Vertex: -2.17; rTPJ: -2.49)
- beta(V_chosen - V_unchosen): value difference weight for switching (lTPJ: -0.65; Vertex: -0.56; rTPJ: -0.76)
- beta(N_against) [S]: social influence weight for dissenting choices (lTPJ: 0.87; Vertex: 1.01; rTPJ: 1.50)

**Update rule (LLM generated):**

```text
STAR Methods 'Computational modeling', Eq. (5) (bioRxiv p. 17; equations are images, read from the rendered page): δ_chosen, C2, t = R_t − V_chosen, C2, t; δ_unchosen, C2, t = −R_t − V_unchosen, C2, t; V_chosen, C2, t+1 = V_chosen, C2, t + α δ_chosen, C2, t; V_unchosen, C2, t+1 = V_unchosen, C2, t + α δ_unchosen, C2, t; Choice 1: C1_t ~ Categorical(Softmax(β_V 𝕍_t)) (Eq. 6)
```

**Social term (LLM generated):**

```text
Eq. (9) (p. 18): V_t(switch) = β_bias + β_vdiff(V_chosenC1, t − V_unchosenC1, t) + β_against N_against, t, 'where N_against, t denoted the amount of dissenting social information relative to each participant's Choice 1 on trial t'; Eq. (10): 𝕍_t = β_vself 𝕍_self, t + β_vother 𝕍_other, t; M4 (winning) Eqs. (15)–(16): ρ_s, t(A) = I_0.5(1 + Σ_{t=T−2}^{T} C2_B, s, t, 1 + Σ_{t=T−2}^{T} C2_A, s, t), ρ_s, t(B) = 1 − ρ_s, t(A); V_other, t+1(A) = Σ_{s=1}^{4} ρ_s, t(A), V_other, t+1(B) = Σ_{s=1}^{4} ρ_s, t(B); normalised by Eq. (14): V_other, t+1(A) = 2Φ(V_other, t+1(A)) − 1
```

**Social parameter(s):** - beta(N_against): degree to which dissenting social information (number of others choosing opposite option) influences choice switching. KEY parameter: reduced by left TPJ disruption. - beta(V_other): weight of vicarious value (from others' action preference) integrated into own valuation. NOT affected by TPJ disruption.

**Social parameter, fitted value:** beta = 0.45

### Model comparison

- M1: Fictitious RL (non-social baseline), 4 params, LOOIC delta = 283, weight = 0
- M2: M1 + social influence only, 5 params, LOOIC delta = 117, weight = 0
- M3: M2 + others' RL update (4 independent RL agents for others), 8 params, LOOIC delta = 100, weight = 0
- M4 (winning): M2 + others' action preference, 6 params, LOOIC delta = 0 (reference), weight = 0.811
- M5: M2 + others' current reward, 6 params, LOOIC delta = 35, weight = 0.189
- M6: M2 + others' cumulative reward, 7 params, LOOIC delta = 80, weight = 0

**Comparison metric:** LOOIC (Leave-One-Out Information Criterion) + Bayesian model averaging with Bayesian bootstrap (model weights)

**Fitting method:** Individual-level fit via hierarchical Bayesian analysis (HBA using Stan/HMC with within-subject effect coding)

**Fitted data:** Choice behavior (Choice 1: which option selected; Choice 2: switch/stay)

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
| 8. Validate the winning model | Partial |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | Yes |

## Implementation level

**fMRI model type:** none (TMS study; no neuroimaging conducted in this study)

**Analysis type:** N/A (no neuroimaging in current study)

**Contrasts:**

- N/A (no neuroimaging
- TMS stimulation sites were based on coordinates from prior fMRI study Zhang & Gläscher, 2020)

**Key regions:** TPJ

### Peak coordinates (MNI)

| Region | x | y | z |
|---|---:|---:|---:|
| Left TPJ (stimulation target from prior study) | -48 | -62 | 30 |
| Right TPJ (stimulation target from prior study) | 50 | -60 | 34 |

## Study methodology, limitations and future directions

**Study design:** experiment (continuous theta-burst stimulation site (left TPJ vs right TPJ vs vertex control), within-subject)

**Intervention:** cTBS (continuous theta-burst TMS) to left/right TPJ

**Field of study:** Neuroscience

**Method:** TMS (cTBS) / behavioral

**Population:** healthy adults

**Sample size:** N = 31 (17 females); 40 recruited, 9 excluded (1 prior participation, 1 low motor threshold, 3 technical failures, 1 no choice adjustment, 4 excessive missed responses). Within-subject design: each participant underwent all 3 cTBS conditions.

**Publication type:** preprint

**Preregistered:** Not reported

**Role of modeling:** target (Disrupting left TPJ significantly decreased the social-influence parameter β(N_against) relative to right TPJ and vertex, whereas the social-learning parameter β(V_other) was unchanged across stimulation sites.)

**Code / repository:** [https://github.com/lei-zhang/SIT_TMS](https://github.com/lei-zhang/SIT_TMS)

**Limitations (from the paper):**

- Authors acknowledge: potential attentional confound of TPJ stimulation (TPJ involved in dorsal attention network), though they argue against this based on stimulation site selection from mentalizing maps, spatial separability of attention vs ToM regions, and non-zero V_other across conditions
- reduced connectivity between left TPJ and vmPFC/ACC is speculative and requires future combined TMS-fMRI experiments
- the study did not involve real human co-players.

**Future directions (from the paper):**

- It is plausible to infer a reduced connectivity pattern between left TPJ and vmPFC/ACC based on the current TMS data
- this reduced connectivity pattern remains speculative and future combined TMS-fMRI experiments will be required.
- In future brain stimulation studies of the TPJ, it would be desirable to measure the representation of social information and attentional processing simultaneously to investigate potential interaction effects more directly.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: none; context: none |
| Algorithmic | parametric; source+target |
| Neural | dedicated |

## Fields flagged low or medium confidence

- effect_size: MEDIUM — F-values and t-values reported but standardized effect sizes (Cohen's d, eta-squared) not consistently provided
- publication_type: HIGH — clearly a bioRxiv preprint; should check if subsequently published in a peer-reviewed journal
- coordinates_peak: MEDIUM — coordinates are TMS stimulation targets from a prior study, not activation peaks from the current study
- wc_3 (simulate): MEDIUM — algorithms were simulated from prior model but no dedicated simulation study for current model set

## Task figure

![Task figure](../task_figures/a3c64dbb044e603a3.jpg)

Automatically extracted from the paper PDF: the largest image on the page carrying the Figure 1 caption. Occasionally this is the wrong panel.

---

Study ID `a3c64dbb044e603a3_s1` · [Open this study on the review website](../index.html#paper/zhang2022a)
