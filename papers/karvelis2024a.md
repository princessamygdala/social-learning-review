# Karvelis et al. (2024)

**Test-retest reliability of behavioral and computational measures of advice taking under volatility**

Karvelis, P., Hauke, D. J., Wobmann, M., Andreou, C., Mackintosh, A., de Bock, R., Borgwardt, S., & Diaconescu, A. O. (2024). Test-retest reliability of behavioral and computational measures of advice taking under volatility. *PLoS ONE*, *19*(11), e0312255. https://doi.org/10.1371/journal.pone.0312255

2024 · peer-reviewed journal · [DOI: 10.1371/journal.pone.0312255](https://doi.org/10.1371/journal.pone.0312255) · [code/repository](https://github.com/povilaskarvelis/compi_ioio_)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 4

Tags: Wilson–Collins validated (simulation, parameter and model recovery, posterior predictive checks), code available, fMRI / EEG · neural, Healthy adults, Neuroscience

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Most model parameters, and most of the behavioral measures, were not reproducible across sessions in the same individuals, even though the same model won at both timepoints and the parameters could be recovered well from simulated data. The instability comes from genuine within-person variation rather than from a poorly identified model, which sets a serious limit on using such assays as individual markers in clinical work.

**Research question (LLM generated):** Whether parameters from a computational model of learning about an adviser's intentions are stable enough in the same person over time to be used as individual measures.

**Study focus (LLM generated):** Learning from advice / trust learning under volatility — specifically, how people infer the changing intentions (helpful vs. unhelpful) of an adviser and learn to trust or distrust their advice over time. The primary focus is on test-retest reliability of the computational assay measuring this process.

**Task description:** Participants completed a probabilistic learning task where on each trial they predicted the outcome of a binary lottery using a non-social cue (pie chart showing true winning probabilities) and a social cue (prerecorded video recommendation from a human adviser whose helpfulness changed over time). The task had a stable phase with consistent helpful advice and a volatile phase where the adviser's intentions changed rapidly across 153 trials.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Other (adviser's advice accuracy/fidelity); world (pie chart cue, lottery outcomes). Source: other + world. |
| Target (learns about) | Other (adviser's intentions/trustworthiness/fidelity and their volatility). Target: other. |
| f, model | hierarchical Gaussian filter |
| θ, parameters | μ2^(0), μ3^(0), κ2, ω2, m3, z, ν (ϑ fixed = 0.5, φ3 fixed = 0.1) |
| θ, social parameter | \$\mu_2^{ |
| Y, fit to | choice behavior (binary choice: go with or against advice) |

## Computational level

**Players:** Single agent (participant), single target (adviser via prerecorded video)

**Agent constellation:** Dyadic-observation (Participant passively views prerecorded video recommendations from a single adviser each trial; the adviser is prerecorded and does not respond to the participant's choices, so there is no live back-and-forth.)

**Topic (LLM generated):** Advice, instruction and communicated information; Mentalizing and social inference; Modulators and contexts of learning; Uncertainty and change; Advice taking; Source credibility and expertise; Social cue integration; Intention and goal inference; Trust and trustworthiness; Uncertainty and change

**Agent goal:**

- Prediction: Predicting the outcome of the binary lottery on each of 153 trials by combining the pie-chart probabilities with the adviser's recommendation.
- Inference: Inferring the adviser's current intention (fidelity/helpfulness, x2) and the volatility of that intention (x3), reported explicitly at five checkpoints as 'helpful', 'random' or 'misleading'.
- Action / policy: Deciding on each trial how much to rely on the advice versus the pie chart, indexed by advice-taking probability separately in the stable and volatile phases.

**Partner type:** human (A real human adviser, presented as prerecorded video clips, who had previously tried to help or deceive a player in a genuine human-human interaction; participants were told the adviser had privileged but incomplete information and could have incentives to mislead.)

**Setting:** lab

**Stimuli:** Pie charts (non-social cue showing reward probabilities), prerecorded video of human adviser holding up colored cards, binary lottery outcomes

### Main results and effect sizes

- Main Results:
- Most computational parameter estimates had poor test-retest reliability (ICC < 0.5), except decision noise (ICC = 0.56, moderate)
- Behavioral measures also had largely poor reliability; accuracy ICC = 0.61, win-stay ICC = 0.52
- Parameter recovery was substantially higher than test-retest reliability for all parameters, indicating within-subject variability as a major source of low reliability
- Practice effects were moderate for prior fidelity expectation (d = 0.37) and advice weighting (d = 0.42), but contributed only ICC reduction of 0.02-0.03
- Mean-reverting HGF (model 2) was the winning model in both sessions (PEP ~0.7 session 1, ~1.0 session 2)
- Most poorly recovered parameter was $\kappa_2$ (ICC = 0.44); most recoverable was $\omega_2$ (ICC = 0.96)
- Face validity confirmed: model-derived fidelity estimates ($\hat{m}_2$) covaried with explicit reports of adviser helpfulness (p < 0.01 both sessions)

**Effect sizes:**

- ICC for accuracy = 0.61 [CI not specified in extracted text]
- ICC for win-stay = 0.52
- ICC for decision noise $\nu$ = 0.56
- ICC for $\kappa_2$ = 0.04 (improved to 0.40 [0.09, 0.64] after removing influential data points)
- Parameter recovery ICC for $\omega_2$ = 0.96
- Parameter recovery ICC for $\kappa_2$ = 0.44
- Practice effect Cohen's d for $\mu_2^{(0)}$ = 0.37
- Practice effect Cohen's d for z = 0.42
- BF01 = 5.6 for no change in accuracy across sessions

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (adviser) [social] |
| Source content | action/policy (advice accuracy — whether adviser's recommendation matches outcome) [social] |
| Target type | other (adviser) [social] |
| Target content | state (mental state; intentions — helpfulness vs. unhelpfulness, fidelity) [social] |

## Algorithmic level

**Winning model:** Mean-reverting 3-level HGF (model 2): 7 free parameters ($\mu_2^{(0)}$, $\mu_3^{(0)}$, $\kappa_2$, $\omega_2$, \$m_3\$, \$z\$, $\nu$); $\vartheta$ fixed = 0.5, $\phi_3$ fixed = 0.1

**Family:** hierarchical Gaussian filter

**Family, as the paper names it (from the paper):** HGF

**Class:** Belief updating (hierarchical predictive inference)

**MB / MF / Bayesian:** Bayesian

**Learning algorithm class (LLM generated):** Bayesian or probabilistic inference

**Parameters** ([S] marks a social parameter):

- $\mu_2^{(0)}$ [S]: Prior expectation about adviser's fidelity before task; prior mean = 0, variance = 1
- $\mu_3^{(0)}$ [S]: Prior expectation about adviser's volatility before task; prior mean = 1, variance = 1
- $\kappa_2$ [S]: Phasic learning rate / coupling strength between levels 2 and 3 (how volatility modulates learning about fidelity); prior mean = 0, variance = 1, upper bound = 1
- $\omega_2$ [S]: Tonic/baseline learning rate (evolution rate) at level 2, independent from level 3 estimates; prior mean = -2, variance = 4
- \$m_3\$ [S]: Volatility equilibrium point toward which beliefs about volatility drift; prior mean = 1, variance = 1
- \$z\$ [S]: Relative weighting of advice (social cue) compared to non-social cue (pie chart); prior mean = 0, variance = 1, upper bound = 1
- $\nu$: Decision noise independent of perceived volatility; prior mean = log(48), variance = 1
- $\vartheta$ (FIXED = 0.5): Meta-volatility at level 3
- $\phi_3$ (FIXED = 0.1): Drift rate at level 3

**Update rule (LLM generated):**

```text
Methods 'Computational modelling', Eq. (6) (p. 5): Δμ_i^(k) ∝ (π̂_{i−1}^(k) / π_i^(k)) δ_{i−1}^(k), 'where μ_i^(k) is the expectation or the belief at trial k and level i of the hierarchy, π̂_{i−1}^(k) is the precision (inverse of the variance) from the level below, π_i^(k) is the updated precision at the current level, and δ_{i−1}^(k) is the prediction error from the level below'; generative model Eqs. (3)–(5): p(x_2^(k) | x_2^(k−1), x_3^(k), κ_2, ω_2) ~ N(x_2^(k); x_2^(k−1), exp(κ_2 x_3^(k) + ω_2)); p(x_3^(k) | x_3^(k−1), ϑ, φ_3, m_3) ~ N(x_3^(k); x_3^(k−1) + φ_3(m_3 − x_3^(k−1)), ϑ)
```

**Social term (LLM generated):**

```text
Response model Eq. (7) (p. 5): b^(k) = ζ μ̂_1^(k) + (1 − ζ) c^(k), 'where ζ captures the relative weighing of the advice compared to the non-social cue, c(k) is the outcome probability indicated by the pie chart ... while μ̂_1^(k) is the belief that the adviser is providing accurate advice'; Eqs. (8)–(9): p(y = 1 | b) = b^β / (b^β + (1 − b)^β), β = exp(−μ̂_3^(k) + ν)
```

**Social parameter(s):** - \$z\$: Relative weighting of social advice vs. non-social cue — captures how much participants rely on the adviser relative to objective probability information - $\mu_2^{(0)}$: Prior expectation about adviser's fidelity — captures initial trust/beliefs about adviser helpfulness - $\kappa_2$: Phasic learning rate coupling volatility to fidelity learning — how perceived volatility of adviser's intentions modulates learning about their current helpfulness

**Social parameter, fitted value:** \$\mu_2^{ = 0

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| Model 1: Standard 3-level HGF | Hierarchical Gaussian Filter | 6 | Random-effects BMS (PEP) |
| Model 1b: Standard HGF, Bayes Optimal (fixed perceptual params) | Hierarchical Gaussian Filter | 2 | Random-effects BMS (PEP) |
| Model 2: Mean-reverting 3-level HGF (WINNING) | Hierarchical Gaussian Filter | 7 | Random-effects BMS (PEP) |
| Model 2b: Mean-reverting HGF, Bayes Optimal (fixed perceptual params) | Hierarchical Gaussian Filter | 2 | Random-effects BMS (PEP) |

**Comparison metric:** Random-effects Bayesian model selection using protected exceedance probabilities (PEP), implemented via VBA toolbox. Free energy approximation of Bayesian model evidence.

**Fitting method:** individual-level-fit (quasi-Newton optimization to find parameter values with highest posterior probability)

**Fitted data:** choice behavior (binary choice: go with or against advice)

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
| 10. Report results transparently | Yes |

## Implementation level

**fMRI model type:** none (behavioral data only analyzed; fMRI/EEG data were collected but not analyzed in this paper)

**Analysis type:** N/A (no neuroimaging)

**Key regions:** N/A (no neuroimaging analysis reported)

### Peak coordinates (MNI)

N/A — no neuroimaging analysis in this paper

## Study methodology, limitations and future directions

**Study design:** experiment (advice-taking task with stable vs volatile adviser-fidelity phases (within task); repeated testing 2 weeks apart)

**Field of study:** Neuroscience

**Method:** behavioral (note: data collected during fMRI and EEG sessions, but only behavioral data analyzed in this paper)

**Population:** healthy adults (M=28.85)

**Sample size:** N = 39 healthy participants (20 female, 19 male; mean age = 28.85, SD = 4.03); 4 additional participants excluded for completing only one session (from initial N = 43)

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Role of modeling:** characterization (Study characterized psychometric (test-retest) properties of HGF-derived measures; only μ2 and z showed moderate practice effects across sessions, and no parameters were compared across an experimental manipulation or group.)

**Code / repository:** [https://github.com/povilaskarvelis/compi_ioio_](https://github.com/povilaskarvelis/compi_ioio_)

**Limitations (from the paper):**

- Sample size was relatively small (N = 39), resulting in wide confidence intervals around ICC values
- test and retest sessions were done during EEG and fMRI scanning which may have contributed to error variance despite no fixed effects found
- parameter recovery analysis only indicates intrinsic measurement error while actual measurement error is likely higher due to model-reality mismatch
- practice effects analysis accounts only for fixed effects and not idiosyncratic practice effects
- social nature of task may have led to higher-level strategies during first session based on prior expectations of deception
- state-like fluctuation data (mood, motivation) were not collected
- ability to explore nuanced questions was limited by experimental design

**Future directions (from the paper):**

- To avoid these issues, future analyses should use full posterior distributions rather than relying solely on point estimates.
- Joint modeling of the sessions, or even modeling the sessions separately but with empirical priors, poses significant challenges for the HGF... These limitations will be addressed in future work.
- A new wave of research is needed that places more emphasis on high test-retest reliability, focusing on task design optimization to address the root causes of low reliability.
- Future studies should consider incorporating continuous response measures, which contain more information and can therefore constrain parameter estimates better.
- A more thorough validation of the assay would require demonstrating convergent and divergent validity of each model parameter across a battery of tasks, carried out in parallel with testing the predictive and longitudinal validity of these measures.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: partly; target: social; context: partly |
| Algorithmic | general; source+target+context |
| Neural | no imaging |

## Fields flagged low or medium confidence

- `winning_model`: MEDIUM confidence — mean fitted parameter values not reported, only priors given
- `eligibility_flag`: MEDIUM confidence — paper meets technical inclusion criteria but primary focus is psychometric methodology
- `effect_size`: HIGH confidence — ICCs and Cohen's d values directly reported
- `model_params`: MEDIUM confidence — all parameters listed with priors but no mean fitted values available

## Task figure

![Task figure](../task_figures/a46912a9be5d7171a.jpg)

Automatically extracted from the paper PDF: the largest image on the page carrying the Figure 1 caption. Occasionally this is the wrong panel.

---

Study ID `a46912a9be5d7171a_s1` · [Open this study on the review website](../index.html#paper/karvelis2024a)
