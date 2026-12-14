# Hunter et al. (2022), Study 1 of 2

**Excessive deliberation in social anxiety**

Hunter, L. E., Meer, E. A., Gillan, C. M., Hsu, M., & Daw, N. D. (2022). Excessive deliberation in social anxiety. *Nature Human Behaviour*, *6*(1), 146–154. https://doi.org/10.1038/s41562-021-01180-y

2022 · peer-reviewed journal · [DOI: 10.1038/s41562-021-01180-y](https://doi.org/10.1038/s41562-021-01180-y)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 4

Studies in this paper: Study 1 · [Study 2](hunter2022b.md)

Tags: Wilson–Collins validated (simulation, parameter and model recovery, posterior predictive checks), online, Clinical or lesion, Psychology

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Higher social anxiety was accompanied by heavier use of updating based on what the opponent did and what could have been earned, with no change in other aspects of learning. Social anxiety here involves more elaborate deliberation about the other person rather than impaired learning.

**Research question (LLM generated):** Whether socially anxious people rely more heavily on reasoning about what would have happened, rather than on their own experienced outcomes, when learning in a competitive game.

**Study focus (LLM generated):** Whether social anxiety predicts greater reliance on model-based counterfactual (belief-learning) updating in a competitive economic game

**Task description:** Participants played 80 rounds of an asymmetric patent race game against a computerized opponent, taking the weak role with a \$4 endowment against an opponent endowed with \$5. Each round they chose an integer investment of \$0-\$4 to try to win a \$10 prize; whoever invested strictly more won, ties won nothing, and both kept uninvested money. They were told the opponent's moves were drawn from a pool of choices made by previous human participants. Participants also completed the Liebowitz Social Anxiety Scale and an abbreviated 9-item Raven's matrices IQ test.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Other (opponent); opponent's revealed investment choices and resulting counterfactual payoffs |
| Target (learns about) | Self; value of own possible investment actions |
| f, model | experience-weighted attraction |
| θ, parameters | β, φ (= ρ, decay/learning rate), δ+, δ-, V_0(1), V_1(1), V_2(1), V_3(1), V_4(1) |
| θ, social parameter | δ |
| Y, fit to | choice behavior (trial-by-trial investment decisions in the patent race game) |

## Computational level

**Players:** Single agent (participant), dyadic (computerized opponent drawing from pool of previous human responses)

**Agent constellation:** Dyadic-interactive [medium confidence] (The Patent Race game is a two-player competitive economic game whose payoff on every round depends jointly on both players' investment moves (participant vs. opponent), matching the canonical dyadic-interactive template. However the 'opponent' is computerized, with moves drawn from a pool of prior human participants' choices at the matching round rather than live or adaptive to this specific participant, so the live back-and-forth is simulated rather than truly real-time.)

**Topic (LLM generated):** Social exchange; Learning strategies, modalities and selection; Mentalizing and social inference; Competition; Strategy arbitration and selection; Strategic and recursive reasoning

**Agent goal:**

- Prediction: Predicting how much the opponent will invest on the coming round, which is what belief learning maintains as a distribution over the opponent's moves.
- Evaluation: Maintaining an attraction value V for each of the six possible investments (\$0-\$4 plus the option of investing nothing beyond keeping the endowment), updated from experienced and counterfactual returns.
- Action / policy: Choosing an integer investment of \$0-\$4 on each of 80 rounds so as to outbid the opponent for the \$10 prize.
- Simulation / planning: Deliberatively computing, for each of the five investments not made, the payoff it would have returned given the opponent's observed move (upward and downward counterfactual updating); this is the 'excessive deliberation' the study measures.

**Partner type:** artificial (A computerized opponent; participants were told its moves were sampled from a pool of choices made by previous human participants at the same round, but no live partner was present and no other person's payoff was affected.)

**Setting:** online

**Stimuli:** Monetary endowments, investment choices (\$0–\$4), outcome feedback (win/lose/tie), opponent's revealed investment

**Keywords:** model-based reinforcement learning, computational psychiatry, anxiety

### Main results and effect sizes

- Main Results:
- Higher social anxiety predicted greater counterfactual/belief-learning updating: t(412) = 2.59
- The relationship was selective: no significant correlations between social anxiety and the other EWA parameters
- Valenced EWA model fit better than the standard model (iBIC 30,126 vs 30,656)
- Social anxiety associated more with upward than downward counterfactual updating; the Valence x Social interaction alone was Est = 0.022, 95% CI [-0.006, 0.050], t = 1.541 (not significant on its own)

**Effect sizes:**

- Higher social anxiety predicted greater counterfactual/belief-learning updating: t(412) = 2.59
- The relationship was selective: no significant correlations between social anxiety and the other EWA parameters
- Valenced EWA model fit better than the standard model (iBIC 30,126 vs 30,656)
- Social anxiety associated more with upward than downward counterfactual updating; the Valence x Social interaction alone was Est = 0.022, 95% CI [-0.006, 0.050], t = 1.541 (not significant on its own)

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (computerized opponent representing previous human players) [social] |
| Source content | action/policy (opponent's investment choices) [social] |
| Target type | self [non-social] |
| Target content | action/policy (value of own possible investment moves) [non-social] |

## Algorithmic level

**Winning model:** Valenced EWA (Experience-Weighted Attraction) with split counterfactual parameters (α, β, δ+, δ-, V0_k for k=0–4; 9 free params)

**Family:** experience-weighted attraction

**Family, as the paper names it (from the paper):** EWA

**Class:** Prediction error learning / counterfactual updating

**MB / MF / Bayesian:** MB/MF hybrid

**Learning algorithm class (LLM generated):** hybrid RL (reinforcement + belief learning (EWA))

**Parameters** ([S] marks a social parameter):

- β: inverse temperature (choice stochasticity); no fitted mean reported in main text
- α (denoted φ = ρ in the paper): learning rate / decay parameter (constrained 0–1); group-level estimates in Supplementary Table 2
- δ (standard model) [S]: counterfactual updating weight (0 = fully model-free, 1 = fully model-based); mean w ≈ 0.219 (pooled, from Supp Table 4 intercept)
- δ+ (valenced model) [S]: upward counterfactual updating weight; higher values in social anxiety
- δ- (valenced model) [S]: downward counterfactual updating weight
- V0_k (k = 0–4): initial action values (5 parameters)

**Update rule (LLM generated):**

```text
V_k(t + 1) = [ϕ N(t) V_k(t) + θ R_{k, Aopp(t)}] / N(t + 1), with N(t + 1) = ρ N(t) + 1 and, in the valenced variant, θ = δ⁺ if A_sub(t) ≠ k and R_{k, Aopp(t)} > R_{Asub(t), Aopp(t)}; θ = δ⁻ if A_sub(t) ≠ k and R_{k, Aopp(t)} < R_{Asub(t), Aopp(t)}; θ = 1 if A_sub(t) = k; choices P(A_sub(t) = k) ∝ exp(β V_k(t)); ρ = ϕ, N(1) = 1 (Methods, 'EWA learning model', Nat Hum Behav 6:146-154, author manuscript pp. 5-6)
```

**Social term (LLM generated):**

```text
θ R_{k, Aopp(t)}: the counterfactual reward each move k would have earned given the opponent's actual move A_opp(t), weighted by δ⁺ (upward counterfactuals) or δ⁻ (downward counterfactuals) for unchosen moves; 'δ ... controls the relative weight of counterfactual updating (δ = 0, fully model-free; δ = 1, fully model-based)' (pp. 5-6)
```

**Social parameter(s):** δ (and δ+, δ-) — the counterfactual updating parameter(s) that index the degree of model-based (belief-based) learning about the opponent's strategy. δ+ specifically captures upward counterfactual reasoning, which is the key parameter associated with social anxiety.

**Social parameter, fitted value:** δ

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| Standard EWA | EWA (hybrid MF/MB) | 8 | iBIC = 57511 |
| Valenced EWA (δ+ / δ-) | EWA (hybrid MF/MB) | 9 | iBIC = 56225 |

**Comparison metric:** iBIC (integrated Bayesian Information Criterion; marginal likelihood with Laplace approximation, penalized for group-level parameters via BIC)

**Fitting method:** individual-level-fit (EM algorithm with hierarchical/random-effects group-level Gaussian priors; parameters estimated per subject)

**Fitted data:** choice behavior (trial-by-trial investment decisions in the patent race game)

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | Yes |
| 3. Simulate, simulate, simulate | Yes |
| 4. Fit the parameters | Yes |
| 5. Check parameter recovery | Yes |
| 6. Check model recovery | No |
| 7. Fit real data and compare models | Yes |
| 8. Validate the winning model | Partial |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | Partial |

## Implementation level

**fMRI model type:** none

**Analysis type:** N/A (no neuroimaging)

**Contrasts:**

- N/A (no neuroimaging)

**Key regions:** N/A (no neuroimaging)

### Peak coordinates (MNI)

N/A (no neuroimaging)

## Study methodology, limitations and future directions

**Field of study:** Psychology

**Method:** behavioral / online

**Population:** clinical

**Sample size:** N = 412 analyzed of 500 recruited on Amazon Mechanical Turk (489 complete datasets; 77 removed by a priori exclusions: 36 shirked the Raven's test, 41 shirked the patent race task). US-based, 18+, 95% prior approval rate.

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Code / repository:** not reported

**Limitations (from the paper):**

- We do not assess rumination directly (and this is an important direction for future work)"
- task framing effects — the association of social anxiety with model-basedness was stronger in this socially framed task than in Gillan et al.'s single-player Markov decision task, raising questions about specificity
- no evidence that compulsivity is associated with reduced model-based learning in this task, in contrast to findings from two-step tasks
- social anxiety may be distinct from other mood disorders in that overthinking is goal-directed rather than idle/distracting
- future work comparing multiple tasks and manipulating framing while holding structure fixed is needed.

**Future directions (from the paper):**

None recorded.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: partly; context: social |
| Algorithmic | parametric; source+target |
| Neural | no imaging |

## Fields flagged low or medium confidence

- `model_params` fitted mean values: MEDIUM — group-level distribution parameters are in Supplementary Table 2 but exact mean fitted values per parameter not all clearly reported in accessible text
- `wc_guidelines` Rule 8 (validate winning model): MEDIUM — no formal posterior predictive check described; rated as Partial
- `wc_guidelines` Rule 10 (report transparently): MEDIUM — no explicit data/code sharing statement found
- `preregistered`: HIGH confidence it is "Not reported" — no mention of preregistration in the paper

---

Study ID `aba1374805b0f9772_s1` · [Open this study on the review website](../index.html#paper/hunter2022a)
