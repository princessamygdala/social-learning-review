# Witt et al. (2024), Study 3 of 3

**Humans flexibly integrate social information despite interindividual differences in reward (Experiment 2: preregistered replication with interleaved solo and group rounds)**

Witt, A., Toyokawa, W., Lala, K. N., Gaissmaier, W., & Wu, C. M. (2024). Humans flexibly integrate social information despite interindividual differences in reward. Proceedings of the National Academy of Sciences, 121(39), e2404928121. https://doi.org/10.1073/pnas.2404928121

2024 · peer-reviewed journal · [DOI: 10.1073/pnas.2404928121](https://doi.org/10.1073/pnas.2404928121)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 1

Studies in this paper: [Study 1](witt2024a.md) · [Study 2](witt2024b.md) · Study 3

Tags: Wilson–Collins validated (simulation, parameter and model recovery, posterior predictive checks), preregistered, online, Healthy adults, Psychology

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Research question (LLM generated):** Whether the social learning effects of Experiment 1 replicate against a within-participant asocial baseline of interleaved solo and group rounds, and how the availability of social information changes individual exploration behavior.

**Study focus (LLM generated):** Whether the social effects of Experiment 1 survive an asocial within-participant baseline, and whether social learning substitutes for individual uncertainty-directed exploration. Experiment 2 is a preregistered replication of Experiment 1 that interleaves solo rounds (still correlated environments, but no other participants shown) with group rounds, so that behavioral signatures caused merely by the correlated reward structure can be separated from signatures caused by actually observing others.

**Task description:** The same socially correlated bandit as Experiment 1 (four-person groups, 11x11 grids, 14 clicks per round, environments correlated at r = 0.6 plus or minus 0.05), but with 8 solo rounds and 8 group rounds interleaved in counterbalanced order. In solo rounds participants searched their own correlated grid with no access to the other members' grids, choices or outcomes; group rounds were identical to Experiment 1.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | other group members' tile choices and obtained rewards (social) in group rounds; own reward outcomes (individual) in both round types |
| Target (learns about) | world; the reward function over one's own correlated search grid |
| f, model | Gaussian process |
| θ, parameters | λ, β, τ, epsilon_soc (group rounds; the solo-round winner AS has λ, β, τ) |
| Y, fit to | choice behavior (trial-by-trial tile selections) |

## Computational level

**Players:** Multi-agent (groups of four real co-participants), symmetric, in group rounds; single agent in solo rounds. Within-participant manipulation of the presence of the social information channel.

**Agent constellation:** Group

**Topic (LLM generated):** Learning strategies, modalities and selection; Modulators and contexts of learning; Social exchange; Observational learning; Individual versus social learning trade-off; Exploration and exploitation; Collective foraging and resource sharing

**Agent goal:**

- Prediction: Predicting the reward of each tile on one's own grid by Gaussian-process generalization from own observations in solo rounds, and from own plus noisier social observations in group rounds.
- Evaluation: Assigning UCB values to tiles, with the uncertainty bonus beta compared within participant between solo and group rounds.
- Action / policy: Choosing which tile to click next via a softmax over UCB values, with the hypothesis that access to others' choices partially replaces uncertainty-directed exploration in the policy.

**Partner type:** human (Three other real Prolific participants in a real-time group of four; their chosen tiles and rewards were displayed only in group rounds and hidden in solo rounds.)

**Setting:** online

**Stimuli:** 11x11 grid of tiles with a color-coded reward scale and numeric reward feedback; in group rounds, three additional grids showing the other participants' choices and outcomes; 'alien ocean salt sampling' cover story with an added instruction that some missions would be solo and some group missions.

### Main results and effect sizes

- Performance was higher in group than in solo rounds (t(131) = 6.0, d = 0.5, BF > 100).
- Social search distance was lower in group than in solo rounds (t(131) = -14.8, d = 1.7, BF > 100), so choice clustering was not merely a product of correlated environments.
- Search distance decreased with previous individual reward in both group (-7.75 [-8.00, -7.49]) and solo rounds (-7.97 [-8.22, -7.72]), with only a slight difference between round types (0.22 [0.02, 0.41]).
- Search distance decreased with previous social reward in group rounds (-5.44 [-5.75, -5.12]) and, to a smaller degree, in solo rounds where no social information was shown (-4.29 [-4.59, -4.00]); the group-solo difference was significant (-1.15 [-1.33, -0.96]). Social reward influenced search distance less than individual reward (difference 2.31 [2.18, 2.44]).
- Exploratory analysis: previous social reward increased both imitation (search distance 0; 0.023, 95% CI [0.011, 0.035]) and, more strongly, innovation (search distance 1; 0.062 [0.046, 0.078]) across round types, with both effects larger in group than solo rounds (imitation 0.036 [0.019, 0.053]; innovation 0.038 [0.016, 0.061]).
- Model comparison run separately by round type: AS won in solo rounds (pxp_AS approximately 1) and SG won in group rounds (pxp_SG approximately 0.94). Mean out-of-sample nLL / pseudo-R-squared for group rounds: AS 369.4 / 0.3106; DB 367.2 / 0.3147; VS 378.8 / 0.2932; SG 365.5 / 0.3178.
- Directed exploration was lower within participants in group than in solo rounds (Wilcoxon signed-rank Z = -2.7, r = -0.23, BF = 63), the preregistered prediction.
- Replicating Exp. 1: social noise correlated with directed exploration (Kendall r_tau = 0.34, BF > 100) and, weakly, with mean reward (r_tau = -0.21, BF = 2.1).
- SG parameters in group rounds: lambda approximately 1.1, below the ground truth of 2 (t(52) = -14.4, d = 2.0, BF > 100); beta approximately 0.22; tau approximately 0.06; epsilon_soc approximately 9.5, above the simulated optimum (t(52) = 8.3, d = 1.1, BF > 100).
- Exploratory: generalization lambda was higher, i.e. closer to ground truth, in group than solo rounds (SI Fig. S12c, p = .021).

**Effect sizes:**

- Group vs solo performance d = 0.5, BF > 100; social search distance d = 1.7, BF > 100; regression coefficients with 95% HDIs as listed in main_result; imitation 0.023 [0.011, 0.035] and innovation 0.062 [0.046, 0.078] with group-round increments 0.036 [0.019, 0.053] and 0.038 [0.016, 0.061]; beta group vs solo Wilcoxon r = -0.23, BF = 63; epsilon_soc-beta r_tau = 0.34, BF > 100; epsilon_soc-reward r_tau = -0.21, BF = 2.1; lambda vs ground truth d = 2.0, BF > 100; epsilon_soc vs simulated optimum d = 1.1, BF > 100; pxp_AS approximately 1 (solo), pxp_SG approximately 0.94 (group); pseudo-R-squared group rounds SG 0.3178, DB 0.3147, AS 0.3106, VS 0.2932. No p-values reported here.

### Source and target

| Role | Coded value |
|---|---|
| Source type | other / group (the three other members of a four-person group of real, anonymous co-participants) in group rounds only. Parallel and, in solo rounds, sole non-social source: Source type (non-social): self (own sampled tiles). [social] |
| Source content | joint of action/policy and outcome (which tile each other member chose and the reward they obtained). Non-social content: outcome (own reward). [social] |
| Target type | world - the participant's own reward function over the 11x11 grid. [non-social] |
| Target content | outcome - expected reward and its uncertainty for each tile of one's own grid. [non-social] |

## Algorithmic level

**Winning model:** Group rounds: Social Generalization (SG) - GP-UCB with an RBF kernel in which social observations enter the GP posterior with an added noise term (lambda approximately 1.1, beta approximately 0.22, tau approximately 0.06, epsilon_soc approximately 9.5). Solo rounds: AS (asocial GP-UCB), as expected given no social information was available.

**Family:** Gaussian process

**Family, as the paper names it (from the paper):** Gaussian Process regression (RBF kernel) with upper confidence bound sampling and a softmax choice rule; the social variant adds an observation-noise term applied to social observations

**Class:** value generalization / function learning with uncertainty-directed exploration; social information integrated at the belief-formation stage, and shown here to partially substitute for uncertainty-directed exploration

**MB / MF / Bayesian:** Bayesian (Gaussian Process function learning with UCB exploration)

**Learning algorithm class (LLM generated):** Bayesian or probabilistic inference

**Parameters** ([S] marks a social parameter):

- lambda (generalization / RBF length-scale; approximately 1.1 in SG-best-fit participants, group rounds); beta (uncertainty-directed exploration; approximately 0.22 in group rounds, significantly higher in solo rounds within participants); tau (softmax temperature; approximately 0.06); epsilon_soc [S] (social noise; approximately 9.5). Non-winning models: gamma [S] (DB mixing weight); alpha [S] (VS social bonus). Social parameters were lower-bounded to limit mimicry of the nested asocial model.

**Update rule (LLM generated):**

$$
m(x*|D_t) = K^_{*,t}(K_{t,t} + \sigma ^{2}_\epsilon  I)^{-1} y_t; v(x*|D_t) = K_{*,*} - K^_{*,t}(K_{t,t} + \sigma ^{2}_\epsilon  I)^{-1} K_{*,t} [2]; k_{RBF}(x,x) = exp(-x - x^{2} / 2\lambda ^{2}); UCB(x) = m(x|D_t) + \beta  \sqrt{}v(x|D_t) [3]; \pi (x) \propto  exp(UCB(x)/\tau ) [4]
$$

**Social term (LLM generated):**

```text
σ²_ε|x = σ²_ε, ind + δ_soc(x) · σ²_ε, soc [7]: 'social noise σ²_ε, soc is added to any social observations' entering the GP posterior, with δ_soc(x) indicating a social observation; ε_soc → 0 treats social information as equally reliable as individual information (Results, 'Social Generalization', p. 4)
```

**Social parameter(s):** epsilon_soc (social noise): extra observation noise applied only to social observations in the Gaussian Process posterior; approximately 9.5 in group rounds, above the evolutionarily optimal value, i.e. social information was still under-used. Its within-participant correlation with beta (r_tau = 0.34, BF > 100), combined with beta being lower in group than solo rounds, is the paper's evidence that social learning partially replaces uncertainty-directed exploration.

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| AS (Asocial baseline, GP-UCB) | Gaussian Process regression (RBF) + UCB + softmax | 3 | solo rounds pxp approximately 1 (winner); group rounds mean nLL 369.4, pseudo-R-squared 0.3106 |
| DB (Decision Biasing) | GP-UCB with frequency-based mixing of individual and social policies | 4 | group rounds mean nLL 367.2, pseudo-R-squared 0.3147 |
| VS (Value Shaping, prediction-error version) | GP-UCB with social prediction error on the value function | 4 | group rounds mean nLL 378.8, pseudo-R-squared 0.2932 |
| SG (Social Generalization) | GP-UCB with social observations added to the GP posterior under a social noise term epsilon_soc | 4 | group rounds mean nLL 365.5, pseudo-R-squared 0.3178, pxp approximately 0.94 (winner) |

**Comparison metric:** Leave-one-round-out cross-validated maximum-likelihood estimation with participant data split into solo and group rounds before fitting; summed out-of-sample log-likelihood as an approximation of model evidence, entered into hierarchical Bayesian model selection (Rigoux et al., 2014) yielding protected exceedance probabilities. Pseudo-R-squared computed against a random-choice model (1/121).

**Fitting method:** individual-level-fit (cross-validated MLE per participant, separately for solo and group rounds), then group-level hierarchical Bayesian model selection within each round type

**Fitted data:** choice behavior (trial-by-trial tile selections)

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
| 8. Validate the winning model | Partial |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | Yes |

## Implementation level

**fMRI model type:** none

**Analysis type:** N/A

**Contrasts:**

- N/A (no neuroimaging
- behavioral online study). The design's key comparison is behavioral: group rounds vs interleaved solo rounds within participants.

**Key regions:** N/A (no neuroimaging; behavioral online study)

### Peak coordinates (MNI)

N/A (no neuroimaging)

## Study methodology, limitations and future directions

**Field of study:** Psychology

**Method:** behavioral (online; recruited via Prolific, real-time four-person groups; preregistered)

**Population:** healthy adults, general online population (Prolific) (mean 35.8 years plus or minus 11.2 SD; exact range not reported)

**Sample size:** 220 recruited; final N = 132 after excluding all groups containing a drop-out (mean age 35.8 plus or minus 11.2 SD; 46 female). 53 participants were best fit by SG in group rounds (inferred from t(52) in the parameter tests). Groups of four; solo-first vs group-first order counterbalanced across groups.

**Publication type:** peer-reviewed journal

**Preregistered:** Yes

**Code / repository:** not reported

**Limitations (from the paper):**

- "this limits the scope of our current experiments to a spatial domain, whereas real-world social information may be conveyed on the basis of nonspatial features"
- "Therefore, we did not investigate effects of participant skill directly... it remains an open question how sensitive participants can be to others' perceived skill in this task, and in what way this would influence their decision-making"
- "With the focus of this study being on the mechanisms of integrating social information as an individual, we left group dynamics of exploration throughout the experiment largely unexplored"
- "the exact mechanism of this lowered exploration in a round-based task remains a subject for further research"
- "Our main experiments limited the environmental correlation to r = 0.6"
- "the threshold at which they stop relying on social information, whether they would over- or underweight social information before then, and how this could be influenced by the framing of the task, remains a question for further research"
- "How such varying correlations between participants would affect how social information is used remains an open question"
- "our task structure only maps to real-world scenarios in which it is not beneficial to learn about others' preferences"
- "Participants' natural skill at social learning may have been limited by the artificial experimental setting"
- "some social learning strategies, like copying the expert, were unavailable due to lack of information, potentially reducing participants' inclination to rely on social information overall"
- "we would not have been able to make an informed choice of model for a more controlled setting where humans are placed in groups of artificial agents a priori"

**Future directions (from the paper):**

None recorded.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: partly; context: social |
| Algorithmic | parametric; source+target+context |
| Neural | no imaging |

## Fields flagged low or medium confidence

- n_params in all_models_tested: MEDIUM - the paper never tabulates free parameter counts; 3 for AS and 4 for each social model are inferred from the equations, and it is not stated whether the GP observation noise sigma_e^2 was fitted or fixed. | Number of SG-best-fit participants in group rounds (53): MEDIUM - inferred from t(52) degrees of freedom rather than stated. | wc_rule8 = Partial: MEDIUM - model-predicted behavior (SI Fig. S14) was simulated from priors, not from fitted parameters. | Row granularity (one row rather than two for solo and group): MEDIUM - the two conditions were fitted and model-compared separately, which under one reading of the contract could warrant separate rows, but they are interleaved conditions of the same task within one session, so I treated them as one experiment with an internal asocial control. Recorded here so the decision is reversible. | Solo-round AS parameter values: LOW confidence that none exist - the main text reports only beta for AS-fit participants in solo rounds (Fig. 4G) and SI Fig. S12 shows beta and lambda; full solo-round parameter tables are not given. | population_age_range: MEDIUM - only mean and SD reported.

---

Study ID `c72bb99a740600288_s3` · [Open this study on the review website](../index.html#paper/witt2024c)
