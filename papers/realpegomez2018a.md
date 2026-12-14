# Realpe-Gomez et al. (2018)

**Balancing selfishness and norm conformity can explain human behavior in large-scale Prisoner's Dilemma games and can poise human groups near criticality**

Realpe-Gomez, J., Andrighetto, G., Nardin, L. G., & Montoya, J. A. (2018). Balancing selfishness and norm conformity can explain human behavior in large-scale Prisoner's Dilemma games and can poise human groups near criticality. *Physical Review E*, 97(4), 042321.

2018 · peer-reviewed journal · [DOI: 10.1103/PhysRevE.97.042321](https://doi.org/10.1103/PhysRevE.97.042321)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 4

Tags: behavioral, Healthy adults, Cognitive science

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** The observed erosion of cooperation can be reproduced without appealing to network structure: a balance between payoff seeking and norm conformity is sufficient, and the same balance also generates the conditional-cooperation patterns seen in people. Human groups sat close to the boundary between the model's cooperative and non-cooperative regimes, suggesting cooperation in these settings is finely poised rather than robustly maintained.

**Research question (LLM generated):** Whether the decline of cooperation in large repeated social dilemmas can be explained by individuals trading off their own payoffs against conformity to a shared norm.

**Study focus (LLM generated):** Cooperation learning; norm conformity learning; social norm influence on cooperation in social dilemmas

**Task description:** Participants played a repeated weak Prisoner's Dilemma game with all their neighbors on a virtual network (either a 25x25 lattice or a heterogeneous network) for 52 rounds, choosing to cooperate or defect with the same action against all opponents, receiving payoffs of 7 ECUs for mutual cooperation, 10 ECUs for defection against a cooperator, and 0 ECUs when facing a defector.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Self (own payoffs) and others (neighbors' cooperation/defection actions); source: self + other (neighbors in network) |
| Target (learns about) | Own cooperation strategy (self); social norm salience and compliance (group) |
| f, model | experience-weighted attraction |
| θ, parameters | α (memory decay), A, x_0, y_0 (effective parameters of the mean-field single-agent model) |
| θ, social parameter | h |
| Y, fit to | choice behavior (cooperation rates over time; moody conditional cooperation probabilities) |

## Computational level

**Players:** Multi-agent (625 on lattice; 604 on heterogeneous network), network-based interactions (4 neighbors on lattice; 2-16 on heterogeneous network)

