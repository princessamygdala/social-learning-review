# Vanyukov et al. (2019), Study 3 of 3

**Neurocomputational mechanisms of adaptive learning in social exchanges**

Vanyukov, P. M., Hallquist, M. N., Delgado, M. R., Szanto, K., & Dombrovski, A. Y. (2019). Neurocomputational mechanisms of adaptive learning in social exchanges. *Cognitive, Affective, & Behavioral Neuroscience*, *19*, 985–997. https://doi.org/10.3758/s13415-019-00697-0

2019 · peer-reviewed journal · [DOI: 10.3758/s13415-019-00697-0](https://doi.org/10.3758/s13415-019-00697-0)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 4

Studies in this paper: [Study 1](vanyukov2019a.md) · [Study 2](vanyukov2019b.md) · Study 3

Tags: Wilson–Collins validated (simulation, parameter and model recovery, posterior predictive checks), fMRI · neural, Healthy adults, Neuroscience

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Striatal responses were largest when a decision to withhold was vindicated by the partner defecting, an outcome that delivers nothing, and the policy account outperformed alternatives based on reward, regret or the partner's social value. The error signal in social exchange indexes updating of what to do with this partner rather than what was received from them.

**Research question (LLM generated):** Whether striatal prediction errors during repeated social exchange track the reward obtained or the revision of one's own policy toward the partner.

**Study focus (LLM generated):** Neural test of the policy-update account: whether striatal prediction errors track updates to one's own policy, including positive signals for correctly anticipated defection, rather than rewards, regret or the counterpart's social value

**Task description:** Participants played a modified iterated trust game: on each trial they held \$1.00 and chose to keep it or invest it with a counterpart, receiving \$1.50 if the counterpart shared and nothing if the counterpart kept. They played blocks with three fictional trustees introduced by a face and a good, bad or neutral reputation biography, plus a computer player; each counterpart shared on 50% of the first 16 trials, then switched to a 25% or 88% schedule and reversed for the final 16. Critically the counterpart's decision was revealed on every trial, shown in gray as counterfactual feedback after keep decisions. Performed inside the scanner with a 2.7 s decision phase, 300 ms choice highlight, 1.2 s outcome and jittered inter-trial fixation.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Self and other; own investment outcomes and counterfactual outcomes of unchosen actions, plus trustee's share/keep decisions (revealed on all trials) |
| Target (learns about) | Other (trustee); own optimal policy (invest vs. keep) toward each trustee |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | θ (learning rate), β (temperature), κ_s (subject-level bias), κ_t (trustee/condition-level bias) |
| θ, social parameter | κ_t |
| Y, fit to | choice behavior (binary invest/keep decisions) |

## Computational level

**Players:** Single agent (participant), multi-target (3 fictional trustees + 1 computer partner)

**Agent constellation:** Dyadic-interactive

**Topic (LLM generated):** Social exchange; Mentalizing and social inference; Modulators and contexts of learning; Uncertainty and change; Reciprocity; Trust and trustworthiness; Trait and impression learning; Credit assignment in social settings; Uncertainty and change

**Agent goal:**

- Prediction: Predicting whether each trustee will share or keep, with counterfactual feedback revealing the trustee's decision even on keep trials so that correct predictions of defection can be reinforced.
- Inference: Inferring trustee trustworthiness (measured by pre- and post-task ratings, which reverted toward the mean after experiential learning) and, in the competing accounts, the trustee's expected cooperation rate or social value.
- Evaluation: Updating Q(share), the expected value of the invest policy toward each counterpart, with model-derived signed prediction errors entered as parametric regressors on the BOLD signal.
- Action / policy: Choosing to invest or keep on each trial, with the trustee-level bias parameter kappa_t capturing reputation-driven approach or avoidance toward a particular counterpart.

**Partner type:** artificial (Three fictional trustees (NimStim faces plus good/bad/neutral biographies) and a computer player, all on predetermined schedules; the authors note the computer 'may still have been perceived as having agency versus a game of chance'.)

**Setting:** lab

**Stimuli:** Faces (neutral male from NimStim), biographical text descriptions (good/bad/neutral reputation), binary monetary outcomes (\$0, \$1.00, \$1.50)

**Keywords:** Reinforcement learning, Social decision-making, Counterfactual representations, Trust, Striatum, Prediction error, Behavior, cooperative

### Main results and effect sizes

- Main Results:
- Main effect of trustee on investment (chi-squared(3) = 58.13); less likely to invest with the bad than good trustee (b = -0.74, SE = 0.11)
- Trustee Type x Number of Interactions (chi-squared(1) = 31.80)
- Policy-update signature after keep decisions (b = 0.63, SE = 0.27), increasing with exchanges (b = 0.03, SE = 0.008)
- Bayesian model comparison decisively favored the policy model (exceedance probability = 1.0, BOR < 0.001)
- Signed policy-model prediction errors in bilateral ventral and dorsal striatum, frontal operculum/posterior insula, paralimbic and lateral frontoparietal networks
- Model type predicted activation in an independent PE meta-analytic mask (chi-squared(3) = 26.24); policy PEs exceeded actual rewards (t(312) = -3.80), regret (t(312) = 4.58) and trustee-counterfactual (t(312) = 4.01) models
- Striatal activation was greater for correctly predicted defection (keep/trustee-keeps) than for invest/keeps (z_left = 13.21, z_right = 13.24)
- No trustee effects or trustee x prediction-error interactions on the neural signals
- Pooled across ALL THREE studies, the trustee-level bias parameter differed by trustee condition (chi-squared(2) = 23.44)

**Effect sizes:**

- Main effect of trustee on investment (chi-squared(3) = 58.13); less likely to invest with the bad than good trustee (b = -0.74, SE = 0.11)
- Trustee Type x Number of Interactions (chi-squared(1) = 31.80)
- Policy-update signature after keep decisions (b = 0.63, SE = 0.27), increasing with exchanges (b = 0.03, SE = 0.008)
- Bayesian model comparison decisively favored the policy model (exceedance probability = 1.0, BOR < 0.001)
- Signed policy-model prediction errors in bilateral ventral and dorsal striatum, frontal operculum/posterior insula, paralimbic and lateral frontoparietal networks
- Model type predicted activation in an independent PE meta-analytic mask (chi-squared(3) = 26.24); policy PEs exceeded actual rewards (t(312) = -3.80), regret (t(312) = 4.58) and trustee-counterfactual (t(312) = 4.01) models
- Striatal activation was greater for correctly predicted defection (keep/trustee-keeps) than for invest/keeps (z_left = 13.21, z_right = 13.24)
- No trustee effects or trustee x prediction-error interactions on the neural signals
- Pooled across ALL THREE studies, the trustee-level bias parameter differed by trustee condition (chi-squared(2) = 23.44)

### Source and target

| Role | Coded value |
|---|---|
| Source type | self [non-social] |
| Source content | outcome [non-social] |
| Target type | other (trustee) [social] |
| Target content | action/policy (own optimal policy — invest vs. keep — toward the trustee) [non-social] |

## Algorithmic level

**Winning model:** Q-learning policy model (θ learning rate, β temperature, κ_s subject bias, κ_t trustee bias); payoff matrix incorporates counterfactual outcomes of subject's unchosen action

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Rescorla-Wagner

**Class:** Prediction error learning (policy-oriented counterfactual RL)

**MB / MF / Bayesian:** MF

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- θ (learning rate): governs update speed for Q(share); fitted values not reported in main text (in supplement)
- β (temperature): softmax inverse temperature controlling choice stochasticity; fitted values not reported in main text
- κ_s (subject-level bias): participant's general tendency to invest or keep; mean = 0.25 (SE = 0.03) as predictor of trustee-level bias
- κ_t (trustee-level bias) [S]: condition-level parameter reflecting bias to invest/keep with a particular trustee, modeling reputation/social value effects; significantly different across trustee types (χ²(2) = 23.44)

**Update rule (LLM generated):**

```text
Q(share)_t = Q(share)_{t−1} + θ × [reward_t − Q(share)_{t−1}], where θ is the learning rate parameter and reward_t − Q(share)_{t−1} is the prediction error ('Computational modeling', p. 988-989); policy model payoff = 'difference between actual rewards and would-be outcome from subject's alternative action' (Fig. 2a legend, p. 989)
```

**Social term (LLM generated):**

```text
P(share)_t = 1/(1 + exp[κ_s + κ_t + β × Q(share)_t]), with κ_t a condition-level bias to keep or share with a particular trustee, 'modeling the effect of social reputation' (p. 989)
```

**Social parameter(s):** κ_t (trustee-level bias) [S] — captures the participant's bias to invest or keep with a particular trustee, modeling the effect of social reputation on cooperation independently of reinforcement learning.

**Social parameter, fitted value:** κ_t

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| Actual-rewards model | Q-learning | 4 | BMS exceedance probability |
| Regret model | Q-learning | 4 | BMS exceedance probability |
| Trustee-counterfactual model | Q-learning | 4 | BMS exceedance probability |
| Policy model | Q-learning | 4 | BMS exceedance probability |
| Social value (SV) model | RL with social value parameter | unknown (described in supplement) | BMS exceedance probability |

**Comparison metric:** Bayesian model selection (BMS) with exceedance probability and Bayesian omnibus risk (BOR), implemented via VBA toolbox (variational Bayes approach)

**Fitting method:** individual-level-fit (VBA toolbox with uninformative Gaussian priors, M = 0, SD = 10)

**Fitted data:** choice behavior (binary invest/keep decisions)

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
| 8. Validate the winning model | Partial |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | No |

## Implementation level

**fMRI model type:** model-based fMRI (parametric regressors) — trial-wise PE estimates from VBA posterior convolved with HRF as parametric regressors in GLM (AFNI 3dDeconvolve/3dREMLfit)

**Analysis type:** both (whole-brain for PE maps at p < .001 cluster-corrected; ROI using a priori meta-analytic PE mask from Chase et al., 2015 for model comparison beta extraction)

**Contrasts:**

- Signed policy PE > baseline (whole-brain, p_voxelwise < .001, cluster-corrected p < .05): bilateral ventral and dorsal striatum, precuneus, frontal operculum/posterior insula, anterior/mid cingulate, posterior cingulate, lateral frontoparietal network
- Policy PE beta coefficients > alternative model PE betas in a priori striatal ROI (Chase et al., 2015 meta-analytic mask): policy > actual rewards t(312) = -3.80
- policy > regret t(312) = 4.58
- policy > trustee-counterfactual t(312) = 4.01
- Model-free contrast: congruent (invest-return + keep-keep) vs. incongruent (keep-return + invest-keep) trials in ventral striatum (t_max = 4.52, k = 18 at p < 10^-4)

**Key regions:** Policy prediction errors in bilateral ventral and dorsal striatum (putamen/lentiform nucleus); precuneus (BA7); anterior cingulate (BA24/32); inferior frontal gyrus (BA46); superior frontal gyrus (BA8); medial frontal gyrus (BA10); frontal operculum/posterior insula. Model-free analyses confirmed bilateral ventral striatum responses to congruent > incongruent trial outcomes.

**Regions, atlas parcels of the reported peaks (LLM generated):** PCC/precuneus, striatum, dlPFC, ACC, dmPFC, TPJ

### Peak coordinates (MNI)

| Region | x | y | z |
|---|---:|---:|---:|
| precuneus BA7 | -10 | -52 | 40 |
| lentiform nucleus/putamen | -25 | 9 | 10 |
| declive | -10 | -69 | -22 |
| right IFG BA46 | 46 | 29 | 11 |
| left SFG BA8 | -32 | 17 | 55 |
| right MFG BA8 | 25 | 34 | 45 |
| left anterior cingulate BA24/32 | -3 | 34 | 16 |
| left medial frontal gyrus BA10 | -6 | 65 | 8 |
| right culmen | 29 | -42 | -27 |
| right postcentral gyrus BA2 | 64 | -21 | 29 |

## Study methodology, limitations and future directions

**Field of study:** Neuroscience

**Method:** fMRI / behavioral

**Population:** mixed (17–45)

**Sample size:** n = 25 middle-aged and older participants scanned (part of the pooled 40 reported with Study 1: 25 female overall, M_age 70.11, SD 10.62, range 47-95). Imaging exclusions: 1 for BOLD signal quality, 2 for motion over 2 mm, leaving 22 for imaging.

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Code / repository:** not reported

**Limitations (from the paper):**

- One limitation of this study was the lack of a live trustee, which precluded us from examining how participants represented the impact of their own actions on the counterpart"
- "reducing such strategic behavior in participants was necessary to closely examine trial-by-trial learning"
- "Because the trials for each trustee had to be blocked rather than interleaved to enhance learning, we had to sacrifice the power to examine neural correlates of reputation and its putative interactions with PE signals"
- "unique baselines for trustees could not be recovered, in contrast to studies with a mixed trial design"
- "we also did not query participants whether they were consciously aware of the changes in reinforcement schedules"
- "participants' exposure to counterfactual outcomes varied with their cooperation rate, raising questions about the robustness of our results vis-à-vis different strategies

**Future directions (from the paper):**

None recorded.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: social; context: social |
| Algorithmic | parametric; target |
| Neural | shared |

## Fields flagged low or medium confidence

- model_params (θ, β fitted values): MEDIUM — paper states fitted values are in supplement, which is not accessible
- wc_guidelines rule 5 (parameter recovery): MEDIUM — reported summary statistics only (correlations > .4), details in inaccessible supplement
- wc_guidelines rule 8 (validate winning model): MEDIUM — no formal posterior predictive check, but convergent model-free evidence provided
- SV model n_params: LOW — described in supplement only, not in main text

---

Study ID `ab33ea9da5f1f13b6_s3` · [Open this study on the review website](../index.html#paper/vanyukov2019c)
