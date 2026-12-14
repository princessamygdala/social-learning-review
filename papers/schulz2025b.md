# Schulz et al. (2025), Study 2 of 2

**Mechanisms of mistrust: A Bayesian account of misinformation learning**

Schulz, L., Streicher, Y., Schulz, E., Bhui, R., & Dayan, P. (2025). Mechanisms of mistrust: A Bayesian account of misinformation learning. *PLoS Computational Biology*, *21*(5), e1012814. https://doi.org/10.1371/journal.pcbi.1012814

2025 · peer-reviewed journal · [DOI: 10.1371/journal.pcbi.1012814](https://doi.org/10.1371/journal.pcbi.1012814) · [code/repository](https://osf.io/preprints/psyarxiv/ezua5/)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 4

Studies in this paper: [Study 1](schulz2025a.md) · Study 2

Tags: code available, online, Healthy adults, Psychiatry / Computational psychiatry

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Replacing certain feedback with an imperfect second source slowed learning about the news source and eliminated the detection of its slant, although the broad ordering of source types was still recovered. Learning whom to trust depends on having a dependable yardstick, and in realistic settings where all channels are noisy, systematic bias in a source can go unnoticed.

**Research question (LLM generated):** Whether people can still learn how much to trust a source when the evidence used to check it is itself unreliable.

**Study focus (LLM generated):** Learning source reliability and bias when the feedback channel is itself noisy

**Task description:** The same four news sources and blocked 28-trial-plus-6-probe structure, but ground-truth feedback was replaced by a stochastic 'Independent Council' of five experts whose reliability was explicitly stated (b_Y = 0.75): participants first rated their confidence after seeing the news station, then saw the Council and revised their confidence on the same slider. Learning about the source therefore had to proceed through an imperfectly informative feedback channel.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Other (information source / news station); world (feedback/ground truth). Source: news station endorsements + ground truth feedback. |
| Target (learns about) | Other (information source / news station); trustworthiness, reliability, and bias of information sources. |
| f, model | Bayesian belief updating (generic) |
| θ, parameters | alpha_b0, beta_b0, alpha_g0, beta_g0 (Beta priors), κ (confidence scaling), ν (mixing factor), alpha_forget, beta_forget (forgetting distribution), sigma_c (response noise) |
| θ, social parameter | Prior parameters |
| Y, fit to | choice behavior (confidence ratings on continuous slider from "100% sure green" to "100% sure blue") |

## Computational level

**Players:** Single agent (participant), multi-target (4 news station types, each interacted with across separate blocks)

**Agent constellation:** Group

**Topic (LLM generated):** Advice, instruction and communicated information; Modulators and contexts of learning; Uncertainty and change; Source credibility and expertise; Social cue integration; Uncertainty and change

**Agent goal:**

- Inference: Inferring the true better policy and, jointly, the source's reliability and slant parameters when the only evidence about the ground truth is a second, imperfectly reliable panel.
- Evaluation: Rating trust in each news station and how much it improved their decisions at the end of each block.

**Partner type:** artificial (The same four simulated news stations plus a second simulated five-expert 'Independent Council' acting as the noisy feedback channel.)

**Setting:** online

**Stimuli:** Abstract symbols representing news stations (dot patterns in purple squares), colored endorsements (blue/green) from expert panels, confidence slider

### Main results and effect sizes

- Experiment 2 (N = 111) replaced full feedback with a noisy channel: after rating confidence in the news station, participants saw an Independent Council of five stochastic endorsements that was correct with probability 0.75 and could revise their confidence, so the ground truth was never revealed and the feedback itself had to be interpreted
- Learning degraded substantially. The random source was still distinguished from the helpful one (Tukey p < 0.0001) but its slope remained clearly above zero (t(110) = 11.74), so participants continued to extract information from pure noise, and the inversion of the opposite source, while present (t(110) = -3.63, p < .001), was much weaker than the corresponding integration of the helpful source
- Detection of bias failed almost entirely: blue-biased intercepts were not significantly different from zero (t(110) = -0.39, p = 0.696), where in the full-feedback experiment they had shifted reliably negative
- The Bayesian model tracked slopes reasonably (r = 0.80) and intercepts barely (r = 0.17, p = 0.0003), reproducing participants' inability to learn about bias under noise
- Dynamics were slower and flatter, with little distinction developing among the helpful, random and blue-biased sources, and the opposite source converging on being ignored rather than inverted (source x trial interaction on accuracy chi2(3) = 52.52)
- Notably, participants performed below chance with the opposite source in the first half of a block, actively integrating misinformation in the wrong direction, and only reached the random source's level of accuracy in the second half
- Individual-level analysis found a block-half by source interaction on slopes (F(3,880) = 3.43, p = 0.017) driven entirely by the opposite source (Tukey p = 0.027), with no change for any other source (all p > 0.97)
- The comparison with Experiment 1 is the paper's main point: noisy feedback leaves the ability to learn a source's reliability partly intact while largely eliminating the ability to learn its bias

**Effect sizes:**

- t(110) = 11.74; t(110) = -3.63, p < .001; t(110) = -0.39, p = 0.696; r = 0.80; r = 0.17, p = 0.0003; source x trial interaction on accuracy chi2(3) = 52.52; F(3,880) = 3.43, p = 0.017

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (information source / news station) [social] |
| Source content | action/policy (endorsements/reports from news station experts) [social] |
| Target type | other (information source / news station) [social] |
| Target content | state (mental state; trustworthiness / reliability / bias of information source) [social] |

## Algorithmic level

**Winning model:** Same doubly Bayesian observer over the joint belief p(b_t, g_t), with the Council likelihood integrated into a final posterior (no closed form), and 9 fitted parameters - Beta prior hyperparameters; kappa (mean 1.58); mixing factor nu (0.25) weighting the belief state against a forgetting distribution parameterized by alpha_forget (28.33) and beta_forget (19.82); plus Gaussian response noise. Both the initial and the revised confidence report were fitted.

**Family:** Bayesian belief updating (generic)

**Family, as the paper names it (from the paper):** Bayesian belief updating

**Class:** Belief updating / doubly Bayesian inference

**MB / MF / Bayesian:** Bayesian

**Learning algorithm class (LLM generated):** Bayesian or probabilistic inference

**Parameters** ([S] marks a social parameter):

- αb,0: prior parameter for blue source probability (mean = 0.56 [full fb], 0.66 [noisy]) [S]
- βb,0: prior parameter for blue source probability (shared with αb,0 as Beta distribution)
- αg,0: prior parameter for green source probability (mean = 0.63 [full fb], 0.70 [noisy]) [S]
- βg,0: prior parameter for green source probability
- κ: non-linear confidence scaling (mean = 3.83 [full fb], 1.58 [noisy])
- ωα: update weight for α (blue state updates; mean = 1.08, full feedback only) [S]
- ωβ: update weight for β (blue state updates; mean = 1.06, full feedback only) [S]
- λ: forgetting rate toward uniform Beta(1,1) (mean = 0.04, full feedback only) [S]
- ν: mixing factor for biased belief update and forgetting (mean = 0.25, noisy only) [S]
- αforget: forgetting distribution parameter (mean = 28.33, noisy only) [S]
- βforget: forgetting distribution parameter (mean = 19.82, noisy only) [S]
- σc: noise parameter for Gaussian likelihood (free parameter, 9th)

**Update rule (LLM generated):**

$$
p(b_{t+1}, g_{t+1} | X_t, Y_t, H_t) \propto  \Sigma _{s_t} P(X_t | s_t; b_t, g_t) p(b_t, g_t | H_t) P(Y_t | s_t)
$$

**Social term (LLM generated):**

$$
p(s_t | X_t, H_t) \propto  \int _{b_t} \int _{g_t} p(b_t, g_t | H_t) P(X_t | s_t; b_t, g_t) p(s_t) db_t dg_t
$$

**Social parameter(s):** Prior parameters (αb,0, βb,0, αg,0, βg,0) — initial trust beliefs about source helpfulness; ωα, ωβ — asymmetric updating weights toward believing source is helpful vs. unhelpful; λ / ν — forgetting/mixing rate governing persistence of source beliefs.

**Social parameter, fitted value:** Prior parameters = 0.56

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| Bayesian doubly updating model (full feedback version) | Bayesian belief updating | 9 | MLE via differential evolution |
| Bayesian doubly updating model (noisy feedback version) | Bayesian belief updating | 9 | MLE via differential evolution |
| Rescorla-Wagner model (quadratic Q-values) | Rescorla-Wagner | 3 learning rates (λ0, λ1, λ2) + noise | ANOVA comparison of simulated vs. participant slopes/intercepts |

**Comparison metric:** ANOVA comparison of simulated vs. participant psychometric slopes/intercepts (Bayesian model vs. Rescorla-Wagner). No formal BIC/AIC comparison between the two reported for model selection; the Bayesian model was the primary model and RW was a supplementary comparison.

**Fitting method:** individual-level-fit (MLE via differential evolution, DEOptim package in R, one parameter set per participant across all sources)

**Fitted data:** choice behavior (confidence ratings on continuous slider from "100% sure green" to "100% sure blue")

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | Partial |
| 3. Simulate, simulate, simulate | Partial |
| 4. Fit the parameters | Yes |
| 5. Check parameter recovery | No |
| 6. Check model recovery | No |
| 7. Fit real data and compare models | Partial |
| 8. Validate the winning model | Yes |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | Partial |

## Implementation level

**fMRI model type:** none

**Analysis type:** N/A

**Key regions:** N/A (behavioral study only)

### Peak coordinates (MNI)

N/A — no neuroimaging

## Study methodology, limitations and future directions

**Field of study:** Psychiatry / Computational psychiatry

**Method:** online / behavioral

**Population:** healthy adults (M=38.72)

**Sample size:** N = 111 US adults (Prolific; 54 female, 55 male, 2 other/prefer not to say; M_age = 36.77, SD = 13.27). Same two exclusion criteria as Experiment 1.

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Code / repository:** [https://osf.io/preprints/psyarxiv/ezua5/](https://osf.io/preprints/psyarxiv/ezua5/)

**Limitations (from the paper):**

- the purpose of our model fitting was to show general alignment between Bayesian-like learning patterns and participant behavior and not to make strong statements about a particular class of model or parameters"
- "we rely on a medium to high number of parameters that are partially intertwined. Future modelling will have to disentangle these factors"
- "our tightly controlled task came at the cost of external validity, and the statistical learning task we presented participants with was necessarily abstract"
- "our pure Bayesian ability to learn the trustworthiness of information sources might only be a marginal factor driver behind our real-world attitudes and media choices"
- "we did not set out this study to focus on individual differences, and larger samples are usually necessary to pin down individual differences in this field

**Future directions (from the paper):**

None recorded.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: partly; target: social; context: none |
| Algorithmic | parametric; source+target |
| Neural | no imaging |

## Fields flagged low or medium confidence

- model_comparison_metric: MEDIUM — no formal information criterion reported for Bayesian vs. RW comparison; qualitative ANOVA-based comparison only
- wc_guidelines rule 3: MEDIUM — simulations of optimal model presented but no formal simulation-based experimental design verification
- wc_guidelines rule 10: MEDIUM — code "will be made available" but not confirmed as publicly accessible
- preregistered: LOW — not mentioned anywhere in paper or supplement

## Task figure

![Task figure](../task_figures/a810046b519d4623e.jpg)

Automatically extracted from the paper PDF: the largest image on the page carrying the Figure 1 caption. Occasionally this is the wrong panel.

---

Study ID `a810046b519d4623e_s2` · [Open this study on the review website](../index.html#paper/schulz2025b)