**Agent constellation:** Network (Large-scale Prisoner's Dilemma experiment where participants interacted simultaneously with all their neighbors on an explicit, experimentally manipulated graph structure (25x25 lattice with 4 fixed neighbors, or a heterogeneous network with 2-16 neighbors); network topology is a core manipulated/modeled variable.)

**Topic (LLM generated):** Norms, conformity and collective influence; Social exchange; Norm learning; Conformity and majority influence; Reciprocity [medium confidence]

**Agent goal:**

- Evaluation: Computing the utility of cooperating versus defecting as a weighted balance of the economic payoff (own and forgone earnings, via Experience Weighted Attraction) and the cost of acting against the social norm.
- Action / policy: Choosing to cooperate or defect on each of 52 rounds, the same action played against all neighbors simultaneously.
- Rule acquisition: Updating the perceived salience of the cooperation norm from neighbors' observed compliance and violations, which then scales how strongly the norm pulls behavior.

**Partner type:** human (Real co-participants occupying neighboring nodes of the network (4 neighbors on the square lattice, 2-16 on the heterogeneous network) in the original large-scale experiments.)

**Setting:** lab

**Stimuli:** Abstract binary choice (cooperate/defect), monetary payoffs in Experimental Currency Units (ECUs), information about neighbors' actions and normalized payoffs

### Main results and effect sizes

- Main Results:
- Model quantitatively reproduces decay of global cooperation from ~60% to ~35% over 52 rounds on both network topologies
- Model reproduces moody conditional cooperation (MCC) rule: probability of cooperation as a function of neighbors' cooperation, conditioned on own previous action
- Human groups found to be poised near a critical point in the model's phase diagram (relative Euclidean distance to critical line: 3% for heterogeneous network, 11% for lattice)
- Network topology does not significantly affect cooperation dynamics, consistent with absence of network reciprocity

**Effect sizes:**

- Relative distance to critical point: delta = 0.03 (heterogeneous network), delta = 0.11 (square lattice); no standard effect sizes (Cohen's d, r, etc.) reported; model fit is assessed visually and via Bayesian inference

### Source and target

| Role | Coded value |
|---|---|
| Source type | self [non-social] |
| Source content | outcome (material payoffs from PD game) [non-social] |
| Target type | self [non-social] |
| Target content | action/policy (own cooperation probability) [non-social] |

## Algorithmic level

**Winning model:** Norm-augmented EWA (Experience Weighted Attraction): x(t+1) = x(t)^(1-alpha) / [x(t)^(1-alpha) + (1-x(t))^(1-alpha) * exp(-beta * Delta_U[x(t)])], where Delta_U[x] = aKx^2 + (bK + 2h)x - h; 4 effective parameters (alpha, A, x_0, y_0) in the mean-field single-agent model

**Family:** experience-weighted attraction

**Family, as the paper names it (from the paper):** EWA

**Class:** prediction error learning; utility maximization with norm compliance

**MB / MF / Bayesian:** MB/MF hybrid

**Learning algorithm class (LLM generated):** hybrid RL (reinforcement + belief learning (EWA))

**Parameters** ([S] marks a social parameter):

- alpha (memory decay): controls exponential discount of past events; alpha_hat = 0.263 (heterogeneous network), 0.4417 (lattice)
- beta (bounded rationality / inverse temperature): success in choosing optimal strategy; small beta assumed
- h [S] (norm weight): relative influence of normative vs selfish considerations in utility
- w_C [S] (self-consistency weight): set to 1; agent's own norm compliance increases norm salience
- w_O [S] (social influence weight): norm salience increases with number of compliant peers
- w_I [S] (MCC interaction weight): social influence stronger when aligned with self-consistency
- a = h*w_I/K [S] (effective MCC parameter)
- b = (h*w_O + Delta_I_C)/K [S] (effective social influence + payoff parameter)
- Effective parameters: A_hat = 1.16 (heterogeneous), 1.413 (lattice); x_0_hat = -0.24 (heterogeneous), 0.0483 (lattice); y_0_hat = -0.71 (heterogeneous), -0.4346 (lattice)

**Update rule (LLM generated):**

```text
x_i(t+1) = 1 / (1 + e^{−β D_i(t+1)}) [Eq. 1, Sec. III 'The model']; D_i(t+1) = (1 − α) D_i(t) + ∆U_i(t) [Eq. 2]; ∆U_i(t) = ∆I_i(t) + h ∆N_i(t) [Eq. 3]; ∆I_i(t) = (∆I_C − ∆I_D) n_i(t)/K + ∆I_D [Eq. 4]; ∆N_i(t) = w_C [2s_i(t) − 1] + w_O n_i(t)/K + w_I s_i(t) n_i(t)/K [Eq. 5]; mean-field: x(t+1) = x(t)^{1−α} / (x(t)^{1−α} + [1 − x(t)]^{1−α} e^{−β∆U[x(t)]}) [Eq. 12]; ∆U[x] = aK x^2 + (bK + 2h) x − h [Eq. 13]; a = h w_I / K [Eq. 7]; b = (h w_O + ∆I_C) / K [Eq. 8]
```

**Social term (LLM generated):**

```text
h ∆N_i(t) in ∆U_i(t) = ∆I_i(t) + h ∆N_i(t) [Eq. 3], with the norm salience ∆N_i(t) = w_C [2s_i(t) − 1] + w_O n_i(t)/K + w_I s_i(t) n_i(t)/K [Eq. 5], where n_i(t) is the number of i's peers that cooperated at round t
```

**Social parameter(s):** h (norm weight): weights relative influence of normative vs selfish motivations; w_O (social influence): norm salience increases with number of cooperating peers; w_I (MCC interaction): social influence conditional on own cooperation (moody conditional cooperation)

**Social parameter, fitted value:** h

### Model comparison

- [{"name": "Norm-augmented EWA (full model with MCC, self-consistency, social influence)", "family": "EWA + normative", "n_params": 4, "metric": "Bayesian inference (pomp PMCMC)"}]
- Note: The paper does not formally compare multiple competing models via model comparison metrics. It presents one model and validates it against experimental data. References to MCC behavioral rule and reinforcement learning models (Horita et al.) are discussed qualitatively but not formally compared in this paper.

**Comparison metric:** No formal model comparison metric (no BIC/AIC/LOOIC). Bayesian inference via particle Markov chain Monte Carlo (PMCMC) using R package pomp; model validated by visual fit to experimental cooperation dynamics and MCC rule.

**Fitting method:** individual-level-fit (mean-field representative agent parameters estimated from aggregate experimental data via Bayesian inference)

**Fitted data:** choice behavior (cooperation rates over time; moody conditional cooperation probabilities)

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | not scored |
| 2. Design good models | No |
| 3. Simulate, simulate, simulate | Partial |
| 4. Fit the parameters | Yes |
| 5. Check parameter recovery | No |
| 6. Check model recovery | No |
| 7. Fit real data and compare models | No |
| 8. Validate the winning model | Partial |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | Partial |

## Implementation level

**fMRI model type:** none

**Analysis type:** N/A

**Contrasts:**

- N/A (no neuroimaging)

**Key regions:** N/A (no neuroimaging)

### Peak coordinates (MNI)

N/A (no neuroimaging)

## Study methodology, limitations and future directions

**Study design:** experiment (network structure (square lattice vs heterogeneous network) in large-scale repeated Prisoner's Dilemma (reanalysis of Zaragoza experiment data))

**Field of study:** Cognitive science

**Method:** behavioral (re-analysis of existing experimental data from Garcia-Lazaro et al., 2012)

**Population:** healthy adults

**Sample size:** N = 625 (square lattice experiment) + N = 604 (heterogeneous network experiment); from Garcia-Lazaro et al. (2012) experiments conducted in Zaragoza

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Role of modeling:** characterization (An EWA-based norm-conformity model was fit to existing large-scale PD data and reproduced global cooperation dynamics; inferred parameters were used to locate human groups near criticality, characterizing behavior rather than being contrasted across a manipulation.)

**Code / repository:** not reported

**Limitations (from the paper):**

- Clearly, more theoretical and empirical work is needed to reach solid conclusions"
- the model relies on mean field approximation that neglects individual heterogeneity
- the adiabatic approximation may not capture the initial transient regime well
- experiments with varying payoff matrices are needed to more directly address findings
- the model is restricted to static networks
- it may be difficult to observe signatures of criticality in experimental setups with human groups of fixed size.

**Future directions (from the paper):**

- Clearly, more theoretical and empirical work is needed to reach solid conclusions
- for example, machine learning techniques like the maximum entropy approach can be used to carry out a complementary data-driven analysis.
- Experiments that vary some of the relevant parameters of the model, e.g., the payoff matrices, specifically targeted to more directly address our findings need to be performed.
- In the future, a more general model could be used, along with model selection techniques, to investigate which of the two approximations is more accurate, i.e., assuming all weight on model-free reinforcement learning or assuming equal weight for both model-free and model-based reinforcement.
- A possible way to resolve the ambiguity of whether subjects indirectly infer normative information from material payoffs could be to design experiments where this peculiar situation does not hold.
- Another interesting question that arises is whether there may be a connection between the signatures of criticality observed here in a group of decision makers and those that have been observed in the brains powering the decision making itself.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: social; context: social |
| Algorithmic | parametric; source+target |
| Neural | no imaging |

## Fields flagged low or medium confidence

- doi: MEDIUM confidence (not explicitly printed as DOI string in extracted text; inferred from journal, year, volume)
- effect_size: LOW confidence (no standard effect sizes reported; only relative distance to critical point and visual fit)
- all_models_tested: MEDIUM (only one model is formally presented; alternatives discussed but not formally tested)
- model_comparison_metric: LOW (no formal model comparison metric used)

---

Study ID `a2c08d3018fe4637d_s1` · [Open this study on the review website](../index.html#paper/realpegomez2018a)
