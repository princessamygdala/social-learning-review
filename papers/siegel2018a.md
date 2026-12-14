# Siegel et al. (2018), Study 1 of 7

**Beliefs about bad people are volatile**

Siegel, J. Z., Mathys, C., Rutledge, R. B., & Crockett, M. J. (2018). Beliefs about bad people are volatile. *Nature Human Behaviour*, *2*(10), 750-756. https://doi.org/10.1038/s41562-018-0425-1

2018 · peer-reviewed journal · [DOI: 10.1038/s41562-018-0425-1](https://doi.org/10.1038/s41562-018-0425-1) · [code/repository](https://osf.io/5s23d/)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 4

Studies in this paper: Study 1 · [Study 2](siegel2018b.md) · [Study 3](siegel2018c.md) · [Study 4](siegel2018d.md) · [Study 5](siegel2018e.md) · [Study 6](siegel2018f.md) · [Study 7](siegel2018g.md)

Tags: Wilson–Collins validated (simulation, parameter and model recovery, posterior predictive checks), code available, online, Healthy adults, Psychiatry / Computational psychiatry

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Beliefs about someone who harmed others for money kept shifting, while beliefs about someone who refused stabilized. People appear reluctant to commit to the conclusion that another person is bad, leaving that judgment open to revision in a way that good impressions are not.

**Research question (LLM generated):** Whether impressions of a person who behaves badly are held less firmly than impressions of a person who behaves well.

**Study focus (LLM generated):** Moral impression formation: asymmetric uncertainty and volatility of beliefs about good vs bad agents

**Task description:** Participants predicted, trial by trial with immediate accuracy feedback, which of two options each of two agents chose - more money for the agent plus more shocks to a victim, or less money and fewer shocks - and periodically rated their impression of each agent's moral character and their certainty about that impression.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | other; observed moral choices of agents (whether they accept money for harming a victim) |
| Target (learns about) | other; agents' moral character (harm aversion trait, kappa) |
| f, model | hierarchical Gaussian filter |
| θ, parameters | ω_bad, β_bad, ω_good, β_good (ω and β fitted separately per agent) |
| θ, social parameter | omega |
| Y, fit to | choice behavior (trial-by-trial binary predictions of agent's choices) |

## Computational level

**Players:** Single agent (participant), multi-target (2 agents: 1 "good", 1 "bad")

**Agent constellation:** Dyadic-observation [medium confidence] (Participant passively predicts/observes the choice sequences of two independent fictional agents ('good' and 'bad') one at a time; neither agent interacts live with or responds to the participant. Coded as Dyadic-observation as the closest fit since the two agents are learned about via two parallel single-agent observation streams rather than simultaneous group exposure or a specified network.)

**Topic (LLM generated):** Affective, moral and prosocial learning; Mentalizing and social inference; Moral learning; Trait and impression learning

**Agent goal:**

- Prediction: Predicting on each of 50 trials whether the agent will choose the more harmful option (more money for the agent plus more shocks to the victim) or the less harmful option.
- Inference: Inferring each agent's hidden harm-aversion parameter kappa, i.e. their exchange rate between own money and another person's pain, from the sequence of choices.
- Evaluation: Rating the agent's moral character on a continuous nasty-to-nice scale every third trial, plus a paired rating of certainty about that characterization.

**Partner type:** artificial (The two 'Deciders' were simulated: their choices were generated from a utility model with fixed kappa (bad = 0.3, good = 0.7) and beta fixed at 100 (deterministic). They were framed as people deciding whether to shock a victim in another room.)

**Setting:** lab

**Stimuli:** Binary choice outcomes (agent accepts/rejects money-for-shocks offers), text-based monetary and shock amounts, continuous character rating scales (nasty-nice), uncertainty rating scales

### Main results and effect sizes

- Main Results:
- Beliefs about the bad agent were more volatile than about the good agent (omega: bad = -3.779, good = -4.212, P = 0.001)

**Effect sizes:**

- Main Results:
- Beliefs about the bad agent were more volatile than about the good agent (omega: bad = -3.779, good = -4.212, P = 0.001)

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

**Study design:** experiment (agent moral character (good kappa=0.7 vs bad kappa=0.3); trait domain (morality vs competence); mid-task preference shifts (Study 6))

**Field of study:** Psychiatry / Computational psychiatry

**Method:** behavioral / online

**Population:** healthy adults

**Sample size:** N = 38 of 39 recruited (lab, University of Oxford subject pool; 1 excluded for below-chance accuracy).

**Publication type:** peer-reviewed journal

**Preregistered:** Partial (Study 6 preregistered on OSF: https://osf.io/5s23d/; Studies 1-5 not preregistered)

**Role of modeling:** outcome / biomarker (HGF volatility omega was compared between conditions and was consistently higher (more volatile) for bad than good agents; the between-agent omega difference was larger in the morality than the competence condition.)

**Code / repository:** [https://osf.io/5s23d/](https://osf.io/5s23d/)

**Limitations (from the paper):**

- Our paradigm has an important limitation: accepting money in exchange for shocks that are painful but not dangerous is a relatively mild moral transgression"
- "it is unclear how these results will generalize to learning about more extreme transgressions, such as assault, rape, or murder"
- authors note the need for future work to directly manipulate perceived threat while holding behavior constant.

**Future directions (from the paper):**

- It is unclear how these results will generalize to learning about more extreme transgressions, such as assault, rape, or murder.
- By considering uncertainty of beliefs in addition to valence, future work may shed new light on how the mechanisms supporting different dimensions of person perception relate to one another.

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

Study ID `aa975564adbb29669_s1` · [Open this study on the review website](../index.html#paper/siegel2018a)
