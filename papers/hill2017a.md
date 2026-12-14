# Hill et al. (2017)

**A causal account of the brain network computations underlying strategic social behavior**

Hill, C. A., Suzuki, S., Polania, R., Moisa, M., O'Doherty, J. P., & Ruff, C. C. (2017). A causal account of the brain network computations underlying strategic social behavior. *Nature Neuroscience*, *20*(8), 1142–1149. https://doi.org/10.1038/nn.4602

2017 · peer-reviewed journal · [DOI: 10.1038/nn.4602](https://doi.org/10.1038/nn.4602)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 2

Tags: fMRI / stimulation · neural, Clinical or lesion, Neuroscience

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Behavior in a competitive game was best described by a model in which players anticipate their own influence on the opponent, and this component was the specific thing disrupted by inhibitory stimulation of right temporoparietal junction, which left simple learning from the opponent's past actions and choice consistency intact. Suppressing the region reduced both the neural representation of the influence update and its coupling with medial prefrontal value regions, which supports a division of labor in which temporoparietal cortex computes what the opponent believes about oneself and passes it to valuation.

**Research question (LLM generated):** Whether the right temporoparietal junction is causally necessary for learning how one's own actions shape an opponent's future behavior.

**Study focus (LLM generated):** Mentalizing learning / strategic social learning — how agents learn to anticipate the influence of their own actions on an opponent's future behavior during competitive interaction (second-order belief updating).

**Task description:** In the inspection game (a 2x2 competitive game with asymmetric payoffs), the scanned participant played as Employee (choosing Work or Shirk) against a live human Employer over 160 trials, with outcomes determined jointly by both players' simultaneous choices. Before scanning, participants received inhibitory cTBS over either rTPJ or a vertex control site.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Other (opponent's choice history) + self (own choice history); opponent's actions and own actions jointly inform belief updating |
| Target (learns about) | Other (opponent); opponent's beliefs about the agent's own strategy (second-order beliefs) |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | η (first-order learning rate), κ (influence / second-order belief weight), β (inverse temperature) |
| θ, social parameter | κ |
| Y, fit to | Choice behavior (binary: Work/Shirk) |

## Computational level

**Players:** Single agent (scanned participant as Employee), dyadic (anonymous human Employer opponent in adjacent room)

