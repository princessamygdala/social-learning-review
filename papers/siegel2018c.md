# Siegel et al. (2018), Study 3 of 7

**Beliefs about bad people are volatile**

Siegel, J. Z., Mathys, C., Rutledge, R. B., & Crockett, M. J. (2018). Beliefs about bad people are volatile. *Nature Human Behaviour*, *2*(10), 750-756. https://doi.org/10.1038/s41562-018-0425-1

2018 · peer-reviewed journal · [DOI: 10.1038/s41562-018-0425-1](https://doi.org/10.1038/s41562-018-0425-1) · [code/repository](https://osf.io/5s23d/)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 4

Studies in this paper: [Study 1](siegel2018a.md) · [Study 2](siegel2018b.md) · Study 3 · [Study 4](siegel2018d.md) · [Study 5](siegel2018e.md) · [Study 6](siegel2018f.md) · [Study 7](siegel2018g.md)

Tags: Wilson–Collins validated (simulation, parameter and model recovery, posterior predictive checks), code available, online, Healthy adults, Psychiatry / Computational psychiatry

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Adding noise to the agents' choices did not remove the pattern: impressions of the harmful agent remained more uncertain and were revised more readily. The effect does not depend on the bad agent behaving in an unusually predictable way.

**Research question (LLM generated):** Whether the asymmetry survives when the agents' behavior is made less consistent.

**Study focus (LLM generated):** Replication of the moral-impression asymmetry with noise added to the agents' choice behavior

**Task description:** Participants predicted, trial by trial with immediate accuracy feedback, which of two options each of two agents chose - more money for the agent plus more shocks to a victim, or less money and fewer shocks - and periodically rated their impression of each agent's moral character and their certainty about that impression. Noise was added to the agents' choice sequences relative to Studies 1-2.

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

**Topic (LLM generated):** Affective, moral and prosocial learning; Mentalizing and social inference; Modulators and contexts of learning; Uncertainty and change; Moral learning; Trait and impression learning; Uncertainty and change

**Agent goal:**

- Prediction: Predicting each agent's next choice between the more harmful and less harmful option when the agent's behavior is noisy rather than deterministic.
- Inference: Inferring each agent's harm-aversion kappa from a stochastic choice sequence.
- Evaluation: Rating the agent's moral character (nasty to nice) and certainty every third trial; participants were also told they would later decide whether to trust each agent in a one-shot trust game.

**Partner type:** artificial (Simulated agents (kappa = 0.3 vs 0.7) with beta fixed at 1.5, making their choices stochastic rather than deterministic.)

**Setting:** online

**Stimuli:** Binary choice outcomes (agent accepts/rejects money-for-shocks offers), text-based monetary and shock amounts, continuous character rating scales (nasty-nice), uncertainty rating scales

### Main results and effect sizes

- Main Results:
- Replicated all findings of Study 2: greater trial-wise uncertainty about the bad agent (bad 0.081+/-0.001 vs good 0.066+/-0.001, Z = 7.101, P < 0.001); greater subjective uncertainty (bad 35.609+/-1.432 vs good 30.858+/-1.665, Z = 3.896, P < 0.001); faster updating for the bad agent (larger omega, bad = -3.468+/-0.042)

**Effect sizes:**

- Main Results:
- Replicated all findings of Study 2: greater trial-wise uncertainty about the bad agent (bad 0.081+/-0.001 vs good 0.066+/-0.001, Z = 7.101, P < 0.001); greater subjective uncertainty (bad 35.609+/-1.432 vs good 30.858+/-1.665, Z = 3.896, P < 0.001); faster updating for the bad agent (larger omega, bad = -3.468+/-0.042)

### Source and target

- Learning from observing agents' moral choices (accept/reject money-for-shocks) about agents' moral character (harm aversion trait kappa). Asymmetric Bayesian updating with greater volatility for beliefs about immoral agents.

## Algorithmic level

**Winning model:** Reduced (two-level) Hierarchical Gaussian Filter: trial-wise beliefs about each agent's harm-aversion parameter kappa evolve as a Gaussian random walk whose step size is governed by a participant- and agent-specific volatility parameter omega, yielding a belief mean mu, belief uncertainty sigma and volatility omega. It outperformed simpler Rescorla-Wagner models and models that do not represent belief uncertainty; key result omega_bad > omega_good (Study 1: bad = -3.779 +/- 0.102, good = -4.212 +/- 0.104, P = 0.001; Study 2: bad = -3.411 +/- 0.051, good = -3.877 +/- 0.051, P < 0.001).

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

**Sample size:** N = 135 analyzed of 162 recruited (AMT; 27 excluded for below-chance accuracy).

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

Study ID `aa975564adbb29669_s3` · [Open this study on the review website](../index.html#paper/siegel2018c)
