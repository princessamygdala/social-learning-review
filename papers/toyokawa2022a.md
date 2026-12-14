# Toyokawa & Gaissmaier (2022)

**Conformist social learning leads to self-organised prevention against adverse bias in risky decision making**

Toyokawa, W., & Gaissmaier, W. (2022). Conformist social learning leads to self-organised prevention against adverse bias in risky decision making. *eLife*, *11*, e75308. https://doi.org/10.7554/eLife.75308

2022 · peer-reviewed journal (elife) · [DOI: 10.7554/eLife.75308](https://doi.org/10.7554/eLife.75308) · [code/repository](https://github.com/WataruToyokawa/ToyokawaGaissmaier2021)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: none

Tags: Wilson–Collins validated (simulation, parameter and model recovery, posterior predictive checks), code available, online, Healthy adults, Psychology

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Learning from one's own experience tends to lock people out of a risky option after early bad luck, and frequency-based copying partly counteracted this because the few individuals still sampling the risky option drew others back to it. The rescue was incomplete at the copying rates people actually showed, so conformity can be adaptive without being sufficient, and it is the interaction between individual learning bias and copying that determines the outcome.

**Research question (LLM generated):** Whether copying what most others are doing can protect a group from the excessive risk aversion that individual trial-and-error learning tends to produce.

**Study focus (LLM generated):** Social influence learning / conformist social learning in risky decision making. How frequency-based copying (conformist social learning) rescues groups from suboptimal risk aversion emerging through individual trial-and-error learning (the "hot stove effect").

**Task description:** Participants performed a multi-armed bandit task (2-arm or 4-arm variants) where one option provided constant (safe) payoffs and the other(s) provided stochastic (risky) payoffs. In the group condition, participants could observe how many others chose each option on the previous trial (frequency information only, not payoffs). Four task variants were used across conditions (1-risky-1-safe positive RP, 1-risky-3-safe positive RP, 2-risky-2-safe positive RP, 1-risky-1-safe negative RP). 70 trials per task.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | α (learning rate), β (inverse temperature), σ (copying weight), θ (conformity exponent) |
| θ, social parameter | σ |
| Y, fit to | Choice behavior |

## Computational level

**Players:** Multi-agent (groups of 2–8), symmetric; also single agent (individual condition for comparison). Specifically: group condition N=400 across groups of 2–8; individual condition N=185.

**Agent constellation:** Group (Group condition (groups of 2-8) allowed participants to observe frequency of others' choices simultaneously (no explicit network/graph, no fixed sequential chain); an individual (asocial) condition was also run for comparison within the same study but the social learning manipulation of interest is the simultaneous-group structure.)

**Topic (LLM generated):** Norms, conformity and collective influence; Learning strategies, modalities and selection; Modulators and contexts of learning; Uncertainty and change; Conformity and majority influence; Social transmission and cascades; Copy strategies; Individual versus social learning trade-off; Exploration and exploitation; Uncertainty and change

**Agent goal:**

- Prediction: Predicting the payoff of the safe versus the risky bandit arm(s) from one's own accumulated action-reward experience.
- Evaluation: Updating the estimated value of each alternative (Q-values) and combining that value with the observed choice frequencies of the group to weight each option.
- Action / policy: Choosing on each trial whether to exploit the apparently better arm, explore, or copy the alternative most others picked on the previous trial.

**Partner type:** human (Real Prolific participants playing synchronized trials together in groups of 2-8 assembled from a waiting lobby; group members were only visible as choice-frequency counts, never as identified individuals. The individual condition had no counterpart.)

**Setting:** online

**Stimuli:** Abstract choice options (colored buttons/slots), monetary point outcomes (skewed Bernoulli payoff distributions).

### Main results and effect sizes

- Main Results:
- Bayesian model comparison: Decision-biasing social learning model preferred over asocial RL and value-shaping model (exceedance probability reported via BMS; exact exceedance probability values shown in Figure 6—figure supplement 2 but not numerically reported in text)
- Copying weight σ positively predicted risk taking in group condition across all four tasks (GLMM: β = 1.4 [95% CI: 0.5, 2.3] for 1-risky-1-safe positive RP; β = 1.9 [0.8, 3.0] for 1-risky-3-safe; β = 2.2 [0.4, 4.0] for 2-risky-2-safe; β = 3.8 [2.2, 5.3] for negative RP)
- Susceptibility to hot stove effect α(β+1) negatively predicted risk taking in positive RP tasks (GLMM: β = −0.9 [−1.3, −0.4] for 1-risky-1-safe; β = −1.0 [−1.5, −0.5] for 1-risky-3-safe; β = −0.9 [−1.3, −0.6] for 2-risky-2-safe)
- Group × α(β+1) interaction: positive in positive RP tasks (β = 0.6 [0.0, 1.1] for 1-risky-1-safe; β = 0.4 [0.0, 0.9] for 1-risky-3-safe), negative in negative RP task (β = −1.1 [−1.9, −0.3])
- Conformity exponent θ: mean posterior > 1 for all four tasks (range 1.4–1.8), confirming conformist copying
- Copying weight σ was modest (mean 4%–18% across tasks), insufficient for complete "collective rescue" but consistent with partial mitigation of risk aversion

**Effect sizes:**

- MEDIUM — only GLMM β coefficients with Bayesian CIs reported; no standardized effect sizes (Cohen's d, r², η²)

### Source and target

| Role | Coded value |
|---|---|
| Source type | group (other participants' choices) [social] |
| Source content | action/policy (frequency distribution of others' choices) [social] |
| Target type | world (option values / reward contingencies) [non-social] |
| Target content | outcome (expected payoff of each option) [non-social] |

## Algorithmic level

**Winning model:** Decision-biasing conformist social RL: P_{i, t} = (1 − σ) × softmax(β, Q) + σ × conformist_frequency(θ, N), with Rescorla-Wagner Q-value updating (2 individual params: α, β; 2 social params: σ [S], θ [S])

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Rescorla-Wagner

**Class:** Prediction error learning (with conformist social influence on action selection)

**MB / MF / Bayesian:** MF

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- α: learning rate, mean 0.10–0.48 across tasks (individual/group conditions)
- β: inverse temperature, mean 1.5–4.5 across tasks
- σ [S]: copying weight (social influence weight), mean 0.08–0.12 across tasks
- θ [S]: conformity exponent, mean 1.4–1.8 across tasks

**Update rule (LLM generated):**

```text
Q_{i, t+1} ← (1 − α) Q_{i, t} + α π_{i, t} [Materials and methods, 'The baseline asocial learning model and the hot stove effect'; π_{i, t} = realised payoff, Q value of the unchosen alternative unchanged, Q_{r,1} = Q_{s,1} = 0]; P_{i, t} = (1 − σ) exp(βQ_{i, t}) / (exp(βQ_{r, t}) + exp(βQ_{s, t})) + σ (N_{i, t−1} + 0.1)^θ / ((N_{r, t−1} + 0.1)^θ + (N_{s, t−1} + 0.1)^θ) [Eq. 1, 'Collective learning and social influences']
```

**Social term (LLM generated):**

```text
σ (N_{i, t−1} + 0.1)^θ / ((N_{r, t−1} + 0.1)^θ + (N_{s, t−1} + 0.1)^θ) in Eq. 1 [Materials and methods]: σ = copying weight, θ = conformity exponent, N_{i, t−1} = number of individuals who chose alternative i at t−1
```

**Social parameter(s):** σ (copying weight) — weight given to social frequency information vs. individual RL; θ (conformity exponent) — degree of nonlinear conformist bias toward majority choice

**Social parameter, fitted value:** σ = 2

**Comparison metric:** MEDIUM — BMS exceedance probabilities shown in figure supplement but not numerically stated in text

**Fitting method:** Individual-level fit via hierarchical Bayesian method (HBM) using Hamiltonian Monte Carlo (CmdStan 2.25.0); 6+ parallel chains; Gelman-Rubin Rhat < 1.01; effective samples > 500.

**Fitted data:** Choice behavior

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
| 8. Validate the winning model | Yes |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | Yes |

## Study methodology, limitations and future directions

**Study design:** experiment (social condition (individual vs group of 2-8) and task risk premium (positive vs negative RP) in a multi-armed bandit)

**Field of study:** Psychology

**Method:** Behavioral (online)

**Population:** healthy adults

**Sample size:** N = 585 (after exclusions; 619 recruited). Group condition: n = 400 (123 for 1-risky-1-safe +RP, 97 for 1-risky-3-safe, 87 for 2-risky-2-safe, 93 for negative RP). Individual condition: n = 185 (45, 51, 64, 25 for respective tasks). Mean age = 35.2 (18–74). 294 women, 277 men, 1 other, 47 unspecified.

**Publication type:** peer-reviewed journal (elife)

**Preregistered:** LOW — not mentioned; assumed "Not reported"

**Role of modeling:** mediator / correlate (In the group condition participants relied on conformist social learning (sigma>0, theta>1); higher fitted copying weight sigma was associated with more optimal risk-taking (GLMM group x sigma effect), i.e., social-learning parameters mediated the group-condition 'collective behavioral rescue' effect.)

**Code / repository:** [https://github.com/WataruToyokawa/ToyokawaGaissmaier2021](https://github.com/WataruToyokawa/ToyokawaGaissmaier2021)

**Limitations (from the paper):**

- Weak reliance on social learning (σ < 20%) prevented strong positive feedback and full collective rescue in the experiment
- "the weak average reliance on social learning hindered the strong collective rescue effect"
- Low learning rates (α ≤ 0.2) in most participants meant low susceptibility to the hot stove effect, limiting the potential benefit of collective rescue
- Stationary environment may have reduced reliance on social learning
- future work should use "restless" bandit tasks to elicit higher learning rates and heavier reliance on social learning
- No normative motivation for conformity in the experimental design
- Social information limited to frequency cues
- real-world settings may involve richer information (payoffs, communication)
- Group sizes could not be precisely controlled due to online waiting lobby design

**Future directions (from the paper):**

- Future research should consider more strategic use of social information, and will look at the conditions that elicit heavier reliance on the conformist social learning in humans, such as normative pressures, volatility in the environment, time pressure, or an increasing number of behavioral options.
- We would suggest that future studies use a temporally unstable ('restless') bandit task to elicit both a higher learning rate and a heavier reliance on social learning, so as to investigate the possibilities of a stronger effect.
- Future research should explore the potential impact of active sharing of richer information, such as others' payoffs or communicated beliefs, on collective learning situations.
- Future research should determine to what extent the collective behavioral rescue actually impacts animal decision making in wider contexts, and whether it influences the evolution of social learning, information sharing, and the formation of group living.
- Studies of the effect of bias on individual decision-making in other circumstances are needed, for example whether the same finding would hold in the context of social media, which allows individuals to share unprecedented amounts of sometimes incorrect information.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: not coded; context: social |
| Algorithmic | parametric; source+target |
| Neural | no imaging |

## Task figure

![Task figure](../task_figures/a2c8888de29cb7729.jpg)

Automatically extracted from the paper PDF: the largest image on the page carrying the Figure 1 caption. Occasionally this is the wrong panel.

---

Study ID `a2c8888de29cb7729_s1` · [Open this study on the review website](../index.html#paper/toyokawa2022a)
