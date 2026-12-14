# Collette et al. (2017)

**Neural computations underlying inverse reinforcement learning in the human brain**

Collette, S., Pauli, W. M., Bossaerts, P., & O'Doherty, J. (2017). Neural computations underlying inverse reinforcement learning in the human brain. *eLife*, 6, e29718. https://doi.org/10.7554/eLife.29718

2017 · peer-reviewed journal · [DOI: 10.7554/eLife.29718](https://doi.org/10.7554/eLife.29718)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 5

Tags: Wilson–Collins validated (simulation, parameter and model recovery, posterior predictive checks), fMRI · neural, Healthy adults, Neuroscience

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Observers recover the reward structure behind an actor's choices by reasoning about the actor's preferences, so they can use the observation even when the actor wants different things than they do, though they do this less well when preferences diverge. Value was represented in medial prefrontal cortex in terms of the observed agent's preferences rather than the observer's own, which places perspective-taking inside the learning computation itself.

**Research question (LLM generated):** Whether people infer what another person's choices reveal about hidden features of the world, rather than simply copying the choices, and how the brain supports that inference.

**Study focus (LLM generated):** Observational learning via inverse reinforcement learning — inferring hidden reward distributions from observed actions of agents with similar and dissimilar preferences

**Task description:** Participants observed two agents (one with similar, one with dissimilar food preferences) repeatedly choose between pairs of three slot machines with hidden food outcomes, then chose between the same slot machines themselves to maximize preferred food delivery.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Other (observed agent's slot machine choices); social agents with known similar/dissimilar food preferences |
| Target (learns about) | World; hidden probability distribution of food outcomes over slot machines |
| f, model | Bayesian inverse planning or inverse RL |
| θ, parameters | epsilon_c(i), i = 1..3 (updating constants for the chosen arm's outcome probabilities; applied flipped to the unchosen arm), b (softmax exploitation intensity) |
| θ, social parameter | ε_c |
| Y, fit to | choice behavior |

## Computational level

**Players:** Single agent (participant/observer), multi-target (2 agents: 1 similar-preference, 1 dissimilar-preference)

**Agent constellation:** Dyadic-observation (Participants passively observe one agent at a time (similar- or dissimilar-preference, across two separate sessions) making repeated slot-machine choices with hidden outcomes; the observed agent does not respond to the participant.)

**Topic (LLM generated):** Learning strategies, modalities and selection; Mentalizing and social inference; Affective, moral and prosocial learning; Observational learning; Imitation; Emulation; Preference learning; Self-other distinction

**Agent goal:**

- Prediction: Predicting which slot machine the observed agent will select next, and the food outcome distribution behind each machine.
- Inference: Inferring the hidden probability distribution of three food items over three slot machines from the agent's choices plus the agent's known food preference ranking.
- Action / policy: Choosing, on the participant's own trials, the slot machine most likely to deliver their own preferred food.
- Simulation / planning: Simulating the choice problem in the agent's value space, i.e. 'what it would be like' to be the similar or dissimilar agent, in order to invert their actions.

**Partner type:** artificial (The two 'agents' were presented as real players via (pseudo) live video feed but were softmax learners simulated with fixed learning rate and temperature.)

**Setting:** lab

**Stimuli:** Fractals (slot machine labels), food items (hidden outcomes ranked by preference), pseudo video-feed of agents

### Main results and effect sizes

- Inverse RL outperformed imitation RL in BMS for both similar and dissimilar conditions (exceedance probability ~1.0 for inverse RL)
- Participants performed significantly worse in dissimilar vs. similar condition (one-tailed p = 0.04 after Fisher transform)
- dmPFC encoded expected value in agent-referential (not self-referential) preference space for both similar and dissimilar agents (no significant difference between conditions, t-test p > 0.5)
- TPJ/pSTS, pre-SMA, and dorsal striatum encoded inverse RL entropy reduction (belief update) signals (whole-brain FWE cluster-corrected p < 0.05)
- dmPFC value signal predicted behavioral performance on the slot machine task (r = 0.39, p < 0.01)
- TPJ/pSTS entropy signal did not predict behavioral performance (r = 0.17, p > 0.25)
- Confusion matrices confirmed inverse RL and imitation RL are distinguishable models

**Effect sizes:**

- Spearman rank correlation between participant and agent choices: rs_sim = 0.7 (similar), rs_dis = 0.6 (dissimilar)
- dmPFC value-performance correlation: R = 0.39, p < 0.01
- TPJ/pSTS entropy-performance correlation: R = 0.17, p > 0.25

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (observed agent — similar or dissimilar preference agent) [social] |
| Source content | action/policy (repeated binary slot machine choices) [social] |
| Target type | world (reward/outcome distribution over slot machines) [non-social] |
| Target content | outcome (probability distribution of food items across slot machines) [non-social] |

## Algorithmic level

**Winning model:** Approximate inverse RL (Bayesian-inspired belief updating over outcome distribution matrix D; parameters: ε_c(i) and ε_u(i) updating constants for chosen/unchosen arms, softmax β)

**Family:** Bayesian inverse planning or inverse RL

**Family, as the paper names it (from the paper):** Bayesian belief updating

**Class:** Inverse reinforcement learning (inferring reward/outcome distributions from observed actions)

**MB / MF / Bayesian:** MB

**Learning algorithm class (LLM generated):** model-based RL

**Parameters** ([S] marks a social parameter):

- ε_c(i): updating constants for chosen arm outcome probabilities (3 values for 3 outcomes) [S] — agent's choice updates beliefs about reward distribution
- ε_u(i): updating constants for unchosen arm outcome probabilities (3 values for 3 outcomes) [S] — agent's non-choice updates beliefs
- β (b): softmax exploitation intensity / choice temperature
- θ (imitation RL only): inversion parameter reflecting perceived similarity [S]
- η (imitation RL only): learning rate
- Mean fitted values: not reported

**Update rule (LLM generated):**

```text
Approximate inverse RL: Δ̄(c, i) ← ε_c(i) Δ̄(c, i), where i (=1, 2, 3) indexes outcomes, and 0 > ε1, ε2, ε3 > 1 denotes matrix element (c, i); Δ(c, i) ← ε_u(i) Δ(u, i), where u identifies the unchosen option in the pair of arms offered to the agent, and the vector [ε1, ε2, ε3] is flipped (Methods, 'Approximate inverse RL', p. 14); complete model: V_t = [∫ Δ p_t(Δ|θ) dθ] · v_a (Eq. 1), f(c|pair(c, u)) = logit(V_t(c) − V_t(u) | β) (Eq. 2), p_{t+1}(Δ(c, ·)|o, c, θ) ← p_t(Δ(c, ·)|o, c, θ) (Eq. 3) (p. 13)
```

**Social term (LLM generated):**

```text
The observer sees only the agent's choice c (not the outcome) and updates her posterior-mean belief about the outcome-probability matrix Δ of the chosen and unchosen slot machines with the updating constants ε_c(i) and ε_u(i), which 'depend on the observer's (and agent's) prior beliefs of Δ(θ) as well as the agent's exploitation intensity β' and are estimated from the data (Methods, 'Approximate inverse RL', p. 14)
```

**Social parameter(s):** ε_c(i) and ε_u(i) — updating constants that capture how the observer updates beliefs about slot machine outcome distributions based on the observed agent's choices; these implicitly encode the observer's model of the agent's preference-driven behavior

**Social parameter, fitted value:** ε_c

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| Inverse RL (approximate) | Bayesian/inverse RL | not explicitly stated (ε_c, ε_u updating vectors + β) | BIC/BMS |
| Imitation RL | Rescorla-Wagner | 3 | BIC/BMS |
| Counterfactual Imitation RL (cf-Imitation RL) | Rescorla-Wagner | 4 | BIC/BMS |
| Preference learning | Bayesian belief updating | not specified | BIC/BMS |

**Comparison metric:** BIC, Bayesian Model Selection (BMS) with exceedance probabilities (random effects)

**Fitting method:** individual-level-fit (MLE via fmincon with 3 random starting points, iterated for decay factor)

**Fitted data:** choice behavior

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | Yes |
| 3. Simulate, simulate, simulate | Partial |
| 4. Fit the parameters | Yes |
| 5. Check parameter recovery | No |
| 6. Check model recovery | Partial |
| 7. Fit real data and compare models | Yes |
| 8. Validate the winning model | Partial |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | Yes |

## Implementation level

**fMRI model type:** model-based fMRI (parametric regressors from inverse RL model: outcome prediction in agent-referential space, entropy/KL divergence update signal)

**Analysis type:** both (whole-brain analysis with FWE cluster correction + ROI analysis using anatomical dmPFC from Harvard-Oxford atlas for BMS)

**Contrasts:**

- Inverse RL outcome prediction (agent-referential expected value) at slot machine onset → dmPFC (x=0, y=40, z=40
- whole-brain FWE cluster-corrected p < 0.05)
- Inverse RL entropy reduction (KL divergence between posterior and prior) at agent choice revelation → TPJ/pSTS, pre-SMA, dorsal striatum (whole-brain FWE cluster-corrected p < 0.05)
- BMS: inverse RL vs. imitation RL in anatomical dmPFC ROI → anterior dmPFC exceedance probability > 0.95 for inverse RL
- dmPFC value signal correlated with social information integration (SI) index (R = 0.39, p < 0.01)

**Key regions:** VS, dStr, striatum, mPFC, dmPFC, TPJ, STS

**Regions, atlas parcels of the reported peaks (LLM generated):** dmPFC

### Peak coordinates (MNI)

| Region | x | y | z |
|---|---:|---:|---:|
| dmPFC (outcome prediction, agent-referential EV) | 0 | 40 | 40 |

## Study methodology, limitations and future directions

**Study design:** experiment (food-preference similarity of the observed agent (similar vs dissimilar demonstrator) in an observational slot-machine task)

**Field of study:** Neuroscience

**Method:** fMRI

**Population:** healthy adults (18–40)

**Sample size:** N = 43 (50 recruited, 7 excluded for head motion/technical issues; 23 male, 20 female; ages 18-40, mean 27.1 ± 4.9 years)

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Role of modeling:** mediator / correlate (Model-derived agent-referential expected-value signals correlated with dmPFC BOLD (similar and dissimilar conditions alike), and belief-update/entropy signals with TPJ/pSTS; dmPFC value encoding predicted behavioral success integrating the dissimilar agent's preferences.)

**Code / repository:** not reported

**Limitations (from the paper):**

- Not explicitly stated in a dedicated limitations section. The authors note: the approximate inverse RL is a reduced-form model because the complete Bayesian inverse RL is computationally intractable
- the paradigm involves artificial agents rather than real social partners
- the paper focuses narrowly on inverse RL and defers preference learning results to a subsequent manuscript
- only two social agents tested (one similar, one dissimilar).

**Future directions (from the paper):**

- Furthering an understanding of how the brain is capable of performing inverse RL may prove important in subsequent work aimed at identifying the nature of the dysfunction in certain psychiatric and neurological disorders involving deficits in social cognition such as in autism spectrum disorder.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: partly; target: none; context: none |
| Algorithmic | parametric; source |
| Neural | dedicated |

## Fields flagged low or medium confidence

- coordinates_peak: MEDIUM — only dmPFC peak (0, 40, 40) explicitly stated; other region coordinates approximated from figure slice labels; source data files referenced but not embedded
- model_params (n_params for inverse RL): LOW — exact count of free parameters not clearly stated; unclear how ε vectors were constrained
- model_params (mean fitted values): MEDIUM — not reported for any model
- wc_guidelines rule 3 (simulate): MEDIUM — confusion matrices generated but unclear if full parameter space simulation conducted before fitting
- wc_guidelines rule 6 (model recovery): MEDIUM — confusion matrix only for 2 main models in dissimilar condition

## Task figure

![Task figure](../task_figures/ac46ee22ccf716c5f.jpg)

Automatically extracted from the paper PDF: the largest image on the page carrying the Figure 1 caption. Occasionally this is the wrong panel.

---

Study ID `ac46ee22ccf716c5f_s1` · [Open this study on the review website](../index.html#paper/collette2017a)
