# Yoshida et al. (2010)

**Neural mechanisms of belief inference during cooperative games**

Yoshida, W., Seymour, B., Friston, K. J., & Dolan, R. J. (2010). Neural mechanisms of belief inference during cooperative games. *The Journal of Neuroscience, 30*(32), 10744–10751. https://doi.org/10.1523/JNEUROSCI.5895-09.2010

2010 · peer-reviewed journal · [DOI: 10.1523/JNEUROSCI.5895-09.2010](https://doi.org/10.1523/JNEUROSCI.5895-09.2010)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 3

Tags: fMRI · neural, Children, Neuroscience

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Successful cooperation depended on tracking how deeply the partner was reasoning and adjusting one's own depth to match, with uncertainty about the partner's strategy and the depth of one's own recursive reasoning represented in distinct frontal and parietal regions while cooperative success engaged reward circuitry. Cooperation is therefore supported jointly by mentalizing and by valuation, and the mentalizing component is graded rather than all-or-none.

**Research question (LLM generated):** Whether people infer how strategically sophisticated a partner is during cooperation, and how that inference is represented in the brain.

**Study focus (LLM generated):** Mentalizing learning / Theory of mind — recursive belief inference about another agent's level of strategic sophistication during a cooperative stag hunt game.

**Task description:** In a grid-based stag hunt game, participants and a computerized agent each move sequentially to hunt either low-value stationary rabbits (solo capture) or a high-value mobile stag (requires cooperative "pincer" capture by both hunters). The computer agent's strategy (1st-, 3rd-, or 5th-order sophistication) shifted every 5–8 games without notice, requiring participants to continuously infer the agent's level of cooperative sophistication and adapt their own strategy.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Other (computerized agent); observed movement actions/policy of the other player in sequential game trials. |
| Target (learns about) | Other (computerized agent); mental state — level of strategic sophistication (recursive intentionality/theory of mind depth). |
| f, model | Bayesian inverse planning or inverse RL |
| θ, parameters | ρ (subjective utility), κ (forgetting) |
| θ, social parameter | ρ |
| Y, fit to | choice behavior (movement selections in grid maze) |

## Computational level

**Players:** Single agent (participant), dyadic (computerized agent partner)

**Agent constellation:** Dyadic-interactive (Participant and one computerized agent take sequential moves each trial in a stag-hunt game with a joint payoff structure requiring mutual cooperation to catch the stag; both parties act each round and outcomes are mutually contingent (though the computer's strategy shifts on a fixed schedule rather than reciprocally adapting specifically to the participant, an explicit limitation noted by the authors).)

**Topic (LLM generated):** Mentalizing and social inference; Social exchange; Modulators and contexts of learning; Uncertainty and change; Strategic and recursive reasoning; Belief and knowledge inference; Cooperation, collaboration and coordination; Uncertainty and change

**Agent goal:**

- Inference: Inferring the computerized co-hunter's current level of strategic sophistication (the depth of its recursive model of the participant) and tracking the uncertainty of that inference as the agent switched strategies every 5-8 games.
- Action / policy: Choosing at each step whether to pursue the high-value stag (requiring cooperation) or a low-value stationary rabbit, and optimizing one's own strategy at one order above the inferred order of the other.
- Simulation / planning: Recursively simulating the other agent's strategy (my model of your model of my strategy) and planning grid moves over the joint state space of two hunters and an escaping stag to execute or abandon a pincer capture.

**Partner type:** artificial (A computerized agent implementing optimal value functions at first-, third- or fifth-order sophistication. Subjects were explicitly instructed that the other hunter was a computerized agent, but were not told that its strategy changed over time or that its behavior was strategic.)

**Setting:** lab

**Stimuli:** Grid maze, mobile stag icon, stationary rabbit icons, point-based monetary feedback

### Main results and effect sizes

- Main Results:
- Cooperation rate significantly higher with 5th-order agent (0.405) vs. 3rd-order (0.089, p < 0.0001) and 1st-order (0.026, p < 0.00001)
- ToM model explained behavior significantly better than fixed-strategy model (Bayesian model selection; inferred subject sophistication bound K = 5)
- Bilateral ventral striatum correlated with payoff at outcome (R: Z = 4.67; L: Z = 3.89; SVC corrected R p < 0.01, L p < 0.05)
- Caudal ventral striatum correlated with sophistication level at stag move (R: Z = 3.55; L: Z = 3.84), indexing social reward of cooperation
- Anterior MPFC (paracingulate cortex) correlated with entropy of belief inference about other's strategy (Z = 4.76; SVC p < 0.01)
- Left DLPFC correlated with sophistication level (Z = 4.26)
- Bilateral FEF correlated with sophistication level (L: Z = 4.25; R: Z = 4.17)
- Left SPL correlated with sophistication level (Z = 4.22)

**Effect sizes:**

- Main Results:
- Cooperation rate significantly higher with 5th-order agent (0.405) vs. 3rd-order (0.089, p < 0.0001) and 1st-order (0.026, p < 0.00001)
- ToM model explained behavior significantly better than fixed-strategy model (Bayesian model selection; inferred subject sophistication bound K = 5)
- Bilateral ventral striatum correlated with payoff at outcome (R: Z = 4.67; L: Z = 3.89; SVC corrected R p < 0.01, L p < 0.05)
- Caudal ventral striatum correlated with sophistication level at stag move (R: Z = 3.55; L: Z = 3.84), indexing social reward of cooperation
- Anterior MPFC (paracingulate cortex) correlated with entropy of belief inference about other's strategy (Z = 4.76; SVC p < 0.01)
- Left DLPFC correlated with sophistication level (Z = 4.26)
- Bilateral FEF correlated with sophistication level (L: Z = 4.25; R: Z = 4.17)
- Left SPL correlated with sophistication level (Z = 4.22)

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (computerized agent playing as co-hunter) [social] |
| Source content | action/policy (observed movement decisions of the other player) [social] |
| Target type | other (computerized agent) [social] |
| Target content | state (mental state; level of strategic sophistication / recursive intentionality) [social] |

## Algorithmic level

**Winning model:** Theory of Mind (ToM) Bayesian belief inference model (K = 5; 2 params: subjective utility ρ, forgetting parameter κ)

**Family:** Bayesian inverse planning or inverse RL

**Family, as the paper names it (from the paper):** Bayesian belief updating

**Class:** Belief updating (recursive mentalizing / theory of mind inference)

**MB / MF / Bayesian:** MB

**Learning algorithm class (LLM generated):** model-based RL

**Parameters** ([S] marks a social parameter):

- ρ (subjective utility parameter): scales utility of rabbit relative to stag; mean fitted value = 0.41 (SD = 0.01; range 0.39–0.43) [S — influences social vs. competitive behavior]
- κ (forgetting parameter): exponentially discounts previous evidence, allowing faster response to strategy changes; mean fitted value = 0.68 (SD = 0.11; range 0.51–0.84) [S — governs speed of adaptation to other's changing strategy]
- K (sophistication bound): inferred = 5 (not a free parameter; selected via model comparison)

**Update rule (LLM generated):**

```text
Materials and Methods, Eq. 1 (p. 10745): p(k_com(T) | y, k_sub) ∝ p(y(1, ..., T) | k_sub(1, ..., T), k_com) p(k_com) = Π_{t=1}^{T−1} κ^{T−1} p(s_{t+1} | s_t, k_sub(t), k_com), 'where κ is a forgetting parameter that exponentially discounts previous evidence'; then Eq. 2a: k̂_com(t) = argmax_{k_com ∈ {1, …, K_sub}} p(k_com(t) | y, k_sub), Eq. 2b: k_sub(t+1) = k̂_com(t) + 1
```

**Social term (LLM generated):**

```text
Eq. 1 (p. 10745): the likelihood p(s_{t+1} | s_t, k_sub(t), k_com) of the observed state trajectory under the computer agent's sophistication level k_com, giving the posterior over the other's strategy p(k_com(T) | y, k_sub); Eq. 2b: k_sub(t+1) = k̂_com(t) + 1 (subject plays one level above the inferred other)
```

**Social parameter(s):** ρ (subjective utility) — scales rabbit vs. stag utility, governing the trade-off between competitive (solo rabbit) and cooperative (joint stag) behavior; κ (forgetting) — governs how quickly the subject adapts belief about the other agent's changing strategy.

**Social parameter, fitted value:** ρ = 0.41 (SD = 0.01, range 0.39–0.43)

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| Fixed-strategy model (k=1 through k=6) | Fixed strategy | 1 | Bayesian model selection (log evidence) |
| ToM model (K=1 through K=6) | Bayesian belief updating | 2 | Bayesian model selection (log evidence) |

**Comparison metric:** Bayesian model selection (log model evidence; Stephan et al., 2009)

**Fitting method:** individual-level-fit (MLE per subject for ρ; κ optimized per subject; also group-level estimation reported: ρ = 0.41, κ = 0.75 from all subjects' data)

**Fitted data:** choice behavior (movement selections in grid maze)

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | Yes |
| 3. Simulate, simulate, simulate | Partial |
| 4. Fit the parameters | Yes |
| 5. Check parameter recovery | No |
| 6. Check model recovery | No |
| 7. Fit real data and compare models | Yes |
| 8. Validate the winning model | Partial |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | Partial |

## Implementation level

**fMRI model type:** model-based fMRI (parametric regressors) — two parametric modulators derived from the ToM model (entropy of belief distribution and sophistication level) used as regressors at computer move events; payoff and sophistication level as parametric regressors at outcome and stag move events.

**Analysis type:** both (ROI with small volume correction for ventral striatum and MPFC based on prior coordinates; whole-brain at p < 0.001 uncorrected, k > 100 for other regions)

**Contrasts:**

- Payoff amount at outcome event → bilateral ventral striatum
- Sophistication level at stag move event → caudal ventral striatum (social reward of cooperation)
- Entropy of belief inference at computer move event → anterior MPFC (paracingulate cortex), posterior cingulate
- Sophistication level at computer move event → left DLPFC, bilateral FEF, left SPL

**Key regions:** VS, striatum, mPFC, dlPFC, AI

**Regions, atlas parcels of the reported peaks (LLM generated):** vmPFC, striatum, dmPFC, dlPFC, PCC/precuneus

### Peak coordinates (MNI)

| Region | x | y | z |
|---|---:|---:|---:|
| Ventral striatum (payoff, R) | 16 | 21 | -8 |
| Ventral striatum (payoff, L) | -10 | 19 | 0 |
| Ventral striatum (sophistication, R) | 8 | 8 | 0 |
| Ventral striatum (sophistication, L) | -10 | 8 | 0 |
| Medial prefrontal cortex (entropy, L) | -6 | 53 | 14 |
| Medial prefrontal cortex (entropy, R) | 4 | 50 | 8 |
| Posterior cingulate (entropy) | 2 | -50 | 32 |
| Dorsolateral prefrontal cortex (sophistication, L) | -50 | 28 | 32 |
| Frontal eye field (sophistication, L) | -20 | 6 | 46 |
| Frontal eye field (sophistication, R) | 30 | 9 | 59 |
| Posterior parietal cortex / SPL (sophistication, L) | -16 | -55 | 65 |
| Dorsolateral prefrontal cortex (sophistication, R) | 40 | 38 | 36 |

## Study methodology, limitations and future directions

**Study design:** experiment (sophistication (recursion depth: 1st/3rd/5th order) of the computerized opponent's strategy, changed without notice)

**Field of study:** Neuroscience

**Method:** fMRI

**Population:** children (M=24.8)

**Sample size:** N = 12 (3 female; mean age 24.8 ± 3.0 years). 11 of 12 completed two sessions (80 games); 1 completed one session (40 games) due to technical problem.

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Role of modeling:** mediator / correlate (A theory-of-mind belief-inference model generated trial-wise entropy and sophistication level; subjects' estimated sophistication and cooperation rate increased with the manipulated opponent sophistication, and the model quantities were used as fMRI regressors (entropy in rostral MPFC/paracingulate, sophistication level in DLPFC).)

**Code / repository:** not reported

**Limitations (from the paper):**

- an experimental design that incorporates a computer agent allows flexible control of the level of sophistication of the other player, it does not capture the full depth of strategic play in purely human games, since subjects should appreciate that the computer agent does not reciprocally adapt its behavior based on their actions"
- "it is possible that subjects' actions do not necessarily correspond precisely to their beliefs. Such mismatches have been shown in previous data... and this might be caused by irrational learning or belief inference modified by the circumstances (or situations)"
- observation that payoff balance between stag and rabbit may affect behavior suggests "model parameters might be adjusted from trial to trial

**Future directions (from the paper):**

- Whereas an experimental design that incorporates a computer agent allows flexible control of the other player's sophistication, it does not capture the full depth of strategic play in purely human games
- this is an important aspect of ToM not captured in this study.
- It is possible that subjects' actions do not necessarily correspond precisely to their beliefs, suggesting the model parameters might be adjusted from trial to trial, an issue to be addressed in future work.
- Future studies might fruitfully explore whether the ToM deficit in autism and related psychopathologies can be understood as reflecting a computational dysfunction, yielding insight that could motivate novel therapeutic strategies.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: social; context: social |
| Algorithmic | structural; target |
| Neural | dedicated |

## Fields flagged low or medium confidence

- coordinates_peak: MEDIUM confidence — Table 2 says "Talairach axis" but methods describe MNI normalization; coordinate space ambiguous
- wc_3 (simulate): MEDIUM — simulations mentioned in supplemental figures but supplement not accessible to verify extent
- effect_size: MEDIUM — Z-values and SVC p-values reported but no standardized effect sizes (d, r, etc.) for behavioral or neural effects

---

Study ID `a8b11e1958a9bf87b_s1` · [Open this study on the review website](../index.html#paper/yoshida2010a)
