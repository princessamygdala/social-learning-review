# Hula et al. (2015)

**Monte Carlo planning method estimates planning horizons during interactive social exchange**

Hula, A., Montague, P. R., & Dayan, P. (2015). Monte Carlo planning method estimates planning horizons during interactive social exchange. *PLoS Computational Biology*, *11*(6), e1004254. https://doi.org/10.1371/journal.pcbi.1004254

2015 · peer-reviewed journal · [DOI: 10.1371/journal.pcbi.1004254](https://doi.org/10.1371/journal.pcbi.1004254) · [code/repository](https://github.com/AndreasHula/Trust.Allmaterialwasgener-)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 3

Tags: Wilson–Collins validated (simulation, parameter and model recovery, posterior predictive checks), code available, behavioral, Clinical or lesion, Neuroscience

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** The contribution is mainly methodological: Monte Carlo tree search makes an interactive partially observable model estimable for real exchange data, with guilt-related inequity aversion recovered reliably while planning depth and depth of theory of mind are only partly identifiable and can be confused when a partner is impulsive. Applied to existing clinical data, it suggested lower inferred guilt in borderline trustees and shallower planning by the partners who played them.

**Research question (LLM generated):** Whether how far ahead people plan and how deeply they model a partner during repeated economic exchange can be recovered from their choices using tractable approximate planning.

**Study focus (LLM generated):** Monte-Carlo tree search (POMCP) method for estimating planning horizon and theory-of-mind depth in a multi-round trust game; belief updating about a partner's guilt/inequity type

**Task description:** In a multi-round trust game (10 rounds), an investor receives 20 monetary units per round and chooses how much to send to a trustee; the sent amount is tripled and the trustee decides how much to return. The paper develops an IPOMDP framework solved via Monte Carlo tree search (POMCP) to model planning horizons, theory of mind levels, and guilt-based inequality aversion in this exchange.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | other (partner); partner's investment/return actions in the trust game |
| Target (learns about) | other (partner); partner's inequality aversion (guilt parameter α) |
| f, model | Bayesian inverse planning or inverse RL |
| θ, parameters | k (theory-of-mind level), α (guilt / inequality aversion), P (planning horizon); discrete grid, β fixed at 1/3 |
| θ, social parameter | α |
| Y, fit to | choice behavior (investment and return decisions over 10 rounds) |

## Computational level

**Players:** Multi-agent (dyad), asymmetric (investor and trustee roles). Real subject data: N=195 dyads from Xiang et al. (2012), comprising healthy investors paired with various trustee groups.

**Agent constellation:** Dyadic-interactive (Computational/methods paper (Monte Carlo tree search / IPOMDP) modeling planning horizons in the two-agent (investor-trustee) multi-round trust task, applied to real dyadic subject behavioral data from Xiang et al. (2012); both agents act and observe each other's actions across 10 rounds.)

**Topic (LLM generated):** Social exchange; Mentalizing and social inference; Reciprocity; Fairness and inequity; Trust and trustworthiness; Strategic and recursive reasoning

**Agent goal:**

- Prediction: Predicting how much of a tripled investment the partner will repay in the current and subsequent rounds.
- Inference: Inferring the partner's latent inequality-aversion (guilt) type and the partner's own theory-of-mind level from the sequence of investments and repayments.
- Evaluation: Evaluating each candidate investment/repayment by a utility combining own monetary outcome with a guilt term penalizing advantageous inequality.
- Action / policy: Choosing how many of the 20 monetary units to invest (investor) or how much to return (trustee) each round, via a softmax over Q values.
- Simulation / planning: Forward planning over the remaining rounds of the exchange (planning horizon estimated by Monte Carlo tree search over the belief tree), including recursive simulation of what the partner will infer and do next.

**Partner type:** human (The fitted behavioral data are 195 real investor-trustee dyads from Xiang et al. (2012): healthy investors paired with anonymous ('impersonal'), briefly-met ('personal'), borderline personality disorder, and SES-matched trustees. The simulation sections use synthetic agents.)

**Setting:** lab

**Stimuli:** Monetary endowments, investment/return decisions (numerical amounts), no visual stimuli beyond game interface

### Main results and effect sizes

- Main Results:
- Guilt parameter is recovered with high reliability from simulated data (confusion matrix shows strong diagonal for all 3 guilt types)
- Theory of mind level shows slight overestimation tendency in trustees
- Planning horizon P=7 investors are misclassified as P=2 when paired with impulsive (P=2) trustees
- Trustee negative log-likelihood significantly better than random for the new model (mean NLL = 11.7 vs. chance threshold 16.1; p < 0.05), unlike the earlier Xiang et al. (2012) model which did not fit trustees significantly better than random
- Investor NLL slightly better than Xiang et al. (2012) model (11.7 vs. 11.98)
- BPD trustees show significantly lower guilt distribution compared to impersonal controls (Kolmogorov-Smirnov two-sample test, p < 0.05)
- Investor ToM significantly lower in all non-impersonal groups vs. impersonal controls (KS test, p < 0.05)
- Planning horizon significantly lower for investors playing BPD and low-SES trustees vs. impersonal controls (KS test, p < 0.05), but NOT significantly different for personal condition

**Effect sizes:**

- Kolmogorov-Smirnov tests at p < 0.05 reported; no standardized effect sizes (d, r, etc.) reported. Total gains difference for planning 2 vs. 7 "highly significant" (p < 0.01) at N=60 simulated games per condition.

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (dyadic partner) [social] |
| Source content | action/policy (investment and return decisions) [social] |
| Target type | other (dyadic partner) [social] |
| Target content | state (mental state; inequality aversion / guilt parameter) [social] |

## Algorithmic level

**Winning model:** IPOMDP solved via POMCP (Monte Carlo tree search); Fehr-Schmidt inequality aversion utility with Bayesian belief updating over partner guilt types; characterized by triplet (k, α, P) — theory of mind level k ∈ {0, 1, 2}, guilt α ∈ {0, 0.4, 1}, planning horizon P ∈ {0, 2, 7}; softmax decision rule with β = 1/3

**Family:** Bayesian inverse planning or inverse RL

**Family, as the paper names it (from the paper):** POMDP

**Class:** Belief updating; multi-agent planning under uncertainty

**MB / MF / Bayesian:** MB

**Learning algorithm class (LLM generated):** model-based RL

**Parameters** ([S] marks a social parameter):

- α (guilt / inequality aversion) ∈ {0, 0.4, 1} — Fehr-Schmidt parameter controlling aversion to unequal outcomes in one's favor [S]
- k (theory of mind level) ∈ {0, 2} for investor, {0, 1} for trustee — depth of recursive mentalizing about partner [S]
- P (planning horizon) ∈ {0, 2, 7} — number of future steps agent plans ahead [S]
- β (inverse temperature) = 1/3 (fixed) — controls stochasticity of softmax decision making
- γ (discount factor) = 1 (fixed)
- c (exploration constant for POMCP) = 25 (fixed)
- Initial belief prior: Dirichlet(1, 1, 1) over 3 guilt types (uniform)

**Update rule (LLM generated):**

```text
B_0 ~ DirMult(a_0), a_0 = (1, 1, 1) (Eq. 17); P[α^partner = α_i | h = ∅] = 1/3 (Eq. 18); a^i_{t+1} = a^i_t + P[o_{t+1} = observed action | α^partner = α_i] (Eq. 19, 'Belief State': Dirichlet-Multinomial posterior over the partner's guilt type, likelihood from the partner's intentional model). Tree-search value update: Q̃_new(a, h) = Q̃_old(a, h) + (1/N(h, a))·(R − Q̃_old(a, h)) (Eq. 6, POMCP)
```

**Social term (LLM generated):**

$$
r_I(a_I, a_T, \alpha _I) = w_I(a_I, a_T) - \alpha _I\cdot max{w_I(a_I, a_T) - w_T(a_I, a_T), 0}
$$

**Social parameter(s):** α (guilt/inequality aversion) — determines how much the agent penalizes outcomes that are unequal in their favor; k (theory of mind level) — determines depth of recursive modeling of the partner's beliefs and intentions; P (planning horizon) — determines how far ahead the agent plans in the social exchange

**Social parameter, fitted value:** α = 0.4

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| Full IPOMDP-POMCP (3 guilt states, 3 planning horizons, ToM 0-2) | Interactive POMDP | 3 | negative log-likelihood |
| Clamped IPOMDP (planning fixed at 2, 3 guilt states) | Interactive POMDP | 2 | negative log-likelihood |
| Xiang et al. 2012 model (5 guilt states, planning=2, grid-based) | Interactive POMDP | 2 | negative log-likelihood |

**Comparison metric:** Negative log-likelihood; Kolmogorov-Smirnov two-sample test for group-level parameter distribution comparisons

**Fitting method:** individual-level-fit (maximum likelihood estimation finding best (k, α, P) triplet for each dyad by simulating exchanges and accumulating negative log-likelihoods)

**Fitted data:** choice behavior (investment and return decisions over 10 rounds)

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Partial |
| 2. Design good models | Yes |
| 3. Simulate, simulate, simulate | Yes |
| 4. Fit the parameters | Yes |
| 5. Check parameter recovery | Yes |
| 6. Check model recovery | No |
| 7. Fit real data and compare models | Partial |
| 8. Validate the winning model | Partial |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | Yes |

## Study methodology, limitations and future directions

**Study design:** unclear

**Field of study:** Neuroscience

**Method:** behavioral (computational modeling of existing behavioral dataset)

**Population:** clinical

**Sample size:** Simulations: 8100 games (60 per parameter pairing) + 2025 validation games. Real data: N=195 dyads from Xiang et al. (2012) — 48 impersonal healthy trustees, 52 personal healthy trustees, 55 BPD trustees, 38 low-SES matched healthy trustees. Investors always healthy.

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Role of modeling:** characterization (Methods paper: a Monte-Carlo tree search (POMCP) solver for IPOMDPs demonstrated mainly on generated/simulated trust-task behavior to show how cognitive-social parameters shape behavior and can be inverted; no experimental manipulation of participants.)

**Code / repository:** [https://github.com/AndreasHula/Trust.Allmaterialwasgener-](https://github.com/AndreasHula/Trust.Allmaterialwasgener-)

**Limitations (from the paper):**

- One important lacuna is that although it is straightforward to use maximum likelihood to search over fixed parameters (such as ToM level, planning horizon or indeed temperature), it is radically harder to perform the computations that become necessary when these factors are incorporated into the structure of the intentional models"
- subjects assumed to make inferences about opponent's guilt but not about their theory of mind level or planning horizon
- the cognitive hierarchy theory assumes finite levels of mentalizing (Poisson with mean ~1.5)
- the planning horizon confusion when an impulsive trustee is paired with a far-sighted investor suggests difficulty distinguishing planning parameters in some dyad configurations

**Future directions (from the paper):**

- The algorithm opens the door to finer analysis of complicated social exchanges, possibly allowing optimization over initial prior values in the estimation or the analysis of higher levels of theory of mind, at least on tasks with lower fan-out in the search tree.
- It would also be possible to search over the inverse temperature parameter.
- Performing inference when theory-of-mind level and planning horizon are incorporated into the intentional models is radically harder
- it seems more promising to devise or exploit a simpler game in which this would be more straightforward.
- The finer classification of subjects along the three axes of theory of mind, planning horizon and guilt should provide a rich framework to classify deficits in clinical populations such as an inability to model others' intentions, ineffective model-based reasoning, and a lack of empathy.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: social; context: social |
| Algorithmic | structural; target |
| Neural | no imaging |

## Fields flagged low or medium confidence

- effect_size: LOW — No standardized effect sizes reported; only p-value thresholds and NLL values
- ecological_validity: MEDIUM — Assessment based on task features described in the paper
- model_comparison_metric: MEDIUM — No formal information criterion used; comparison via NLL threshold and KS tests

---

Study ID `a0982d65a745c9665_s1` · [Open this study on the review website](../index.html#paper/hula2015a)
