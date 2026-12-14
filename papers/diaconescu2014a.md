# Diaconescu et al. (2014)

**Inferring on the intentions of others by hierarchical Bayesian learning**

Diaconescu, A. O., Mathys, C., Weber, L. A. E., Daunizeau, J., Kasper, L., Lomakina, E. I., Fehr, E., & Stephan, K. E. (2014). Inferring on the intentions of others by hierarchical Bayesian learning. *PLoS Computational Biology*, *10*(9), e1003810. https://doi.org/10.1371/journal.pcbi.1003810

2014 · peer-reviewed journal · [DOI: 10.1371/journal.pcbi.1003810](https://doi.org/10.1371/journal.pcbi.1003810)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 3

Tags: Wilson–Collins validated (simulation, parameter and model recovery, posterior predictive checks), behavioral, Healthy adults, Psychology

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Learning from advice is organized hierarchically: an estimate of how volatile the adviser's intentions are controls how quickly beliefs about the adviser's helpfulness are revised. Advice was integrated with, and weighted less heavily than, the nonsocial cue, yet having it available improved performance, and the hierarchical parameters related to trait empathy and to accuracy. Trust is thus better treated as an ongoing inference about another's changing intentions than as a fixed impression.

**Research question (LLM generated):** Whether people learning from an adviser whose incentives shift over time track not only how accurate the advice has been but how rapidly the adviser's intentions are changing.

**Study focus (LLM generated):** Learning from advice / inferring on volatile intentions of others (trust learning, social inference under volatility)

**Task description:** In a deception-free economic game, pairs of male participants were randomly assigned to "player" or "adviser" roles. The player predicted binary lottery outcomes using a pie chart showing outcome probabilities, while an adviser — who had more predictive information (80% accuracy) — issued recommendations; critically, the adviser's incentives to help or mislead varied over time due to differing payoff targets, requiring the player to track changes in the adviser's intentions.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Other (adviser); adviser's trial-by-trial recommendations combined with non-social pie chart probabilities |
| Target (learns about) | Other (adviser); adviser's intention to help or mislead (advice accuracy and volatility of intentions) |
| f, model | hierarchical Gaussian filter |
| θ, parameters | κ, ω (v), ϑ (q), μ2(k=0), σ2(k=0), μ3(k=0), σ3(k=0), ζ (f) |
| θ, social parameter | ζ |
| Y, fit to | choice behavior (trial-by-trial binary decisions: follow vs. go against advice) |

## Computational level

**Players:** Multi-agent (dyad; player and adviser), asymmetric roles. 16 pairs total.

**Agent constellation:** Dyadic-interactive (Both the player and the adviser are real, live, co-present participants (paired for the first time on the day of the experiment) who both act each round: the adviser (whose incentive to help or mislead varies over time) holds up a card issuing a live recommendation based on more accurate information, and the player predicts the lottery outcome partly based on that advice. A genuine two-way live economic exchange between two live agents, matching Dyadic-interactive.)

**Topic (LLM generated):** Advice, instruction and communicated information; Mentalizing and social inference; Modulators and contexts of learning; Uncertainty and change; Advice taking; Source credibility and expertise; Social cue integration; Intention and goal inference; Uncertainty and change

**Agent goal:**

- Prediction: Predicting the binary lottery outcome (blue vs. green) on each trial, and predicting whether the adviser's recommendation will be accurate.
- Inference: Inferring the adviser's current intention (helpful vs. misleading) and the volatility of that intention from the sequence of recommendations and outcomes.
- Action / policy: Deciding on each trial whether to follow the adviser's recommendation, go against it, or rely on the pie-chart probabilities.

**Partner type:** human (A real, co-present male adviser drawn from the same participant pool and randomly assigned to the adviser role; the game was explicitly deception-free and the adviser held up cards in person.)

**Setting:** lab

**Stimuli:** Visual pie charts (6 blue:green probability levels), adviser's color card recommendations (blue/green), progress bar showing cumulative score, monetary reward targets (silver/gold ranges)

### Main results and effect sizes

- Main Results:
- Three-level HGF with Volatility response model (M1) was the winning model (exceedance probability w = 0.99)
- Three-level HGF perceptual model family outperformed non-hierarchical models (w = 0.99)
- Integrated response model (social + non-social information) outperformed reduced models (w = 0.99)
- Volatility response model outperformed Decision Noise model (posterior probability p(r|y) = 0.94; w = 0.99)
- Parameters κ and v predicted IRI scores (R² = 0.50, F = 6.03, p < 0.02; log BF full vs. null = 15.16)
- Parameters ω and ζ predicted performance accuracy (R² = 0.40, F = 9.41, p < 0.01; log BF full vs. null = 17.59)
- Model estimates of advice reliability predicted explicit ratings of adviser helpfulness (t = 5.92, p < 0.0002)
- Players weighted non-social cue more than advice (ζ significantly < 0.5, p < 0.05)
- Players weighted advice more in social vs. control condition (ζ social = 0.39 vs. control = 0.28; t(15) = 2.44, p < 0.02)
- Players performed better in social vs. control task (73% ± 5% vs. 64% ± 2.6%; t(15) = 5.48, p < 0.00001)

**Effect sizes:**

- R² = 0.50 (κ, v predicting IRI)
- R² = 0.40 (ω, ζ predicting performance accuracy)
- log BF = 15.16 (κ, v → IRI, full vs. null)
- log BF = 17.59 (ω, ζ → performance, full vs. null)
- Cohen's d not reported; t-statistics reported (t = 5.92, t = 5.48, t = 2.44)

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (adviser) [social] |
| Source content | action/policy (adviser's recommendation — blue or green card) [social] |
| Target type | other (adviser) [social] |
| Target content | state (mental state; intentions/trustworthiness — adviser's tendency to provide accurate vs. misleading advice and the volatility of those intentions) [social] |

## Algorithmic level

**Winning model:** Three-level HGF with Volatility response model (M1): hierarchical Gaussian filter with 3 levels (x₁ = advice accuracy [binary], x₂ = adviser helpfulness tendency, x₃ = log-volatility of adviser's intentions); response model integrates social and non-social information weighted by ζ, with decision noise varying as a function of estimated adviser volatility e^(−m₃). Parameters: κ, v, ω, initial beliefs m₂⁰, σ₂⁰, m₃⁰, σ₃⁰, ζ.

**Family:** hierarchical Gaussian filter

**Family, as the paper names it (from the paper):** HGF

**Class:** Belief updating (hierarchical prediction error learning under volatility)

**MB / MF / Bayesian:** Bayesian

**Learning algorithm class (LLM generated):** Bayesian or probabilistic inference

**Parameters** ([S] marks a social parameter):

- κ: coupling parameter between x₂ and x₃ (mean = 0.31, SD = 0.29) [S] — determines how strongly inference on advice accuracy is coupled to volatility of adviser's intentions
- v: tonic log-volatility at second level (mean = −5.92, SD = 2.93) — constant component of log-volatility of x₂
- ω: meta-volatility / step size of x₃ random walk (mean = 0.44, SD = 0.27) [S] — how quickly estimates of adviser's intention volatility evolve
- m₂(k=0): initial belief about adviser helpfulness (mean = 0.48, SD = 0.53)
- σ₂(k=0): initial uncertainty about adviser helpfulness (mean = 1.06, SD = 0.27)
- m₃(k=0): initial belief about adviser volatility (mean = 0.42, SD = 0.61)
- σ₃(k=0): initial uncertainty about adviser volatility (mean = 1.05, SD = 0.13)
- ζ (f): weight of social information (advice) vs. non-social cue (mean = 0.39, SD = 0.12) [S] — integration of social vs. non-social sources
- Note: Decision noise in the Volatility response model is determined dynamically by e^(−m₃), not by a fixed β parameter

**Update rule (LLM generated):**

$$
\Delta \mu _i^(k) \propto  (\pi _{i-1}^(k) / \pi _i^(k)) \delta _{i-1}^(k)
$$

**Social term (LLM generated):**

$$
b^(k) = \zeta  \mu _1^(k) + (1 - \zeta ) c^(k)
$$

**Social parameter(s):** - κ [S]: coupling between inference on advice accuracy and volatility of adviser's intentions; stronger κ means adviser volatility more strongly shapes learning about advice reliability - ω [S]: meta-volatility of adviser's intentions; controls speed of updating beliefs about adviser intention stability - ζ (f) [S]: weight of social (advice) vs. non-social (cue) information in decision-making

**Social parameter, fitted value:** ζ = 0.31 (SD = 0.29)

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| M1: HGF + Volatility + Integrated | Three-level HGF | 8 | Random-effects BMS (exceedance probability) |
| M2: HGF + Volatility + Advice only | Three-level HGF | 7 | Random-effects BMS |
| M3: HGF + Volatility + Cue only | Three-level HGF | 4 | Random-effects BMS |
| M4: HGF + Decision Noise + Integrated | Three-level HGF | 8 | Random-effects BMS |
| M5: HGF + Decision Noise + Advice only | Three-level HGF | 7 | Random-effects BMS |
| M6: HGF + Decision Noise + Cue only | Three-level HGF | 4 | Random-effects BMS |
| M7: No-Volatility HGF + Integrated | Reduced two-level HGF | 6 | Random-effects BMS |
| M8: No-Volatility HGF + Advice only | Reduced two-level HGF | 5 | Random-effects BMS |
| M9: No-Volatility HGF + Cue only | Reduced two-level HGF | 2 | Random-effects BMS |
| M10: RW + Integrated | Rescorla-Wagner | 4 | Random-effects BMS |
| M11: RW + Advice only | Rescorla-Wagner | 3 | Random-effects BMS |
| M12: RW + Cue only | Rescorla-Wagner | 2 | Random-effects BMS |

**Comparison metric:** Random-effects Bayesian model selection (exceedance probability); family-level inference; log Bayes factors (individual and group level)

**Fitting method:** individual-level-fit (MAP estimation using quasi-Newton optimization; verified with Gaussian Process Optimization and MCMC)

**Fitted data:** choice behavior (trial-by-trial binary decisions: follow vs. go against advice)

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | Yes |
| 3. Simulate, simulate, simulate | Yes |
| 4. Fit the parameters | Yes |
| 5. Check parameter recovery | Partial |
| 6. Check model recovery | Yes |
| 7. Fit real data and compare models | Yes |
| 8. Validate the winning model | Yes |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | Yes |

## Implementation level

**fMRI model type:** none

**Analysis type:** N/A

**Contrasts:**

- N/A (behavioral study only
- no neuroimaging)

**Key regions:** N/A (behavioral study; authors note this is a precursor to future neuroimaging studies)

### Peak coordinates (MNI)

N/A — no neuroimaging data

## Study methodology, limitations and future directions

**Study design:** experiment (adviser's monetary incentives to give valid vs misleading advice varied over time (aligned/conflicting intentions, volatile) in an interactive advice-taking task; counterbalanced non-intentional control task with fixed-accuracy card decks)

**Field of study:** Psychology

**Method:** behavioral

**Population:** healthy adults (19–30)

**Sample size:** N = 32 (16 pairs; 16 players and 16 advisers); all healthy male adults, age range 19–30, median age 22

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Role of modeling:** mediator / correlate (The 3-level volatility HGF won model comparison (exceedance p~0.99); kappa and omega predicted participants' perspective-taking (IRI) scores while meta-volatility and f predicted task accuracy, i.e. individual parameter estimates correlated with independent trait and performance measures.)

**Code / repository:** not reported

**Limitations (from the paper):**

- The present models aimed to explain only the players' learning during the game, and not the advisers'
- they neglected the recursive process of perspective-taking (the player's belief about the adviser's belief about the player's belief etc.), which occurs in many social situations
- only men participated in this study to avoid potential gender-related confounds in the pairings of advisers and players
- the modeling approach serves as a precursor for future neuroimaging studies

**Future directions (from the paper):**

- One important future direction of our work is to extend the modeling of hierarchically coupled beliefs to take the depth of recursive perspective-taking into account.
- It is possible that modeling the advisers' belief updating processes (in addition to those of the players) would lead to an even better prediction of the players' behavior
- we will test this possibility in future work, contrasting models with and without the representation of recursive interactions.
- The Bayesian framework presented here can quantify individual differences and may prove useful in future clinical studies of maladaptive social cognition, such as schizophrenia.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: social; context: social |
| Algorithmic | general; source+target+context |
| Neural | no imaging |

## Fields flagged low or medium confidence

- model_params: MEDIUM — parameter names in the text use varied notation (f vs. ζ, q vs. ω); mapped as faithfully as possible from Table 7 and equations
- n_params for each model: MEDIUM — inferred from prior table (Table 2) showing which parameters are free vs. fixed; exact counts not explicitly stated per model
- effect_size: MEDIUM — no standardized effect sizes (Cohen's d, η²) reported; R², t-statistics, log Bayes factors, and exceedance probabilities provided instead

---

Study ID `ad8c91c1b0277d469_s1` · [Open this study on the review website](../index.html#paper/diaconescu2014a)
