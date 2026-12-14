# Schulz et al. (2025), Study 1 of 2

**Mechanisms of mistrust: A Bayesian account of misinformation learning**

Schulz, L., Streicher, Y., Schulz, E., Bhui, R., & Dayan, P. (2025). Mechanisms of mistrust: A Bayesian account of misinformation learning. *PLoS Computational Biology*, *21*(5), e1012814. https://doi.org/10.1371/journal.pcbi.1012814

2025 · peer-reviewed journal · [DOI: 10.1371/journal.pcbi.1012814](https://doi.org/10.1371/journal.pcbi.1012814) · [code/repository](https://osf.io/preprints/psyarxiv/ezua5/)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 4

Studies in this paper: Study 1 · [Study 2](schulz2025b.md)

Tags: code available, online, Healthy adults, Psychiatry / Computational psychiatry

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Given clear feedback, participants distinguished sources that were helpful, uninformative, systematically wrong, and slanted toward one option, and even learned to read the systematically wrong source in reverse, which is well described by jointly inferring a source's accuracy and its slant. People began by expecting sources to be helpful, but bias detection was less complete than reliability detection, so a source that leans consistently one way is harder to correct for than one that is simply unreliable.

**Research question (LLM generated):** How people work out whether an information source is reliable, biased, or systematically wrong when the truth is eventually revealed.

**Study focus (LLM generated):** Learning the reliability and bias of an information source (misinformation learning) under full feedback

**Task description:** Acting as citizens of an alien planet, participants saw a 'news station' council of five experts endorsing the blue or green policy, chose which policy was better and set a confidence slider, then received full ground-truth feedback about which policy was actually better (true state drawn at p = 0.5 each trial). They interacted with four sources (helpful, random, blue-biased, opposite) in randomly ordered blocks of 28 trials, each block ending with 6 no-feedback probe trials and a trust/improvement question.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Other (information source / news station); world (feedback/ground truth). Source: news station endorsements + ground truth feedback. |
| Target (learns about) | Other (information source / news station); trustworthiness, reliability, and bias of information sources. |
| f, model | Bayesian belief updating (generic) |
| θ, parameters | alpha_b0, beta_b0, alpha_g0, beta_g0 (Beta priors), κ (confidence scaling), omega_alpha, omega_beta (update weights), λ (forgetting rate), sigma_c (response noise) |
| θ, social parameter | Prior parameters |
| Y, fit to | choice behavior (confidence ratings on continuous slider from "100% sure green" to "100% sure blue") |

## Computational level

**Players:** Single agent (participant), multi-target (4 news station types, each interacted with across separate blocks)

**Agent constellation:** Group [medium confidence] (Participants learn about the trustworthiness of one 'news station' source at a time (4 source types across separate blocks); the source produces signals but never responds to the participant, so it is closest to a single-other, no-live-exchange (dyadic-observation) topology rather than a live partner or group, even though the 'source' is an information-provider rather than a demonstrator.)

**Topic (LLM generated):** Advice, instruction and communicated information; Source credibility and expertise; Social cue integration

**Agent goal:**

- Inference: Doubly Bayesian inference: inferring which policy (blue or green) is actually better on each trial while simultaneously inferring the source's parameters b_I and g_I, i.e. whether it is helpful, random, inverted or blue-slanted.
- Evaluation: Explicitly rating, at the end of each block, how much the participant trusted the news station and how much it improved their decisions.

**Partner type:** artificial (Four imaginary 'news stations', each a panel of five experts whose blue/green endorsements were drawn from a binomial distribution with source-specific parameters (helpful .75/.75, random .5/.5, opposite .25/.25, blue-biased .9/.5); no real person was involved.)

**Setting:** online

**Stimuli:** Abstract symbols representing news stations (dot patterns in purple squares), colored endorsements (blue/green) from expert panels, confidence slider

### Main results and effect sizes

- Experiment 1 (N = 123, US adults on Prolific) used a news station paradigm in which five experts endorsed one of two policies and participants rated their confidence on a continuous slider, then received full feedback about the ground truth, across four blocked sources: helpful, random, opposite (systematically inverting) and blue-biased (favoring one option regardless of the truth); participants were told sources could vary in informativeness or bias but never which was which
- Probe trials at the end of each block, where all six possible endorsement patterns appeared without feedback, showed participants had learned the sources' statistical properties: psychometric slopes differed strongly by source (F(3,488) = 435.40, all Tukey comparisons p < .0001), positive for the helpful and blue-biased sources, lower for the random source and negative for the opposite source (t(122) = -17.10), meaning participants inverted rather than merely ignored systematically misleading evidence
- Learning about reliability and about bias came apart. Slopes were significantly above zero even for the random source (p < .0001), so participants continued to treat pure noise as slightly informative, and intercepts, which index the bias, did not differ from zero for the helpful, random or opposite sources (p > 0.2) and did not differ among them (Tukey p > 0.9)
- The blue-biased source's intercept did shift negatively and differed from all others (F(3,488) = 11.82, p < .001; t(122) = -5.54), but most individual participants remained within the range of the other three sources, so bias was detected at the group level while many individuals failed to notice it
- A nine-parameter Bayesian model that solves the dual problem of learning the state while learning the source's parameters captured the data well for slopes (r = 0.92 across participants) and far less well for intercepts (r = 0.36), mirroring participants' own difficulty with bias
- Learning dynamics across block quarters showed the opposite source's slope turning negative over time, that is participants moving from ignoring to inverting, the random source's slope drifting toward zero, and accuracy against the opposite source rising from chance almost to the level achieved with the helpful source (source x trial interaction chi2(3) = 239.43)
- Individual-level regressions confirmed the same pattern (source x block-half interaction: slopes F(3,976) = 27.17; intercepts F(3,976) = 5.99), with opposite-source slopes falling between halves (Tukey p < 0.0001) and blue-biased intercepts declining (p = 0.0005), and model-data correlations of r = 0.90 for slopes against r = 0.57 for intercepts
- Fitted parameters showed a positively skewed prior belief about sources (mean 0.60, SD 0.11) and an updating ratio centered on 1 (mean 1.09, SD 0.56; t(122) = 1.80, p = 0.074), so participants began mildly trusting but did not update in a systematically hopeful or unforgiving way

**Effect sizes:**

- F(3,488) = 435.40, all Tukey comparisons p < .0001; t(122) = -17.10; F(3,488) = 11.82, p < .001; t(122) = -5.54; r = 0.92 across participants; r = 0.36; source x trial interaction chi2(3) = 239.43; source x block-half interaction: slopes F(3,976) = 27.17; intercepts F(3,976) = 5.99; mean 1.09, SD 0.56; t(122) = 1.80, p = 0.074

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (information source / news station) [social] |
| Source content | action/policy (endorsements/reports from news station experts) [social] |
| Target type | other (information source / news station) [social] |
| Target content | state (mental state; trustworthiness / reliability / bias of information source) [social] |

## Algorithmic level

**Winning model:** Doubly Bayesian ideal observer: a beta-binomial belief over the source parameters b (P(blue endorsement | blue better)) and g, marginalized into the trial-wise posterior over the true state, with 9 fitted parameters - Beta prior hyperparameters alpha_b0, beta_b0, alpha_g0, beta_g0; non-linear confidence scaling kappa (mean 3.83); asymmetric update weights omega_alpha (1.08) and omega_beta (1.06); forgetting rate lambda (0.04); and Gaussian response noise sigma_c. Fitted by MLE (differential evolution, DEoptim) to the confidence ratings.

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
\alpha _{b,t+1} = \alpha _{b,t} + \omega _\alpha  X_I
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

**Study design:** experiment (information source type (helpful/random/opposite/blue-biased) and feedback quality (full feedback vs noisy feedback experiments))

**Field of study:** Psychiatry / Computational psychiatry

**Method:** behavioral / online

**Population:** healthy adults (M=38.72)

**Sample size:** N = 123 US adults (Prolific; 58 female, 63 male, 2 other/prefer not to say; M_age = 38.72, SD = 11.07). Excluded on two pre-set criteria (see S1 Text). Incentivized for accuracy and for honest confidence reporting.

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Role of modeling:** outcome / biomarker (Fitted slopes/intercepts (and Bayesian prior and updating-ratio parameters) differed systematically across source types and were attenuated under noisy relative to full feedback, and were used as outcomes comparing conditions.)

**Code / repository:** [https://osf.io/preprints/psyarxiv/ezua5/](https://osf.io/preprints/psyarxiv/ezua5/)

**Limitations (from the paper):**

- the purpose of our model fitting was to show general alignment between Bayesian-like learning patterns and participant behavior and not to make strong statements about a particular class of model or parameters"
- "we rely on a medium to high number of parameters that are partially intertwined. Future modelling will have to disentangle these factors"
- "our tightly controlled task came at the cost of external validity, and the statistical learning task we presented participants with was necessarily abstract"
- "our pure Bayesian ability to learn the trustworthiness of information sources might only be a marginal factor driver behind our real-world attitudes and media choices"
- "we did not set out this study to focus on individual differences, and larger samples are usually necessary to pin down individual differences in this field

**Future directions (from the paper):**

- We rely on a medium to high number of parameters that are partially intertwined. Future modeling will have to disentangle these factors. For example, resource-rational accounts might explain why only some participants learned the bias.
- To pin down specific effects such as the learning biases further, targeted experiments will also be necessary, for example, ones that might change the quality of a source mid-way through a block.
- More realistic extensions of our paradigm may present participants with actual news sources like newspapers and with more realistic stimuli like news headlines.
- This can be modeled as a recursive theory of mind, where a sender tries to hack the inference process of a receiver and where this receiver might try to infer about such a hacking scheme... It would be interesting to consider the effects of such recursive modeling in our task.
- Future iterations might take into account this information-seeking perspective, adding key computational challenges but potentially letting us observe interesting behavioral patterns.
- It would be interesting to consider how trust and utility tradeoff: for example, would we rather (pay to) hear from a useful but untrustworthy liar or a less useful but trustworthy source?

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

Study ID `a810046b519d4623e_s1` · [Open this study on the review website](../index.html#paper/schulz2025a)
