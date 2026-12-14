# Cook et al. (2018)

**Catecholamine challenge uncovers distinct mechanisms for direct versus indirect, but not social versus non-social, learning**

Cook, J. L., Swart, J. C., Froböse, M. I., Diaconescu, A. O., Geurts, D. E. M., den Ouden, H. E. M., & Cools, R. (2019). Catecholaminergic modulation of meta-learning. *eLife*, *8*, e51439. https://doi.org/10.7554/eLife.51439

2018 · preprint · [DOI: 10.7554/eLife.51439](https://doi.org/10.7554/eLife.51439) · [code/repository](https://github.com/JenniferLcook/social_learning)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: none

Tags: preprint, code available, pharmacological, Healthy adults, Pharmacology, Psychiatry / Computational psychiatry

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Methylphenidate improved the tuning of learning to volatility only for feedback participants experienced themselves, not for a recommendation supplied by an outside source, suggesting that meta-learning by this pharmacological route is tied to direct experience. Framing the outside source as a group of previous players rather than a rigged roulette wheel made no difference to the drug effect, so what mattered was whether information was firsthand, not whether it was social.

**Research question (LLM generated):** Whether catecholamines support the ability to adjust learning rate to a changing environment, and whether this differs for information learned directly from outcomes versus taken from an outside source.

**Study focus (LLM generated):** Social vs non-social and direct vs indirect learning: tracking the fluctuating reliability of an indirect, group-derived choice recommendation (the most popular choice of previous players) alongside direct reward feedback in a volatile probabilistic reversal task, under methylphenidate vs placebo

**Task description:** Participants chose between a blue and a green box to accumulate points in a probabilistic reversal task with stable and volatile phases. Before each choice, a red frame highlighted one option, representing either the most popular choice of a previous group (Social Group) or the output of rigged roulette wheels (Non-social Group), providing an indirect information source participants could track and integrate with their own experience.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Self (own reward outcomes from chosen option = direct source); other/world (group advice or roulette output = indirect source) |
| Target (learns about) | World; probability that each option is correct; probability that the indirect source is accurate |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | α_stable_direct, α_vol_direct, α_stable_indirect, α_vol_indirect, β, ζ |
| θ, social parameter | $\alpha_{stable\_indirect}$ |
| Y, fit to | choice behavior |

## Computational level

**Players:** Single agent (participant), between-groups design (Social Group N=50, Non-social Group N=52); indirect source is group of 4 previous participants (Social) or computer (Non-social)

**Agent constellation:** Group [medium confidence] (Between-groups design: the Social Group's indirect information source is the aggregated most-popular choice of a group of 4 previous participants (Group topology); the Non-social Group's parallel condition uses a non-social computer/roulette-wheel source and has no social agent at all. Coded for the paper's defining (Social Group) condition since the manifest lists one combined study.)

**Topic (LLM generated):** Learning strategies, modalities and selection; Advice, instruction and communicated information; Modulators and contexts of learning; Uncertainty and change; Individual versus social learning trade-off; Source credibility and expertise; Social cue integration; Pharmacological intervention; Uncertainty and change

**Agent goal:**

- Prediction: Predicting which box (blue or green) will be rewarded on the current trial, and predicting whether the framed recommendation will turn out to be correct.
- Evaluation: Integrating the directly-experienced reward history of each box with the currently-estimated reliability of the indirect source into a single decision value.
- Action / policy: Choosing blue or green on each trial, i.e. whether to go with or against the framed recommendation.

**Partner type:** mixed (Between groups: the Social Group was told the frame showed choices made by a group of participants who had previously completed the task (in fact a scripted probabilistic schedule); the Non-social Group was told it came from rigged virtual roulette wheels, i.e. no social counterpart.)

**Setting:** lab

**Stimuli:** Colored boxes (blue/green or yellow/red), red/purple frame (indirect source), binary reward feedback, reward bar

### Main results and effect sizes

- Main Results:
- Drug x volatility x directness interaction on win-stay/lose-shift scores (F(1,100) = 7.393, p = 0.008): MPH improved adaptation to volatility for direct but not indirect learning
- Drug x volatility x directness interaction on learning rates (F(1,100) = 6.913, p = 0.010): MPH increased volatile vs. stable learning rate difference for direct but not indirect learning
- No drug x group interaction (F(1,100) = 0.230, p = 0.633): social vs. non-social cover story did not modulate drug effects
- Bayesian t-test on group difference in drug effect: BF10 = 0.214 (win-stay/lose-shift) and BF10 = 0.254 (learning rates), supporting null hypothesis that Social and Non-social groups do not differ
- Directness x group interaction on learning rates (F(1,100) = 4.097, p = 0.046): Social group had lower indirect learning rates than Non-social group
- No effect of MPH on inverse temperature $\beta$ (t(101) = 1.152, p = 0.252) or indirect weighting $\zeta$ (t(101) = -0.554, p = 0.581)

**Effect sizes:**

- Drug x volatility x directness (win-stay/lose-shift): F(1,100) = 7.393
- Drug x volatility x directness (learning rates): F(1,100) = 6.913
- BF10 = 0.214 for null hypothesis (social vs. non-social group difference, win-stay/lose-shift)
- BF10 = 0.254 for null hypothesis (social vs. non-social group difference, learning rates)

### Source and target

| Role | Coded value |
|---|---|
| Source type | self [non-social] |
| Source content | outcome (reward feedback on chosen option) [non-social] |
| Target type | world [non-social] |
| Target content | state (probability that blue/green option is correct) [non-social] |

## Algorithmic level

**Winning model:** RW (4 $\alpha$s: $\alpha_{stable\_direct}$, $\alpha_{vol\_direct}$, $\alpha_{stable\_indirect}$, $\alpha_{vol\_indirect}$; 1 $\beta$; 1 $\zeta$)

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Rescorla-Wagner

**Class:** Prediction error learning

**MB / MF / Bayesian:** MF

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- $\alpha_{stable\_direct}$: learning rate for direct learning in stable blocks. MPH mean = 0.299 (SE 0.017); PLA mean = 0.331 (SE 0.018)
- $\alpha_{vol\_direct}$: learning rate for direct learning in volatile blocks. MPH mean = 0.353 (SE 0.020); PLA mean = 0.329 (SE 0.019)
- $\alpha_{stable\_indirect}$ [S]: learning rate for indirect learning in stable blocks. MPH mean = 0.213 (SE 0.015); PLA mean = 0.189 (SE 0.013)
- $\alpha_{vol\_indirect}$ [S]: learning rate for indirect learning in volatile blocks. MPH mean = 0.187 (SE 0.013); PLA mean = 0.187 (SE 0.013)
- $\beta$: inverse decision temperature. MPH mean = 3.354 (SE 0.209); PLA mean = 3.088 (SE 0.167)
- $\zeta$ [S]: weighting of indirect relative to direct source. MPH mean = 0.499 (SE 0.027); PLA mean = 0.512 (SE 0.027)

**Update rule (LLM generated):**

```text
Methods 'Rescorla-Wagner predictors', Eq. (1) (bioRxiv version p. 25): r_(i+1) = r_i + α ε_i, 'where r_(i+1) is the predicted outcome probability for the (i+1)th trial, r_i is the predicted outcome probability for the ith trial, ε_i is the prediction error at the ith trial, and α is the learning rate'; run as two parallel predictors (direct, indirect) with α_stable_direct, α_vol_direct, α_stable_indirect, α_vol_indirect
```

**Social term (LLM generated):**

```text
Methods 'Action selector', Eqs. (2)–(3) (p. 26): v_B(i+1) = ζ(r_indirect_advice_weighted(i+1)) + (1 − ζ)(r_direct(i+1)), 'ζ is a parameter that varies between individuals and which controls the weighting of indirect relative to direct sources of information'; r_indirect_advice_weighted(i+1) = |advice − r_indirect(i+1)| (advice = 0 for blue, 1 for green); choice Eq. (4): P(y(i+1) = 1 | v_B(i+1)) = v_B(i+1)^β / (v_B(i+1)^β + (1 − v_B(i+1))^β)
```

**Social parameter(s):** MEDIUM confidence — $\zeta$ and indirect $\alpha$s are labeled [S] because they pertain to the indirect source which is social in the Social Group, but the parameter structure is identical across groups.

**Social parameter, fitted value:** $\alpha_{stable\_indirect}$ = 0.213 (SD = 0.015)

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| Model 1: Classic RW (single alpha) | Rescorla-Wagner | 3 | BMS (AIC, BIC, F) |
| Model 2: RW (separate alpha for volatile/stable) | Rescorla-Wagner | 4 | BMS (AIC, BIC, F) |
| Model 3: RW (separate alpha for volatile/stable and direct/indirect) | Rescorla-Wagner | 6 | BMS (AIC, BIC, F) |

**Comparison metric:** Random-effects Bayesian model selection (BMS) using VBA toolbox; log model evidence approximated with AIC, BIC, and F values; exceedance probabilities computed. Model 3 winning: exceedance probability ~0.95-1.0 across all metrics and conditions (see Supplementary Table 3).

**Fitting method:** individual-level-fit (MAP estimation using quasi-Newton optimization, HGF toolbox v3 / TAPAS)

**Fitted data:** choice behavior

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
| 10. Report results transparently | Yes |

## Implementation level

**fMRI model type:** none

**Analysis type:** N/A

**Contrasts:**

- N/A (no neuroimaging)

**Key regions:** N/A (no neuroimaging)

### Peak coordinates (MNI)

N/A (no neuroimaging)

## Study methodology, limitations and future directions

**Study design:** experiment (methylphenidate vs placebo (double-blind crossover) crossed with social vs non-social cover story for the indirect cue (between-groups) and stable vs volatile environment)

**Intervention:** methylphenidate 20mg (catecholamine transporter blocker) vs placebo

**Field of study:** Pharmacology, Psychiatry / Computational psychiatry

**Method:** behavioral (pharmacological challenge: methylphenidate vs. placebo, double-blind crossover)

**Population:** healthy adults (18–28)

**Sample size:** N=102 (50 Social Group, 52 Non-social Group; 53 women; aged 18-28, mean 21.5 (SD 2.3)); double-blind crossover (MPH vs. placebo)

**Publication type:** preprint

**Preregistered:** MEDIUM — trial register is mentioned (NTR4653) but this appears to be for the pharmacological protocol rather than analysis preregistration.

**Role of modeling:** outcome / biomarker (Learning rates were compared across drug conditions: MPH increased the difference in direct-learning rate between volatile and stable blocks, with no effect on indirect learning and no social vs non-social group difference (Bayesian support for null).)

**Code / repository:** [https://github.com/JenniferLcook/social_learning](https://github.com/JenniferLcook/social_learning)

**Limitations (from the paper):**

- It is possible that social and non-social learning are underpinned by networks that can be neurochemically dissociated, though by a pharmacological agent other than MPH (e.g. by a serotonergic agent)"
- the study cannot provide evidence in support of the adaptive specialisation view but also cannot definitively rule it out
- the social information in this paradigm is indirect — the design cannot test whether MPH would affect social learning when social information is the direct source
- the pattern of results regarding MPH effects on volatility adaptation vs. lower-level learning rates is somewhat surprising given known dopaminergic effects

**Future directions (from the paper):**

- It is possible that social and non-social learning are underpinned by networks that can be neurochemically dissociated, though by a pharmacological agent other than MPH (e.g. by a serotonergic agent)
- this possibility should be explored in future studies.
- Further studies which might, for example, administer MPH in conjunction with selective dopamine and/or noradrenaline receptor blockers, are needed to test this hypothesis.
- Contrasting our study with this existing literature makes the concrete prediction that, if roles could be reversed such that social information comprises the direct source and individual information comprises the indirect source, one would observe a significant effect of MPH on social, but not individual, learning.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: partly; target: none; context: partly |
| Algorithmic | parametric; source+target |
| Neural | no imaging |

## Task figure

![Task figure](../task_figures/a33805f70dcd7a684.jpg)

Automatically extracted from the paper PDF: the largest image on the page carrying the Figure 1 caption. Occasionally this is the wrong panel.

---

Study ID `a33805f70dcd7a684_s1` · [Open this study on the review website](../index.html#paper/cook2018a)
