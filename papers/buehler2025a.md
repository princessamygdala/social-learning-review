# Buehler et al. (2025)

**Autistic traits relate to reduced reward sensitivity in learning from point-light displays (PLDs)**

Buehler, R., Potocar, L., Mikus, N., & Silani, G. (2025). Autistic traits relate to reduced reward sensitivity in learning from point-light displays (PLDs). *Royal Society Open Science*, *12*, 241349. https://doi.org/10.1098/rsos.241349

2025 · peer-reviewed journal · [DOI: 10.1098/rsos.241349](https://doi.org/10.1098/rsos.241349) · [code/repository](https://github.com/raimund-buehler/RALT_final.nosync)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 4

Tags: preregistered, code available, behavioral, Healthy adults, Neuroscience

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Higher autistic traits were associated with placing less value on positive feedback rather than with slower updating, and the difference was not reliably confined to the social feedback condition. This points to a valuation difference rather than a difference in the learning mechanism, and provides only weak support for the idea that it is specifically social.

**Research question (LLM generated):** Whether autistic traits relate to how people learn from social as opposed to non-social feedback.

**Study focus (LLM generated):** Social reinforcement learning; individual differences in autistic traits relating to reward sensitivity vs. learning rate parameters when learning from social (facial point-light displays) vs. non-social (symbol point-light displays) feedback.

**Task description:** Participants categorized random two-digit numbers into arbitrary groups (A or B) and received probabilistic feedback (85/15 contingency) via point-light displays -- happy/angry facial PLDs in social blocks and check mark/cross PLDs in non-social blocks. They completed 4 blocks of 6 trials each (2 social, 2 non-social, interleaved), totaling 96 trials.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | World; probabilistic reward feedback (social: facial emotion PLDs; non-social: symbol PLDs) |
| Target (learns about) | World; stimulus-category associations (correct categorization of numbers) |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | α_win, α_loss, ρ_win, ρ_loss, θ_win, θ_loss |
| θ, social parameter | rho |
| Y, fit to | choice behavior |

## Computational level

**Players:** Single agent (participant), no social partner (feedback is automated PLD stimuli)

**Agent constellation:** Individual (Single learner categorizing numbers and receiving automated point-light-display feedback (happy/angry faces or check/cross); no live social partner or target is present in the task at all, even though feedback content is socially framed (emotional faces).)

**Topic (LLM generated):** Advice, instruction and communicated information; Evaluative feedback from an agent; Motivation and social value orientation [medium confidence]

**Agent goal:**

- Prediction: Predicting which category label (A or B) for each two-digit number will be followed by rewarding feedback, under an 85/15 probabilistic contingency.
- Evaluation: Assigning internal value to the received feedback, formalized as the reward sensitivity parameter rho scaling the outcome, separately for happy/angry facial PLDs and check/cross PLDs.

**Partner type:** none (No social counterpart. Feedback was pre-generated point-light display animations (facial expressions or symbols); participants did not believe another person was responding to them.)

**Setting:** lab

**Stimuli:** Point-light displays (PLDs) depicting facial emotional expressions (happy/angry) for social condition; check marks and crosses for non-social condition; two-digit numbers as classification stimuli

**Keywords:** autistic traits, autism spectrum disorder, reinforcement learning, social motivation, biological motion, predictive coding

### Main results and effect sizes

- Trial number significantly predicted correct responses (OR = 1.10, 95% CI [1.06, 1.14])
- No significant main effect of block type on performance (OR = 0.81, 95% CI [0.61, 1.09])
- No significant AQ x block type interaction on performance (OR = 1.03, 95% CI [0.97, 1.10])
- Higher AQ predicted reduced reward sensitivity in win domain (rho_win: OR = 0.79, 95% CI [0.64, 0.98]; permutation p = 0.003)
- Simple slope: AQ effect on rho_win significant in social blocks (OR = 0.95, 95% CI [0.90, 0.999]) but not non-social blocks (OR = 0.96, 95% CI [0.91, 1.01]); however, interaction was not significant (p = 0.74)
- AQ positively associated with theta_loss (beta = 0.148, r = 0.27) but model assumptions violated
- No AQ effects on alpha_win, alpha_loss, or rho_loss

**Effect sizes:**

- OR = 0.79 (AQ on rho_win); r = 0.27 (AQ on theta_loss); OR = 1.10 (trial number on correct responses)

### Source and target

| Role | Coded value |
|---|---|
| Source type | world (task feedback) [social in social condition; non-social in non-social condition] |
| Source content | outcome (binary reward/no-reward feedback) [non-social] |
| Target type | world (stimulus-category associations) [non-social] |
| Target content | action/policy (correct categorization of numbers into groups A/B) [non-social] |

## Algorithmic level

**Winning model:** Rescorla-Wagner (separate alpha and rho for win/loss x social/non-social; 1 theta per condition domain; 6 params per participant total)  RPE(t) = rho * Outcome(t) - P_A(t) P_A(t+1) = P_A(t) + alpha * RPE(t) P(Choice_A, t+1) = 1 / (1 + exp(-theta * (P_A - P_B)))

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Rescorla-Wagner

**Class:** Prediction error learning

**MB / MF / Bayesian:** MF

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- alpha (learning rate) [0, 1]: estimated separately for win and loss domains. Captures weighting of prediction errors.
- rho (reward sensitivity) [0, 1]: estimated separately for win and loss domains. Scales the outcome to capture internal reward value. [S] in social condition.
- theta (inverse temperature) [1, 50]: captures explore/exploit trade-off. Estimated separately for win/loss.
- Parameters estimated separately for social and non-social conditions, resulting in 6 parameters per participant.
- Mean fitted values not reported in text (distributions shown in Figure 4 histograms only).

**Update rule (LLM generated):**

```text
RPE(t) = ρ · Outcome(t) − P_A(t) (Eq. 2.2); P_A(t+1) = P_A(t) + α · RPE(t) (Eq. 2.3); P(Choice_A, t+1) = 1 / (1 + e^{−θ(P_A − P_B)}) (Eq. 2.4) (Section 2.5 Computational modelling, pp. 5-6)
```

**Social term (LLM generated):**

```text
No separate social term: the same equations are fitted separately for social (PLD emotional feedback) and non-social blocks, 'The outcome is coded as a binary variable (0 for no reward and 1 for reward reception) and is scaled by the reward sensitivity parameter ρ' (Eq. 2.2, p. 5); ρ_win in social blocks is the parameter related to autistic traits
```

**Social parameter(s):** rho (reward sensitivity) -- in the social condition, captures the internal value assigned to social PLD feedback (facial emotion expressions). Higher AQ associated with lower rho_win in social blocks.

**Social parameter, fitted value:** rho (range 0–1)

### Model comparison

Only one model tested (Rescorla-Wagner with rho, alpha, theta). No model comparison performed.

**Comparison metric:** N/A -- only one model tested. Model fit assessed visually (predicted vs. observed learning curves, Figure 2b, c).

**Fitting method:** individual-level-fit (MLE using scipy minimize with TNC method, with elastic net regularization lambda=0.01)

**Fitted data:** choice behavior

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | No |
| 3. Simulate, simulate, simulate | No |
| 4. Fit the parameters | Yes |
| 5. Check parameter recovery | No |
| 6. Check model recovery | No |
| 7. Fit real data and compare models | No |
| 8. Validate the winning model | Partial |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | Yes |

## Study methodology, limitations and future directions

**Study design:** experiment (within-task social vs non-social point-light feedback blocks (win/loss domain) in a probabilistic RL task)

**Field of study:** Neuroscience

**Method:** behavioral

**Population:** healthy adults (M=26.51)

**Sample size:** N = 63 (from 74 recruited; 36 female, 27 male; mean age = 26.51, SD = 6.76, range up to 63 years)

**Publication type:** peer-reviewed journal

**Preregistered:** Yes (OSF: https://osf.io/tgcqm; deviations from preregistration documented in supplement)

**Role of modeling:** outcome / biomarker (Rescorla-Wagner parameters were fitted separately per condition and used as outcomes: reward sensitivity ρwin was (trend) lower in social vs non-social blocks and significantly lower with higher autistic traits (AQ), while learning rates showed no AQ effect.)

**Code / repository:** [https://github.com/raimund-buehler/RALT_final.nosync](https://github.com/raimund-buehler/RALT_final.nosync)

**Limitations (from the paper):**

- Observed differences in parameter values did not reflect in raw learning performance
- potential confound of working memory capacity not measured
- sample consisted of neurotypical individuals without ASD diagnosis, limiting generalizability to clinical population
- compensatory cognitive strategies may have masked emotion recognition differences
- facial PLDs conveyed less emotional information via eyes than mouth
- abstract visual stimuli may have increased difficulty differentially across AQ groups.

**Future directions (from the paper):**

- assess and control for working memory capacity
- apply RL from PLDs with fMRI to dissociate learning rates and reward sensitivity
- extend from neurotypical controls to ASD participants
- relate FFA / ventral striatum / vmPFC activation to model parameters

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: none; target: none; context: partly |
| Algorithmic | parametric; target |
| Neural | no imaging |

## Fields flagged low or medium confidence

- model_params (MEDIUM): Mean fitted values not reported numerically, only shown in histograms
- model_comparison_metric (LOW): No model comparison performed at all
- winning_model (MEDIUM): Called "winning" but is the only model tested
- ecological_validity (MEDIUM): Judgment based on task description

## Task figure

![Task figure](../task_figures/afd0df0cd14192101.jpg)

Automatically extracted from the paper PDF: the largest image on the page carrying the Figure 1 caption. Occasionally this is the wrong panel.

---

Study ID `afd0df0cd14192101_s1` · [Open this study on the review website](../index.html#paper/buehler2025a)
