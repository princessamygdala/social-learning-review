# Siegel et al. (2018), Study 4 of 7

**Beliefs about bad people are volatile**

Siegel, J. Z., Mathys, C., Rutledge, R. B., & Crockett, M. J. (2018). Beliefs about bad people are volatile. *Nature Human Behaviour*, *2*(10), 750-756. https://doi.org/10.1038/s41562-018-0425-1

2018 · peer-reviewed journal · [DOI: 10.1038/s41562-018-0425-1](https://doi.org/10.1038/s41562-018-0425-1) · [code/repository](https://osf.io/5s23d/)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 4

Studies in this paper: [Study 1](siegel2018a.md) · [Study 2](siegel2018b.md) · [Study 3](siegel2018c.md) · Study 4 · [Study 5](siegel2018e.md) · [Study 6](siegel2018f.md) · [Study 7](siegel2018g.md)

Tags: Wilson–Collins validated (simulation, parameter and model recovery, posterior predictive checks), code available, online, Healthy adults, Psychiatry / Computational psychiatry

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Beliefs about a person's basketball ability stabilized equally for good and poor players, while the asymmetry appeared only for moral character. The readiness to keep revising a negative judgment is specific to morality rather than a general feature of learning about undesirable traits.

**Research question (LLM generated):** Whether unstable impressions of poor performers arise for any negative attribute or only for moral character.

**Study focus (LLM generated):** Domain specificity of the asymmetry: inferring moral character vs non-moral competence

**Task description:** Participants were randomized between subjects to a morality condition, predicting the moral choices of two agents differing in character, or a competence condition, predicting the basketball performance of two agents differing in skill, with a monetary bonus for accuracy.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | other; observed moral choices of agents (whether they accept money for harming a victim) |
| Target (learns about) | other; agents' moral character (harm aversion trait, kappa) |
| f, model | hierarchical Gaussian filter |
| θ, parameters | ω_bad, β_bad, ω_good, β_good |
| θ, social parameter | omega |
| Y, fit to | choice behavior (trial-by-trial binary predictions of agent's choices) |

## Computational level

**Players:** Single agent (participant), multi-target (2 agents: 1 "good", 1 "bad")

**Agent constellation:** Dyadic-observation

**Topic (LLM generated):** Affective, moral and prosocial learning; Mentalizing and social inference; Moral learning; Trait and impression learning; Competence and reliability as attributes

**Agent goal:**

- Prediction: Predicting whether each agent accepts or rejects an offer of a given amount of money for a given number of shocks (morality condition), or whether the agent succeeds or fails at scoring a given number of points in a given number of minutes (competence condition).
- Inference: Inferring the agent's latent harm aversion kappa in the morality condition, or the agent's latent basketball skill tau in the competence condition.
- Evaluation: Rating the agent's morality (nasty to nice) or basketball skill (beginner to expert) plus certainty every third trial, and entrusting money to each agent in a post-task trust game used as a manipulation check.

**Partner type:** artificial (Simulated agents in both conditions: morality condition kappa = 0.3 vs 0.7, competence condition tau = 0.7 (low skill) vs 0.3 (high skill), beta fixed at 100.)

**Setting:** online

**Stimuli:** Binary choice outcomes (agent accepts/rejects money-for-shocks offers), text-based monetary and shock amounts, continuous character rating scales (nasty-nice), uncertainty rating scales

### Main results and effect sizes

- Main Results:
- The uncertainty/volatility asymmetry was specific to the moral domain and did not appear for competence

**Effect sizes:**

- Main Results:
- The uncertainty/volatility asymmetry was specific to the moral domain and did not appear for competence

### Source and target

- Learning from observing agents' moral choices (accept/reject money-for-shocks) about agents' moral character (harm aversion trait kappa). Asymmetric Bayesian updating with greater volatility for beliefs about immoral agents.

## Algorithmic level

**Winning model:** Same reduced Hierarchical Gaussian Filter (mu, sigma, omega) applied to each condition; between-agent differences in uncertainty and volatility were present in the morality condition and absent in the competence condition (difference in omega: morality = 0.316 +/- 0.069, competence = -0.060 +/- 0.069, P < 0.001).

**Family:** hierarchical Gaussian filter

**Family, as the paper names it (from the paper):** HGF

**Class:** Belief updating / prediction error learning

**MB / MF / Bayesian:** Bayesian

**Learning algorithm class (LLM generated):** Bayesian or probabilistic inference

**Parameters** ([S] marks a social parameter):

- omega (tonic volatility): governs the rate at which beliefs evolve over time (Gaussian random walk step size in log space). Key social parameter [S]. Fitted separately per agent per participant. Prior: mean = -4, variance = 1. Study 1 means: bad = -3.779, good = -4.212. Study 2 means: bad = -3.411, good = -3.877.
- beta (prediction noise): sensitivity of predictions to relative utility of outcomes (softmax inverse temperature). Prior: mean = 1 (log space), variance = 1.
- mu_2 (belief about agent's kappa): fixed prior mean = 0.5 (logit space), variance = 0. Trial-wise updated state, not freely estimated.
- sigma_2 (belief uncertainty): fixed prior = 0.35 (log space), variance = 0. Trial-wise updated state.

**Update rule (LLM generated):**

$$
\Delta  \propto  \sigma _{2} \delta _{1}^{i}
$$

**Social term (LLM generated):**

```text
x₂ 'signifies the agent's (logit-transformed) κ' (harm aversion) and µ̂₁ⁱ = s(µ₂ⁱ⁻¹) (Eq. 8); decision model V_harmⁱ = (1 − µ̂₁ⁱ) Δmⁱ − µ̂₁ⁱ Δsⁱ (Eq. 9), P_harmⁱ = s(βV_harmⁱ) (Eq. 10) (Supplementary Methods, 'Decision Model', p. 34); ω is fitted separately per agent (bad vs good) and is the key social parameter
```

**Social parameter(s):** omega [S] -- tonic volatility of beliefs about agent's moral character (harm aversion). Higher omega = more volatile/uncertain beliefs = faster updating. The key finding is that omega is systematically higher for bad agents than good agents, indicating beliefs about immoral others are more volatile.

**Social parameter, fitted value:** omega = -4

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| HGF (2-level reduced) | Hierarchical Gaussian Filter / Bayesian belief updating | 2 | LME + BMS (protected exceedance probability) |
| 1 learning rate Rescorla-Wagner | Rescorla-Wagner | 2 | LME + BMS |
| 2 learning rate Rescorla-Wagner | Rescorla-Wagner | 3 | LME + BMS |

**Comparison metric:** Log-model evidence (LME) summed across studies; Bayesian Model Selection (BMS) with protected exceedance probability (random-effects procedure across all N = 1,419 participants). HGF achieved protected exceedance probability indistinguishable from 1 for both agents.

**Fitting method:** individual-level-fit (MAP estimation via BFGS optimization in HGF Toolbox, TAPAS)

**Fitted data:** choice behavior (trial-by-trial binary predictions of agent's choices)

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | Yes |
| 3. Simulate, simulate, simulate | Yes |
| 4. Fit the parameters | Yes |
| 5. Check parameter recovery | Partial |
| 6. Check model recovery | No |
| 7. Fit real data and compare models | Yes |
| 8. Validate the winning model | Yes |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | Partial |

## Implementation level

**fMRI model type:** none

**Analysis type:** N/A

**Contrasts:**

- N/A (behavioral study)

**Key regions:** N/A (no neuroimaging)

### Peak coordinates (MNI)

N/A (no neuroimaging)

## Study methodology, limitations and future directions

**Field of study:** Psychiatry / Computational psychiatry

**Method:** online / behavioral

**Population:** healthy adults

**Sample size:** N = 220 analyzed of 280 recruited (AMT): morality n = 109 (31 excluded), competence n = 111 (29 excluded). Powered a priori for 104 per condition.

**Publication type:** peer-reviewed journal

**Preregistered:** Partial (Study 6 preregistered on OSF: https://osf.io/5s23d/; Studies 1-5 not preregistered)

**Code / repository:** [https://osf.io/5s23d/](https://osf.io/5s23d/)

**Limitations (from the paper):**

- Our paradigm has an important limitation: accepting money in exchange for shocks that are painful but not dangerous is a relatively mild moral transgression"
- "it is unclear how these results will generalize to learning about more extreme transgressions, such as assault, rape, or murder"
- authors note the need for future work to directly manipulate perceived threat while holding behavior constant.

**Future directions (from the paper):**

None recorded.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: social; context: none |
| Algorithmic | parametric; target+context |
| Neural | no imaging |

## Fields flagged low or medium confidence

- `preregistered`: MEDIUM -- only Study 6 was preregistered; coded as "Partial"
- `wc_guidelines.rule_5`: MEDIUM -- partial parameter recovery (tested RW vs HGF recovery direction but no formal HGF parameter recovery)
- `effect_size`: HIGH -- all effect sizes computed from reported Z-statistics and N using Rosenthal's r = Z/sqrt(N)
- All other fields: HIGH confidence

## Task figure

![Task figure](../task_figures/aa975564adbb29669.jpg)

Automatically extracted from the paper PDF: the largest image on the page carrying the Figure 1 caption. Occasionally this is the wrong panel.

---

Study ID `aa975564adbb29669_s4` · [Open this study on the review website](../index.html#paper/siegel2018d)
