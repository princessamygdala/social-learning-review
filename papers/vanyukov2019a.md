# Vanyukov et al. (2019), Study 1 of 3

**Neurocomputational mechanisms of adaptive learning in social exchanges**

Vanyukov, P. M., Hallquist, M. N., Delgado, M. R., Szanto, K., & Dombrovski, A. Y. (2019). Neurocomputational mechanisms of adaptive learning in social exchanges. *Cognitive, Affective, & Behavioral Neuroscience*, *19*, 985–997. https://doi.org/10.3758/s13415-019-00697-0

2019 · peer-reviewed journal · [DOI: 10.3758/s13415-019-00697-0](https://doi.org/10.3758/s13415-019-00697-0)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 4

Studies in this paper: Study 1 · [Study 2](vanyukov2019b.md) · [Study 3](vanyukov2019c.md)

Tags: Wilson–Collins validated (simulation, parameter and model recovery, posterior predictive checks), fMRI · neural, Older adults or lifespan, Neuroscience

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** After withholding investment, participants became more willing to invest next time if the partner would in fact have reciprocated, which is what updating one's own policy predicts and not what updating an impression of the partner predicts. Support for the policy account was present but not decisive in this small sample.

**Research question (LLM generated):** Whether prediction errors during repeated trust decisions update a person's own course of action toward a partner rather than an estimate of how good that partner is.

**Study focus (LLM generated):** Learning whether to cooperate in an iterated trust game with counterfactual feedback: whether prediction errors update one's own policy rather than the counterpart's social value (behavior-only sample)

**Task description:** Participants played a modified iterated trust game: on each trial they held \$1.00 and chose to keep it or invest it with a counterpart, receiving \$1.50 if the counterpart shared and nothing if the counterpart kept. They played blocks with three fictional trustees introduced by a face and a good, bad or neutral reputation biography, plus a computer player; each counterpart shared on 50% of the first 16 trials, then switched to a 25% or 88% schedule and reversed for the final 16. Critically the counterpart's decision was revealed on every trial, shown in gray as counterfactual feedback after keep decisions. Self-paced, run outside the scanner, so there were no missed trials.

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

**Agent constellation:** Dyadic-interactive (Iterated trust game; participant interacts with one trustee at a time (blocked by trustee, including a computer partner), and the trustee's share/keep decision is revealed each trial regardless of participant's choice (including counterfactual feedback on keep trials).)

**Topic (LLM generated):** Social exchange; Mentalizing and social inference; Reciprocity; Trust and trustworthiness; Trait and impression learning; Credit assignment in social settings

**Agent goal:**

- Prediction: Predicting whether the current trustee will share or keep on this trial, given the counterfactual feedback that reveals their decision even after a keep choice.
- Inference: Inferring each trustee's trustworthiness and expected cooperation rate, tested as the competing social-value account and measured directly by pre- and post-task 7-point trustworthiness and likeability ratings.
- Evaluation: Updating Q(share), the expected value of the invest policy toward a given trustee, under a delta rule where the payoff for keep decisions is defined counterfactually against what investing would have returned.
- Action / policy: Choosing on each trial whether to keep the \$1.00 or invest it with the current counterpart, via a softmax with subject-level and trustee-level bias terms.

**Partner type:** artificial (Three fictional trustees introduced by a NimStim face and a good, bad or neutral biography, plus an explicitly labeled computer player. All followed predetermined reinforcement schedules; the authors list 'the lack of a live trustee' as a limitation. No real human counterpart was present, so mixed was not used.)

**Setting:** lab

**Stimuli:** Faces (neutral male from NimStim), biographical text descriptions (good/bad/neutral reputation), binary monetary outcomes (\$0, \$1.00, \$1.50)

**Keywords:** Reinforcement learning, Social decision-making, Counterfactual representations, Trust, Striatum, Prediction error, Behavior, cooperative

### Main results and effect sizes

- Main Results:
- Main effect of trustee on investment (chi-squared(3) = 18.76)
- Less likely to invest with the bad than the good trustee (b = -0.47, SE = 0.12)
- Trustee returning the investment on the previous round encouraged subsequent investment (b = 0.57, SE = 0.25), an effect that increased with learning (b = 0.02, SE = 0.01)
- Key policy-update signature: after the participant's own keep decisions, they were more likely to invest next trial if the trustee had shared (b = 0.63, SE = 0.28), increasing with exchanges (b = 0.03, SE = 0.009)
- Bayesian model comparison favored the policy model (exceedance probability = 0.986) but did not survive the Bayesian omnibus risk correction in this smaller self-paced sample (BOR = 0.386)

**Effect sizes:**

- Main effect of trustee on investment (chi-squared(3) = 18.76)
- Less likely to invest with the bad than the good trustee (b = -0.47, SE = 0.12)
- Trustee returning the investment on the previous round encouraged subsequent investment (b = 0.57, SE = 0.25), an effect that increased with learning (b = 0.02, SE = 0.01)
- Key policy-update signature: after the participant's own keep decisions, they were more likely to invest next trial if the trustee had shared (b = 0.63, SE = 0.28), increasing with exchanges (b = 0.03, SE = 0.009)
- Bayesian model comparison favored the policy model (exceedance probability = 0.986) but did not survive the Bayesian omnibus risk correction in this smaller self-paced sample (BOR = 0.386)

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
Q(share)_t = Q(share)_{t−1} + θ × [reward_t − Q(share)_{t−1}], where θ is the learning rate parameter and reward_t − Q(share)_{t−1} is the prediction error ('Computational modeling', Cogn Affect Behav Neurosci 19:985-997, p. 988-989); in the policy model 'reward' is the 'difference between actual rewards and would-be outcome from subject's alternative action' (Fig. 2a legend, p. 989)
```

**Social term (LLM generated):**

```text
P(share)_t = 1/(1 + exp[κ_s + κ_t + β × Q(share)_t]), 'κ_s, a subject-level parameter, to reflect a bias of the participant to keep or to share regardless of reinforcement and κ_t a condition-level parameter, to reflect the participant's bias to keep or to share with a particular trustee (i.e., in this way modeling the effect of social reputation)' (p. 989)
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

**Key regions:** VS, putamen, dStr, striatum, ACC, insula, precuneus, IFG, SFG

**Regions, atlas parcels of the reported peaks (LLM generated):** PCC/precuneus, striatum, dlPFC, ACC, dmPFC, TPJ

### Peak coordinates (MNI)

| Region | x | y | z |
|---|---:|---:|---:|
| Left/right precuneus (BA7) | -10 | -52 | 40 |
| Left/right lentiform nucleus/putamen | -25 | 9 | 10 |
| Left/right declive | -10 | -69 | -22 |
| Right inferior frontal gyrus (BA46) | 46 | 29 | 11 |
| Left superior frontal gyrus (BA8) | -32 | 17 | 55 |
| Right middle frontal gyrus (BA8) | 25 | 34 | 45 |
| Left anterior cingulate (BA24/BA32) | -3 | 34 | 16 |
| Left medial frontal gyrus (BA10) | -6 | 65 | 8 |
| Right culmen | 29 | -42 | -27 |
| Right postcentral gyrus (BA2) | 64 | -21 | 29 |

## Study methodology, limitations and future directions

**Study design:** experiment (iterated trust game manipulating trustee reputation (good/bad/neutral biographies + computer), reinforcement-schedule reversals (25%/88%), and counterfactual (would-be) feedback on keep trials)

**Field of study:** Neuroscience

**Method:** fMRI (Study 3), behavioral (Studies 1 and 2)

**Population:** mixed (17–45)

**Sample size:** n = 15 middle-aged and older adults, run outside the scanner. Reported jointly with Study 3 as a pooled 40 participants (25 female; M_age 70.11, SD 10.62, range 47-95); the age and sex breakdown for Study 1 alone is not reported. All free from organic brain and psychiatric disease.

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Role of modeling:** mediator / correlate (The trustee-level bias parameter κ_t differed significantly across the reputation manipulation (smaller for bad than good/neutral trustees) and correlated with trustworthiness ratings, while model comparison identified the policy-update account as best characterizing behavior and striatal prediction-error signals.)

**Code / repository:** not reported

**Limitations (from the paper):**

- One limitation of this study was the lack of a live trustee, which precluded us from examining how participants represented the impact of their own actions on the counterpart"
- "reducing such strategic behavior in participants was necessary to closely examine trial-by-trial learning"
- "Because the trials for each trustee had to be blocked rather than interleaved to enhance learning, we had to sacrifice the power to examine neural correlates of reputation and its putative interactions with PE signals"
- "unique baselines for trustees could not be recovered, in contrast to studies with a mixed trial design"
- "we also did not query participants whether they were consciously aware of the changes in reinforcement schedules"
- "participants' exposure to counterfactual outcomes varied with their cooperation rate, raising questions about the robustness of our results vis-à-vis different strategies

**Future directions (from the paper):**

- One limitation of this study was the lack of a live trustee, which precluded us from examining how participants represented the impact of their own actions on the counterpart.
- Because the trials for each trustee had to be blocked rather than interleaved to enhance learning, we had to sacrifice the power to examine neural correlates of reputation and its putative interactions with PE signals.
- Although age-related differences have been observed in other economic games, we have not systematically investigated these differences in this article.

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

Study ID `ab33ea9da5f1f13b6_s1` · [Open this study on the review website](../index.html#paper/vanyukov2019a)
