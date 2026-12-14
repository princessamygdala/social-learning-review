# Devaine & Daunizeau (2017)

**Learning about and from others' prudence, impatience or laziness: The computational bases of attitude alignment**

Devaine, M., & Daunizeau, J. (2017). Learning about and from others' prudence, impatience or laziness: The computational bases of attitude alignment. *PLoS Computational Biology*, *13*(3), e1005422.

2017 · peer-reviewed journal · [DOI: 10.1371/journal.pcbi.1005422](https://doi.org/10.1371/journal.pcbi.1005422) · [code/repository](http://mbb-team.github.io/VBA-toolbox/)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 3

Tags: code available, behavioral, Healthy adults, Psychology

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Two effects usually treated separately, projecting one's own attitudes onto others and drifting toward the attitudes one observes, emerge from a single model in which the observer infers another agent's hidden cost sensitivity and treats that inference as evidence about what is worth wanting. Attitude alignment is presented here as a byproduct of learning about someone rather than as a distinct conformity process.

**Research question (LLM generated):** Whether people align their attitudes with someone else's as a consequence of mentalizing about that person's hidden preferences.

**Study focus (LLM generated):** Attitude alignment; learning about and from others' cost-benefit arbitrage attitudes (prudence, impatience, laziness) through mentalizing; false-consensus bias; social influence bias

**Task description:** Participants made cost-benefit arbitrage choices (delay, effort, risk) in Decision phase 1, then predicted an artificial agent's choices in a Prediction phase while receiving feedback, and finally repeated their own choices in Decision phase 2. The artificial agent was calibrated to have the same, different, or noisy cost-susceptibility relative to the participant.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Other (artificial agent); observed binary choices in cost-benefit arbitrages (social) |
| Target (learns about) | Other's covert cost-susceptibility trait (social); own belief about "best" policy / own cost-susceptibility (self, non-social updated via social information) |
| f, model | Bayesian belief updating (generic) |
| θ, parameters | sigma_epsilon, sigma_G, Gamma_G, Omega_G, alpha_1^(s), β^(s) (Decision), β^(s) (Prediction), mu_0^(o,2), Sigma_0^(o,2) (paper states seven; see note) |
| θ, social parameter | lambda |
| Y, fit to | choice behavior |

## Computational level

**Players:** Single agent (participant); single social source (artificial agent impersonating a human); between-subject design with 3 subgroups (Same/Different/Noisy conditions counterbalanced across cost types)

**Agent constellation:** Dyadic-observation (Participant predicts the choices of a single artificial agent (impersonating a human) and receives feedback on prediction accuracy; the agent's cost-susceptibility is fixed/calibrated and does not respond to the participant, matching passive single-partner observation.)

**Topic (LLM generated):** Mentalizing and social inference; Affective, moral and prosocial learning; Preference learning; Self-other distinction

**Agent goal:**

- Prediction: Guessing, trial by trial, which of two options (small-payoff/small-cost vs high-payoff/high-cost) the Other would choose, with feedback after each guess.
- Inference: Inferring the Other's covert cost-susceptibility parameter (how strongly they devalue delay, effort or risk) and the noisiness of their choices from observed choices.
- Evaluation: Revising one's own belief about how delay, effort and risk should be weighed against reward, measured as the change in fitted cost-susceptibility between Decision phase 1 and Decision phase 2.

**Partner type:** artificial (The 'previous participant' whose choices were shown was a calibrated artificial agent with cost-susceptibility set Same as, Different from, or Noisy relative to the participant's own estimated value.)

**Setting:** lab

**Stimuli:** Binary choice alternatives differing in reward and cost (delay: monetary payoff now vs. later; effort: low vs. high grip force for payoff; risk: secure vs. risky lottery); text/numeric displays of options

### Main results and effect sizes

- False-consensus bias: Significant interaction between session stage and condition type (F(1,148) = 13.5, p = 2 x 10^-4); performance significantly better in Same than Different condition at beginning of Prediction phase (t(148) = 4.68, p = 10^-5) but not at end (t(148) = -0.6, p = 0.70).
- Influence bias: Significant interaction between initial cost-susceptibility and condition type (F(1,97) = 4.7, p = 0.03). Participants' cost-susceptibility drifted toward the observed agent's in the Different condition.
- False-consensus validation: Participants' prior mean on Other's cost-susceptibility significantly correlated with their own cost-susceptibility (delay: R^2 = 36.0%, t(49) = 5.3, p = 2 x 10^-6; effort: R^2 = 29.2%, t(49) = 4.5, p = 2 x 10^-5; risk: R^2 = 37.8%, t(49) = 5.5, p = 8 x 10^-7).
- Influence bias validation: Change in cost-susceptibility significantly correlated with prediction error (delay: R^2 = 10.1%, t(49) = 2.3, p = 0.01; effort: R^2 = 6.0%, t(49) = 1.8, p = 0.04; risk: R^2 = 26.9%, t(49) = 4.2, p = 5 x 10^-5).
- Multiple regression (orthogonalized): Other's estimated trait explained significant variance in updated cost-susceptibility (delay: R^2 = 46.9%; effort: R^2 = 22.6%; risk: R^2 = 71.6%).
- Bayesian model comparison: Model m4 (false-consensus + influence) most prevalent (EP = 99.6%, protected EP = 98.4%; frequency = 58.1% +/- 6.3%).
- Average influence bias IB-hat significant (t(48) = 4.4, p = 6 x 10^-5, R^2 = 29.3%).

**Effect sizes:**

- False-consensus ANOVA interaction: F(1,148) = 13.5
- Influence ANOVA interaction: F(1,97) = 4.7
- False-consensus R^2: delay 36.0%, effort 29.2%, risk 37.8%
- Influence R^2: delay 10.1%, effort 6.0%, risk 26.9%
- Multiple regression R^2: delay 46.9%, effort 22.6%, risk 71.6%
- Model m4 exceedance probability: EP = 99.6%, PEP = 98.4%
- Average IB-hat: R^2 = 29.3%

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (artificial agent impersonating a human) [social] |
| Source content | action/policy (binary choices in cost-benefit arbitrages) [social] |
| Target type | other (artificial agent) + self [social] |
| Target content | state (mental state; covert cost-susceptibility trait -- prudence/impatience/laziness) + state (own belief about "best" policy) [social] |

## Algorithmic level

**Winning model:** Bayesian model of attitude alignment (m4: false-consensus + influence biases). Integrates BPL (Bayesian Preference Learner) for mentalizing about Other's cost-susceptibility with a Bayesian belief update on "best" policy that yields both false-consensus (prior on Other derived from own trait) and influence (own trait updated after observing Other). Parameters: sigma_epsilon, sigma_G, Gamma_G, Omega_G, alpha^(s)_1, beta^(s) (Decision), beta^(s) (Prediction), mu^(o,2)_0, Sigma^(o,2)_0. 7 free parameters in full model.

**Family:** Bayesian belief updating (generic)

**Family, as the paper names it (from the paper):** Bayesian belief updating

**Class:** Bayesian mentalizing; preference learning; attitude alignment

**MB / MF / Bayesian:** Bayesian

**Learning algorithm class (LLM generated):** Bayesian or probabilistic inference

**Parameters** ([S] marks a social parameter):

- alpha (cost-susceptibility): controls delay/effort/risk sensitivity; estimated per participant per cost type. Mean fitted: delay 1.4 (SD 1.6) Dec1, 1.2 (1.6) Dec2; effort -0.8 (1.2) Dec1, -0.7 (1.3) Dec2; risk -2.5 (0.9) Dec1, -2.6 (0.9) Dec2 [log-transformed]
- beta (inverse temperature): controls stochasticity of choices. Mean fitted: delay 0.1 (0.8) Dec1, 0.1 (0.6) Dec2; effort 0.1 (1.3) Dec1, -0.2 (1.1) Dec2; risk -3.0 (0.8) Dec1, -3.2 Dec2 [log-transformed]
- sigma_epsilon: reinforcement noise variance [S -- shapes false-consensus magnitude]
- sigma_G: prior variance on "best" policy [S -- shapes false-consensus and influence]
- Gamma_G: population mean of innate prior on "best" policy
- Omega_G: inter-individual variance of innate prior [S -- shapes influence learning rate lambda]
- lambda (learning rate for influence): derived parameter, 0 <= lambda <= 1, function of sigma_epsilon, sigma_G, Omega_G [S]
- mu^(o)_0: prior mean on Other's trait (constrained by Eq. 9 in FC models) [S]
- Sigma^(o)_0: prior variance on Other's trait [S]

**Update rule (LLM generated):**

$$
p(\theta ^(o) | a_{1:t}) \propto  p(a_{1:t} | \theta ^(o)) p(\theta ^(o)) \propto  p(a_t | \theta ^(o)) p(\theta ^(o) | a_{1:t-1})
$$

**Social term (LLM generated):**

```text
False-consensus prior: μ_0^(o) = (σ_G·α^(s) + σ_ε·Γ_G)/(σ_G + σ_ε) (Eq. 9; prior mean on the Other's trait is an affine transformation of the agent's own attitude α^(s)); influence bias: α_2^(s) − α_1^(s) = λ(μ_t^(o) − μ_0^(o)) (Eq. 14) with λ = 1/(σ_ε/σ_G^2 · (Ω_G + σ_G σ_ε/(σ_G + σ_ε)) + 1), 0 ≤ λ ≤ 1 (Eq. 15); at the vague-prior limit α_2^(s) − α_1^(s) ≈ λ(μ_t^(o) − α_1^(s)) (Eq. 16)
```

**Social parameter(s):** sigma_epsilon, sigma_G, Omega_G [S]: jointly determine false-consensus bias magnitude and influence learning rate lambda. mu^(o)_0 [S]: prior on Other's cost-susceptibility (derived from own trait via false-consensus). lambda [S]: derived learning rate for attitude alignment.

**Social parameter, fitted value:** lambda

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| m1 (no false-consensus, no influence) | Bayesian belief updating | 9 (BPL prior free + no influence) | log-evidence (VB marginal likelihood) + RFX-BMS |
| m2 (false-consensus, no influence) | Bayesian belief updating | 7 | log-evidence + RFX-BMS |
| m3 (no false-consensus, influence) | Bayesian belief updating | 9 (BPL prior free + influence) | log-evidence + RFX-BMS |
| m4 (false-consensus + influence) | Bayesian belief updating | 7 | log-evidence + RFX-BMS |
| Random model (Prediction phase) | null/random | 1 | log-evidence + RFX-BMS |
| Fictitious Play (Prediction phase) | Bayesian frequency tracker | 1 | log-evidence + RFX-BMS |
| Self Preference (Prediction phase) | projection | 0 | log-evidence + RFX-BMS |
| Linear BPL (Prediction phase) | Bayesian belief updating (linear utility) | 2 | log-evidence + RFX-BMS |
| Linear utility (Decision phase) | linear utility | 2 | log-evidence + RFX-BMS |
| Nonlinear utility (Decision phase, winning) | hyperbolic/exponential/effort-discount utility | 2 | log-evidence + RFX-BMS |

**Comparison metric:** Variational Bayes marginal likelihood (log-evidence); random-effects Bayesian model selection (RFX-BMS) with exceedance probability (EP) and protected exceedance probability (PEP)

**Fitting method:** individual-level-fit (variational Laplace approximation via VBA toolbox)

**Fitted data:** choice behavior

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | Yes |
| 3. Simulate, simulate, simulate | Yes |
| 4. Fit the parameters | Yes |
| 5. Check parameter recovery | No |
| 6. Check model recovery | No |
| 7. Fit real data and compare models | Yes |
| 8. Validate the winning model | Partial |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | Yes |

## Implementation level

**fMRI model type:** none

**Analysis type:** N/A

**Contrasts:**

- N/A (behavioral study)

**Key regions:** N/A (behavioral study)

### Peak coordinates (MNI)

N/A (no neuroimaging)

## Study methodology, limitations and future directions

**Study design:** experiment (Prediction phase observation of calibrated artificial agents with attitudes set to Same/Different/Noisy relative to the participant; Decision1 vs Decision2 before/after design; cost type (delay/effort/risk) counterbalanced across subgroups)

**Field of study:** Psychology

**Method:** behavioral

**Population:** healthy adults (M=25.0)

**Sample size:** N = 56 (36 females; mean age = 25.0 +/- 4.5 years); 3 excluded from effort tasks (technical issues); 2 more excluded for always choosing same option in effort. Between-subject design: 3 subgroups (~18-19 per group) for Same/Different/Noisy condition assignment.

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Role of modeling:** target (The manipulated agent-vs-participant attitude difference was designed to drive attitude alignment: the change in the participant's own cost-susceptibility alpha (Decision2 - Decision1) scaled with the estimated other's trait, and alignment/influence decreased as the agent's attitude diverged more from the participant's.)

**Code / repository:** [http://mbb-team.github.io/VBA-toolbox/](http://mbb-team.github.io/VBA-toolbox/)

**Limitations (from the paper):**

- Between-subject design may confound inter-individual differences with condition comparisons
- pilot-study-based median split resulted in statistical imbalance
- inverted U-shaped FCB-IB relationship evidence not definitive (quadratic effect only significant after controlling for age/gender)
- effect sizes for influence bias weaker than false-consensus bias
- no explicit comparison with alternative explanations that would make qualitatively similar predictions
- model cannot distinguish conscious/explicit from unconscious/implicit aspects of mentalizing
- model specifies neither when attitude alignment occurs nor how long it lasts
- linear vs. nonlinear utility functions for effort inconclusive at group level

**Future directions (from the paper):**

- Although further work is clearly needed to establish this effect and explore its practical relevance, this result is undoubtedly unprecedented.
- Although we found evidence for an inverted U-shaped relationship between false-consensus and influence biases, we acknowledge that this evidence is not definitive
- clearly, further work is needed here to firmly establish this effect.
- Addressing when attitude alignment occurs would require comparing model variants in which attitude alignment occurs either while people are mentalizing about others, or when they are about to perform cost-benefit arbitrages.
- To support the claim that attitude alignment has adaptive fitness, one would need to show, using Evolutionary Game Theory, that phenotypes exhibiting attitude alignment eventually persist irrespective of the adaptive fitness of any particular attitude.
- The non-trivial issue of predicting the transient dynamics of social group interactions that result from the intrinsic properties of attitude alignment is an unresolved question that may require the development of novel experimental and theoretical tools.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: social; context: none |
| Algorithmic | structural; source+target |
| Neural | no imaging |

## Fields flagged low or medium confidence

- eligibility_flag (MEDIUM): artificial agents used as social partners, though participants believed they were human
- effect_size (HIGH): multiple effect sizes reported directly in text
- model_params (MEDIUM): group-level means reported for cost-benefit models only; full model (m4) parameter means not separately reported for the holistic model's meta-parameters (sigma_epsilon, sigma_G, Gamma_G, Omega_G)

---

Study ID `a026a5057e5c402fa_s1` · [Open this study on the review website](../index.html#paper/devaine2017a)