**Agent constellation:** Dyadic-interactive (Two-player inspection game (a 2x2 competitive game with simultaneous moves and asymmetric payoffs) played by the scanned participant (as Employee) against a live, anonymous human opponent (Employer) seated in an adjacent room, across 160 trials; both players' simultaneous choices jointly determine the outcome each trial.)

**Topic (LLM generated):** Mentalizing and social inference; Social exchange; Modulators and contexts of learning; Strategic and recursive reasoning; Belief and knowledge inference; Competition; Brain stimulation

**Agent goal:**

- Prediction: Predicting whether the Employer will Inspect or Not Inspect on the coming trial, since the Employee earns 50 points only by correctly anticipating that choice.
- Inference: Inferring the opponent's beliefs about one's own strategy (second-order beliefs), i.e., anticipating how one's own past Work/Shirk choices have shifted the opponent's expectations.
- Action / policy: Choosing Work or Shirk on each of 160 trials, with switching versus repeating one's previous choice serving as the model-free behavioral index of strategic sophistication.
- Simulation / planning: Simulating the downstream effect of the action currently under consideration on the opponent's next choice, which is the 'influence update' expressed at outcome and weighted by kappa.

**Partner type:** human (A live, anonymous human opponent in an adjacent room playing the Employer role for real stakes; 60 unscanned employers faced the 60 scanned employees.)

**Setting:** lab

**Stimuli:** Abstract pictograms representing choice options (Work/Shirk), monetary point outcomes (0–100 points), binary feedback

### Main results and effect sizes

- Main Results:
- Influence model provided best fit to data vs. mixed equilibrium, RL, and fictitious play (DIC comparison; best in both cTBS groups)
- Influence parameter κ positively related to total payoff (t₅₄ = 2.38; unstandardized β not reported)
- rTPJ-cTBS reduced switch frequency vs. vertex-cTBS (t₅₆ = −2.04)
- rTPJ-cTBS increased predictability from past choice (t₅₆ = −2.03)
- rTPJ-cTBS reduced population-level κ (P_MCMC = 0.003)
- No significant cTBS effect on η (P_MCMC = 0.65) or β (P_MCMC = 0.12)
- Influence-update signal replicated in bilateral pSTS (R pSTS: MNI 54, −64, 4; t₅₆ = 6.36; L pSTS: MNI −48, −70, 10; t₅₆ = 5.12)
- rTPJ-cTBS reduced influence-update BOLD in rTPJ (MNI 39, −46, 28; t₅₅ = 3.65)
- rTPJ-cTBS reduced rTPJ–dmPFC connectivity at feedback (MNI −9, 41, 40; Ke = 332, nonparametric P_FWE = 0.03)
- rTPJ-cTBS reduced influence-update-related rTPJ–vmPFC connectivity (MNI 9, 26, −14; t₅₅ = 3.95)
- rTPJ–vmPFC connectivity disruption associated with reduced κ (t₅₁ = 2.84; interaction: t₅₁ = 2.34)
- κ strongly associated with logit past-choice predictability (t₅₄ = 7.39) and switch frequency (t₅₄ = 5.4)

**Effect sizes:**

- Main Results:
- Influence model provided best fit to data vs. mixed equilibrium, RL, and fictitious play (DIC comparison; best in both cTBS groups)
- Influence parameter κ positively related to total payoff (t₅₄ = 2.38; unstandardized β not reported)
- rTPJ-cTBS reduced switch frequency vs. vertex-cTBS (t₅₆ = −2.04)
- rTPJ-cTBS increased predictability from past choice (t₅₆ = −2.03)
- rTPJ-cTBS reduced population-level κ (P_MCMC = 0.003)
- No significant cTBS effect on η (P_MCMC = 0.65) or β (P_MCMC = 0.12)
- Influence-update signal replicated in bilateral pSTS (R pSTS: MNI 54, −64, 4; t₅₆ = 6.36; L pSTS: MNI −48, −70, 10; t₅₆ = 5.12)
- rTPJ-cTBS reduced influence-update BOLD in rTPJ (MNI 39, −46, 28; t₅₅ = 3.65)
- rTPJ-cTBS reduced rTPJ–dmPFC connectivity at feedback (MNI −9, 41, 40; Ke = 332, nonparametric P_FWE = 0.03)
- rTPJ-cTBS reduced influence-update-related rTPJ–vmPFC connectivity (MNI 9, 26, −14; t₅₅ = 3.95)
- rTPJ–vmPFC connectivity disruption associated with reduced κ (t₅₁ = 2.84; interaction: t₅₁ = 2.34)
- κ strongly associated with logit past-choice predictability (t₅₄ = 7.39) and switch frequency (t₅₄ = 5.4)

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (anonymous opponent/employer) [social] |
| Source content | action/policy (opponent's choice history) [social] |
| Target type | other (opponent/employer) [social] |
| Target content | state (mental state; opponent's beliefs about the agent's strategy — second-order beliefs) [social] |

## Algorithmic level

**Winning model:** Influence model (fictitious play + second-order belief update; η first-order learning rate, κ influence/second-order belief weight, β inverse temperature)Formula: p^{NotInspect}_{t+1} = p^{NotInspect}_t + η(P_t − p^{NotInspect}_t) + κ(Q_t − q^{Work}_t)  where q^{Work}_t is the second-order belief (opponent's inferred probability the employee will Work), updated via the opponent's fictitious play model.

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Fictitious play with second-order belief updating (influence model; based on Hampton et al., 2008)

**Class:** Prediction error learning / mentalizing-based belief updating

**MB / MF / Bayesian:** MB

**Learning algorithm class (LLM generated):** model-based RL

**Parameters** ([S] marks a social parameter):

- η: first-order learning rate (tracks opponent's action history); population-level posterior mean not explicitly reported numerically
- κ [S]: influence parameter / second-order belief weight (weight given to how own actions influence opponent's beliefs); rTPJ-cTBS < vertex-cTBS (P_MCMC = 0.003); mean fitted value not reported numerically
- β: inverse temperature (softmax); population-level posterior mean not explicitly reported numerically  (Confidence: HIGH for parameter identification; MEDIUM for mean values — posterior distributions shown in figures but exact numerical means not provided in text)

**Update rule (LLM generated):**

$$
p^{Not Inspect}_{t+1} = p^{Not Inspect}_t + \eta (P_t - p^{Not Inspect}_t) + \kappa (Q_t - q^{Work}_t)
$$

**Social term (LLM generated):**

```text
κ(Q_t − q^{Work}_t), with second-order belief q^{Work}_t = 1/5 − (1/(5β)) log((1 − p^{Not Inspect}_t) / p^{Not Inspect}_t) (Eq. 11) and κ ≈ −η 5β p^{Not Inspect}(1 − p^{Not Inspect}) (Eq. 10; κ = weight given to second-order beliefs about how one's own action shifts the opponent's inferred belief); if κ = 0 the model reduces to fictitious play
```

**Social parameter(s):** κ [S] — the influence parameter capturing the weight given to second-order beliefs about how the agent's own actions influence the opponent's future behavior.

**Social parameter, fitted value:** κ

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| Mixed Nash Equilibrium (ME) | Random responding / game-theoretic equilibrium | 1 | DIC |
| Reinforcement Learning (RF) | Rescorla-Wagner | 2 | DIC |
| Fictitious Play (FICT) | Fictitious play | 2 | DIC |
| Influence Model (INF) | Fictitious play + second-order beliefs | 3 | DIC |

**Comparison metric:** DIC (Deviance Information Criterion — generalization of BIC for hierarchical Bayesian models)

**Fitting method:** Individual-level fit within hierarchical Bayesian framework (MCMC estimation with population-level priors; beta-distributed individual parameters with group-level hyperparameters)

**Fitted data:** Choice behavior (binary: Work/Shirk)

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | Yes |
| 3. Simulate, simulate, simulate | No |
| 4. Fit the parameters | Yes |
| 5. Check parameter recovery | No |
| 6. Check model recovery | No |
| 7. Fit real data and compare models | Yes |
| 8. Validate the winning model | Partial |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | Yes |

## Implementation level

**fMRI model type:** Model-based fMRI (parametric regressors: expected value of chosen option at decision onset; reward, first-order PE, and influence update at feedback onset) + PPI (psychophysiological interaction analysis for connectivity)

**Analysis type:** Both (ROI analyses based on a priori coordinates from Hampton et al. 2008 + exploratory whole-brain analyses with nonparametric cluster-level FWE correction)

**Contrasts:**

- Influence update signal > baseline (bilateral pSTS/TPJ)
- Influence update: vertex-cTBS > rTPJ-cTBS (rTPJ)
- PPI: rTPJ–dmPFC connectivity at feedback, vertex-cTBS > rTPJ-cTBS
- PPI: rTPJ–vmPFC influence-update-modulated connectivity, vertex-cTBS > rTPJ-cTBS
- Chosen value signal in vmPFC (vertex-cTBS group)
- Influence model reliance × influence update in dmPFC

**Key regions:** vmPFC, mPFC, dmPFC, TPJ, STS

**Regions, atlas parcels of the reported peaks (LLM generated):** STS, TPJ, dlPFC, dmPFC, vmPFC, PCC/precuneus

### Peak coordinates (MNI)

| Region | x | y | z |
|---|---:|---:|---:|
| R pSTS (influence update, combined) | 54 | −64 | 4 |
| L pSTS (influence update, combined) | −48 | −70 | 10 |
| R pSTS/TPJ (influence update, vertex-cTBS) | 45 | −46 | 28 |
| R dlPFC (influence update, vertex-cTBS) | 51 | 23 | 37 |
| L dlPFC (influence update, vertex-cTBS) | −39 | 23 | 49 |
| L pSTS/TPJ (influence update, vertex-cTBS) | −33 | −46 | 46 |
| rTPJ (cTBS reduction of influence update) | 39 | −46 | 28 |
| rTPJ stimulation site (surface) | 61 | −52 | 35 |
| dmPFC (influence model reliance × influence update) | −3 | 44 | 22 |
| dmPFC (PPI, cTBS-induced connectivity reduction) | −9 | 41 | 40 |
| vmPFC (value signal, vertex-cTBS) | 9 | 29 | −11 |
| vmPFC (PPI, influence-update connectivity) | 9 | 26 | −14 |
| R Post.Occi/STS/TPJ (influence update, combined) | 33 | −88 | −2 |
| Precuneus (influence update, combined) | 6 | −58 | 49 |
| L Post.Occi (influence update, combined) | −24 | −68 | −8 |
| L STS/TPJ (influence update, combined) | −48 | −70 | 10 |
| R dlPFC (influence update, combined) | 48 | 17 | 46 |
| L dlPFC (influence update, combined) | −36 | 26 | 49 |

## Study methodology, limitations and future directions

**Study design:** experiment (inhibitory cTBS over rTPJ vs vertex control site (between-groups), during an inspection game)

**Intervention:** inhibitory continuous theta-burst TMS (cTBS) to rTPJ

**Field of study:** Neuroscience

**Method:** fMRI + TMS (cTBS)

**Population:** healthy adults (18–25)

**Sample size:** N = 120 total (60 scanned Employees: 30 rTPJ-cTBS, 30 vertex-cTBS; 60 unscanned Employers); ages 18–25; 60 females. After exclusions: N = 58 for fMRI (1 lost data, 1 anxious in rTPJ-cTBS; 1 anxious in vertex-cTBS).

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Role of modeling:** target (rTPJ-cTBS (vs vertex) selectively reduced the influence parameter kappa, the weighting of second-order beliefs, and reduced kappa-related rTPJ-vmPFC connectivity, whereas eta was unaffected.)

**Code / repository:** not reported

**Limitations (from the paper):**

- Between-subjects design makes it difficult to account for pre-existing group differences
- directionality of rTPJ–dmPFC communication cannot be inferred from PPI alone
- correlations between model-derived parameters and BOLD signals do not imply causal mapping
- different competing models rarely directly tested against each other or assessed for stability by direct replications
- PPI cannot determine direction of information flow between regions.

**Future directions (from the paper):**

- The present findings suggest that the computational model employed here may be used to characterize putative abnormalities in neural coding associated with autism spectrum disorder and to ultimately contribute to advances in classification and treatment of this disorder.
- Different competing models are rarely directly tested against each other or assessed for stability by direct replications, and the interdependency between the different computational components coded in distinct functional areas cannot be assessed in the absence of a causal intervention.
- Combining both methods allows study of how localized perturbations spread through networks and alter neural representations in remote areas, providing a new perspective on how different model-proposed computations are neurally integrated to ultimately drive choice.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: social; context: social |
| Algorithmic | structural; source+target |
| Neural | dedicated |

## Fields flagged low or medium confidence

- model_params mean fitted values: MEDIUM — posterior distributions shown in figures but exact numerical means not reported in text
- effect_size for κ–payoff relationship: MEDIUM — t-value reported but no standardized effect size (d, r, β)

## Task figure

![Task figure](../task_figures/a738ffd23b825d7eb.jpg)

Automatically extracted from the paper PDF: the largest image on the page carrying the Figure 1 caption. Occasionally this is the wrong panel.

---

Study ID `a738ffd23b825d7eb_s1` · [Open this study on the review website](../index.html#paper/hill2017a)
