# Zhang et al. (2024)

**Modulating the activity of right temporoparietal junction increased belief-based learning in an economic game**

Zhang, H., Dong, Z., Xiong, G., & Wu, S. (2024). Modulating the activity of right temporoparietal junction increased belief-based learning in an economic game. *Journal of Neuroscience, Psychology, and Economics*, *17*(1), 19–29. https://doi.org/10.1037/npe0000186

2024 · peer-reviewed journal · [DOI: 10.1037/npe0000186](https://doi.org/10.1037/npe0000186)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 4

Tags: stimulation, Healthy adults, Neuroscience

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Stimulating this region increased the weight given to beliefs about what the opponent would do in strategic play while reducing sensitivity in a matched nonstrategic condition, supporting a specific role in belief-based rather than experience-based learning. The winning model combined both forms of learning, so they are better treated as components whose weighting can be shifted than as separate systems.

**Research question (LLM generated):** Whether the right temporoparietal junction is causally involved in learning about an opponent's strategy as distinct from learning from one's own payoffs.

**Study focus (LLM generated):** Belief-based learning in competitive economic games; causal role of rTPJ in learning about opponents' strategies via mentalizing.

**Task description:** In a patent race game, two competing players (strong and weak) are randomly matched each round and choose how much of their endowment to invest to win a prize; the player who invests more wins. Participants completed 160 rounds alternating between a strategic condition (human opponents) and a nonstrategic condition (computer-generated hurdle) while receiving anodal or sham tDCS over the rTPJ.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Other (opponent); opponent's observed investment decision in a competitive game. |
| Target (learns about) | Other (opponent); opponent's expected strategy/action policy (beliefs about what opponent will do). |
| f, model | experience-weighted attraction |
| θ, parameters | ρ (depreciation of experience weight), φ (decay of attractions), δ (belief-learning weight), λ (softmax sensitivity) |
| θ, social parameter | δ |
| Y, fit to | Choice behavior (investment decisions / stay-switch behavior). |

## Computational level

**Players:** Single agent (participant), dyadic (randomly matched opponent from pool per round); between-subjects: anodal tDCS (n=36) vs. sham (n=35).

**Agent constellation:** Dyadic-interactive (Two competing players (strong/weak) are matched each round from a pool and both invest/act, a live back-and-forth economic-game exchange each round, matching the Dyadic-interactive definition even though the specific co-player rotates round to round.)

**Topic (LLM generated):** Social exchange; Mentalizing and social inference; Learning strategies, modalities and selection; Modulators and contexts of learning; Competition; Belief and knowledge inference; Strategic and recursive reasoning; Strategy arbitration and selection; Brain stimulation

**Agent goal:**

- Prediction: Predicting how much the matched opponent (strong or weak type) will invest from their endowment in the coming round.
- Inference: Forming and updating beliefs about the opponent's strategy, indexed by the EWA delta parameter and by sensitivity to the distance between one's own action and the optimal action given the opponent's actual decision.
- Action / policy: Choosing how many integer units of the endowment to invest each round in order to outbid the opponent and win the prize.

**Partner type:** mixed (In the strategic condition participants were randomly rematched each round with another human player drawn from a large pool; in the matched nonstrategic condition the opponent was replaced by a computer-generated hurdle following the same empirical frequency of decisions.)

**Setting:** lab

**Stimuli:** Numerical investment decisions (0–5 or 0–4 units), monetary outcomes (prize of 10 units), game interface displaying endowments/prize.

**Keywords:** social learning, belief-based learning, social decision making, right temporoparietal junction, transcranial direct current stimulation

### Main results and effect sizes

- Main Results:
- tDCS x Condition x Distance three-way interaction on stay/switch decisions was significant (β = 0.240, z = 4.485, p < .001, 95% CI [0.134, 0.346])
- Anodal tDCS over rTPJ increased sensitivity to distance from optimal action in strategic condition (simple effects: tDCS × Distance F-ratio = 4.256, p = .039)
- Anodal tDCS over rTPJ decreased sensitivity to distance in nonstrategic condition (simple effects: tDCS × Distance F-ratio = 18.252, p < .001)
- tDCS increased depreciation of pregame prior beliefs (ρ parameter): anodal M = 0.904 vs. sham M = 0.710 (t-test p = .017; K-S test p = .021)
- EWA model fit better than RL and belief-based models: AIC_EWA = 176.54 ± 6.94 vs. AIC_RL = 192.15 ± 6.85 vs. AIC_BB = 189.27 ± 7.14 (F(2,136) = 29.76, p < .001)

**Effect sizes:**

- Three-way interaction tDCS × Condition × Distance: β = 0.240, 95% CI [0.134, 0.346]
- tDCS × Distance in strategic condition: F = 4.256
- tDCS × Distance in nonstrategic condition: F = 18.252
- ρ parameter difference: t-test p = .017 (no Cohen's d reported)

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (competing opponent, randomly matched from pool) [social] |
| Source content | action/policy (opponent's investment decision) [social] |
| Target type | other (opponent) [social] |
| Target content | action/policy (opponent's expected strategy/beliefs about opponent's future actions) [social] |

## Algorithmic level

**Winning model:** EWA (Experience-Weighted Attraction): hybrid RL + belief learning (4 free params: ρ, ϕ, δ, λ)

**Family:** experience-weighted attraction

**Family, as the paper names it (from the paper):** EWA

**Class:** Prediction error learning / belief updating hybrid

**MB / MF / Bayesian:** MF

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- ρ: Depreciation of the strength of pregame prior beliefs. Larger values = greater depreciation. Anodal: M = 0.904 (SE = 0.036); Sham: M = 0.710 (SE = 0.069). [S] — modulated by rTPJ stimulation, related to belief updating about opponents.
- ϕ: Weight placed on most recent experience. Smaller values = more weight on freshest experience. Anodal: M = 0.783 (SE = 0.046); Sham: M = 0.678 (SE = 0.061).
- δ: Degree of belief-based learning exhibited [S]. Larger values = more belief-based learning. Anodal: M = 0.537 (SE = 0.059); Sham: M = 0.473 (SE = 0.066).
- λ: Sensitivity to differences in latent values (softmax temperature). Values not reported per group.
- N(0): Initial experience weight (calculated from first period data, not free).
- V_k^i(0): Initial attraction values (calculated from first period data, not free).

**Update rule (LLM generated):**

```text
V_i^k(t) = [ϕ·N(t−1)·V_i^k(t−1) + π_i(s_i^k, s_−i(t))] / N(t), if s_i^k = s_i(t); V_i^k(t) = [ϕ·N(t−1)·V_i^k(t−1) + δ·π_i(s_i^k, s_−i(t))] / N(t), if s_i^k ≠ s_i(t); N(t) = ρ·N(t−1) + 1 [Eq. (1), 'Computational Modeling' section, Method]; choice: p_i^k(t−1) = exp(λ×V_i^k(t)) / Σ_l exp(V_i^l(t)) [same section, as printed]
```

**Social term (LLM generated):**

```text
δ·π_i(s_i^k, s_−i(t)) for s_i^k ≠ s_i(t): 'the value of the unchosen options based on the payoff foregone, given the opponent's decision ... The parameter δ denotes the psychological inclination toward belief-based learning' [Eq. (1) and surrounding text, Computational Modeling section]
```

**Social parameter(s):** δ (degree of belief-based learning — captures extent to which agent uses mentalizing/belief about opponent's strategy vs. pure reinforcement learning); ρ (depreciation of pregame beliefs — significantly increased by rTPJ stimulation, reflecting enhanced updating of social beliefs).

**Social parameter, fitted value:** δ = 0.904 (SD = 0.036)

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| EWA (Experience-Weighted Attraction) | EWA hybrid | 4 | AIC = 176.54 ± 6.94 |
| Reinforcement Learning (RL) | Reinforcement learning | not specified | AIC = 192.15 ± 6.85 |
| Belief-Based Learning (BB) | Belief-based / weighted fictitious play | not specified | AIC = 189.27 ± 7.14 |

**Comparison metric:** AIC (Akaike Information Criterion); model comparison via ANOVA on AIC values across models.

**Fitting method:** Individual-level fit (maximum likelihood estimation at individual level using grid search).

**Fitted data:** Choice behavior (investment decisions / stay-switch behavior).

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
| 8. Validate the winning model | No |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | Partial |

## Implementation level

**fMRI model type:** none (tDCS study, no neuroimaging)

**Analysis type:** N/A (no neuroimaging)

**Contrasts:**

- N/A — tDCS stimulation study, not neuroimaging. Key comparison: anodal tDCS over rTPJ vs. sham tDCS
- strategic vs. nonstrategic condition.

**Key regions:** TPJ

### Peak coordinates (MNI)

N/A — tDCS study; stimulation site at CP6 (international 10-20 EEG system) targeting rTPJ; current flow simulated via HD-Explore software but no MNI coordinates reported.

## Study methodology, limitations and future directions

**Study design:** experiment (strategic vs nonstrategic patent-race condition (within-subject), plus tDCS group assignment)

**Intervention:** anodal tDCS over right TPJ vs sham

**Field of study:** Neuroscience

**Method:** tDCS / behavioral

**Population:** undergraduates (M=19.8 (SD=1.34))

**Sample size:** N = 71 (40 female; age M = 19.8, SD = 1.34 years); anodal group n = 36, sham group n = 35. All right-handed university students.

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Role of modeling:** outcome / biomarker (Anodal tDCS over rTPJ increased EWA ρ (greater depreciation of prior beliefs) versus sham in the strategic condition; φ and δ did not differ significantly between groups.)

**Code / repository:** not reported

**Limitations (from the paper):**

- Population limited in diversity as recruitment was from a single university with participants of similar ages
- mentalizing abilities and executive functions such as working memory may play a role in belief-based learning but were not measured to control for individual differences
- the mechanism underlying the modulation effect of rTPJ on belief-based learning was not identified.

**Future directions (from the paper):**

- We would recruit diverse participants from society to offset the limitation of homogeneous participants in our future study.
- Mentalizing abilities and executive functions, such as working memory, may play a role in belief-based learning. We were unable to measure these abilities to control differences between subjects.
- Our study did not identify the mechanism underlying the modulation effect of the rTPJ on belief-based learning. Future research should aim to clarify this mechanism.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: social; context: social |
| Algorithmic | parametric; source+target |
| Neural | dedicated |

## Fields flagged low or medium confidence

- `effect_size`: MEDIUM — no standardized effect sizes (Cohen's d, η²) reported for key between-group comparisons; only raw β, F, and p-values available.
- `model_params` (λ): LOW — softmax temperature λ values not reported per stimulation group.
- `all_models_tested` (n_params for RL and BB): MEDIUM — number of free parameters for RL and BB models not explicitly stated.
- `model_mb_mf`: MEDIUM — classified as MB/MF hybrid based on the nature of EWA combining reinforcement learning (MF) and belief-based learning (MB), not explicitly labeled by authors.

---

Study ID `a1e22fa6e997143f8_s1` · [Open this study on the review website](../index.html#paper/zhang2024a)
