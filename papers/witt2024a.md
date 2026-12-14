# Witt et al. (2024), Study 1 of 3

**Humans flexibly integrate social information despite interindividual differences in reward (Experiment 1)**

Witt, A., Toyokawa, W., Lala, K. N., Gaissmaier, W., & Wu, C. M. (2024). Humans flexibly integrate social information despite interindividual differences in reward. Proceedings of the National Academy of Sciences, 121(39), e2404928121. https://doi.org/10.1073/pnas.2404928121

2024 · peer-reviewed journal · [DOI: 10.1073/pnas.2404928121](https://doi.org/10.1073/pnas.2404928121)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 1

Studies in this paper: Study 1 · [Study 2](witt2024b.md) · [Study 3](witt2024c.md)

Tags: Wilson–Collins validated (simulation, parameter and model recovery, posterior predictive checks), online, Healthy adults, Psychology

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Research question (LLM generated):** Whether and how people use social information from group members whose reward functions are similar to but not identical with their own (social correlations r = 0.6), and which model of social information integration best explains their choices.

**Study focus (LLM generated):** How people use observed choices and outcomes of other people when the demonstrators' reward functions are similar to, but not identical with, their own. The paper introduces a 'socially correlated bandit' in which each of four group members searches their own reward grid, and the grids are positively correlated with one another (r = 0.6 plus or minus 0.05), so that exact imitation is informative but not optimal. Experiment 1 asks whether people use social information at all in this setting, and at which stage of the individual decision-making circuit (policy, value function, or reward generalization) that information enters.

**Task description:** Four real participants simultaneously searched their own 11x11 grid ('alien ocean') for high-reward tiles ('salt samples') over 8 rounds of 14 clicks, with rewards spatially correlated within a grid and positively correlated across the four grids (r = 0.6 plus or minus 0.05). In Experiment 1 every round was a group round: each participant permanently saw the other three participants' grids with their chosen tiles and the rewards they obtained, updated simultaneously after all four had chosen.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | other group members' tile choices and obtained rewards (social), alongside own reward outcomes (individual) |
| Target (learns about) | world; the reward function over one's own correlated search grid |
| f, model | Gaussian process |
| θ, parameters | λ (RBF length-scale / generalization), β (uncertainty-directed exploration), τ (softmax temperature), epsilon_soc (social noise on social observations) |
| Y, fit to | choice behavior (trial-by-trial tile selections) |

## Computational level

**Players:** Multi-agent (groups of four real co-participants), symmetric; each participant is simultaneously an actor and an observed demonstrator for the other three. No communication, no role asymmetry, no competition for resources.

**Agent constellation:** Group

**Topic (LLM generated):** Learning strategies, modalities and selection; Modulators and contexts of learning; Social exchange; Observational learning; Individual versus social learning trade-off; Exploration and exploitation; Collective foraging and resource sharing

**Agent goal:**

- Prediction: Predicting the reward of each tile on one's own 11x11 grid by Gaussian-process generalization from one's own and the other three members' observed choices and rewards, the latter treated as noisier (epsilon_soc).
- Evaluation: Assigning upper-confidence-bound values to tiles (posterior mean plus beta-weighted uncertainty) that combine individual and socially generalized reward estimates.
- Action / policy: Choosing which tile to click next (14 clicks per round) via a softmax over UCB values, trading off exploitation, uncertainty-directed exploration and use of others' high-reward locations.

**Partner type:** human (Three other real Prolific participants in a real-time group of four, whose chosen tiles and obtained rewards were displayed after every click.)

**Setting:** online

**Stimuli:** 11x11 grid of tiles with a color-coded reward scale ('salt concentration'), numeric reward feedback per click; in group rounds, three additional grids showing the other participants' selected tiles and their obtained rewards. Cover story: collecting salt samples on alien oceans as a team of scientists, each scientist interested in a different salt.

### Main results and effect sizes

- Average reward was above the chance level of 0.5 (t(127) = 59.8, d = 5.3, BF > 100).
- Average social search distance (Euclidean distance from another participant's tile at t-1) was below the value expected under random choice of 5.75 (t(127) = -29.4, d = 2.6, BF > 100), indicating choice clustering.
- Search distance decreased as one's OWN previous reward increased (Bayesian hierarchical regression, -6.95, 95% HDI [-7.24, -6.67]).
- Search distance also decreased as another participant's previous reward increased (-4.22 [-4.61, -3.88]), but significantly less strongly than for individual reward (difference 2.73 [2.63, 2.79]).
- Higher previous social reward increased the rate of exact imitation (search distance 0; 0.04, 95% CI [0.03, 0.05]) and, more strongly, the rate of 'innovation' (search distance 1, i.e. sampling a tile adjacent to another's choice; 0.08, 95% CI [0.06, 0.10]). Only the Social Generalization model predicts the stronger innovation effect.
- Hierarchical Bayesian model selection favored Social Generalization (protected exceedance probability pxp_SG approximately 0.98) over Asocial, Decision Biasing and Value Shaping. Mean out-of-sample nLL / pseudo-R-squared: AS 448.1 / 0.1576; DB 357.2 / 0.3268; VS 379.5 / 0.2845; SG 356.9 / 0.3273.
- In participants best fit by SG, generalization was narrower than the generating ground truth of lambda = 2 (lambda approximately 1.11; t(56) = -13.0, d = 1.7, BF > 100), directed exploration was lower than previously reported for individual learners in this task structure (beta approximately 0.33; t(56) = -9.4, d = 1.3, BF > 100), and social noise was higher than the value of 3.29 that was optimal in evolutionary simulations (epsilon_soc approximately 12.55; t(56) = 12.8, d = 1.7, BF > 100), i.e. participants under-used social information relative to optimal.
- Lower social noise (greater reliance on social information) went with lower directed exploration (Kendall r_tau = 0.29, BF = 28) and with higher mean reward (r_tau = -0.34, BF > 100).
- Evolutionary simulations in this task environment: every initial population, including those seeded without SG agents, converged to 100% SG agents after 500 generations; evolved SG parameters were lambda = 1.96, tau approximately 0.006, beta approximately 0.19, epsilon_soc approximately 3.2.

**Effect sizes:**

- Above-chance performance d = 5.3, BF > 100; clustering d = 2.6, BF > 100; regression coefficients with 95% HDIs: individual previous reward -6.95 [-7.24, -6.67], social previous reward -4.22 [-4.61, -3.88], difference 2.73 [2.63, 2.79]; imitation 0.04 [0.03, 0.05]; innovation 0.08 [0.06, 0.10]; lambda vs ground truth d = 1.7, BF > 100; beta vs prior literature d = 1.3, BF > 100; epsilon_soc vs simulated optimum d = 1.7, BF > 100; epsilon_soc-beta Kendall r_tau = 0.29, BF = 28; epsilon_soc-reward r_tau = -0.34, BF > 100; model comparison pxp_SG approximately 0.98; pseudo-R-squared SG 0.3273, DB 0.3268, VS 0.2845, AS 0.1576. No p-values reported here.

### Source and target

| Role | Coded value |
|---|---|
| Source type | other / group (the three other members of a four-person group of real, anonymous co-participants). A non-social source is present in parallel: Source type (non-social): self (one's own sampled tiles). [social] |
| Source content | joint of action/policy and outcome - participants see which tile each other member selected AND the numeric reward that member obtained. Value sensitivity of behavior shows the outcome component carries the learning signal. Parallel non-social content: outcome (own reward on own sampled tiles). [social] |
| Target type | world - the participant's own reward function over the 11x11 grid ('their own salt distribution'). The target is NOT a person: nothing is learned about the demonstrators' traits, skill or preferences, and the paper explicitly notes the task 'only maps to real-world scenarios in which it is not beneficial to learn about others' preferences'. [non-social] |
| Target content | outcome - the expected reward (and its uncertainty) associated with each tile of one's own grid. [non-social] |

## Algorithmic level

**Winning model:** Social Generalization (SG): GP-UCB with an RBF kernel in which social observations enter the Gaussian Process posterior but carry an extra noise term (lambda, beta, tau, epsilon_soc)

**Family:** Gaussian process

**Family, as the paper names it (from the paper):** Gaussian Process regression (RBF kernel) with upper confidence bound sampling and a softmax choice rule; the social variant adds an observation-noise term applied to social observations (sigma_e^2|x = sigma_e^2_ind + delta_soc(x) * sigma_e^2_soc)

**Class:** value generalization / function learning with uncertainty-directed exploration; social information integrated at the belief-formation stage rather than at the value or policy stage

**MB / MF / Bayesian:** Bayesian (Gaussian Process function learning with UCB exploration; not a model-free/model-based reinforcement learning dichotomy)

**Learning algorithm class (LLM generated):** Bayesian or probabilistic inference

**Parameters** ([S] marks a social parameter):

- lambda (generalization / RBF length-scale; approximately 1.11 in SG-best-fit participants); beta (uncertainty-directed exploration; approximately 0.33); tau (softmax temperature, random exploration; approximately 0.03); epsilon_soc [S] (social noise added to social observations; approximately 12.55). Non-winning models: gamma [S] (DB social mixing weight, bounded in [0,1]); alpha [S] (VS social bonus / prediction-error weight, bounded in [0,1]). Lower bounds were imposed on all social parameters to limit mimicry of the nested asocial model.

**Update rule (LLM generated):**

$$
m(x*|D_t) = K^_{*,t}(K_{t,t} + \sigma ^{2}_\epsilon  I)^{-1} y_t; v(x*|D_t) = K_{*,*} - K^_{*,t}(K_{t,t} + \sigma ^{2}_\epsilon  I)^{-1} K_{*,t} [2]; k_{RBF}(x,x) = exp(-x - x^{2} / 2\lambda ^{2}); UCB(x) = m(x|D_t) + \beta  \sqrt{}v(x|D_t) [3]; \pi (x) \propto  exp(UCB(x)/\tau ) [4]
$$

**Social term (LLM generated):**

```text
σ²_ε|x = σ²_ε, ind + δ_soc(x) · σ²_ε, soc [7]: 'social noise σ²_ε, soc is added to any social observations' entering the GP posterior, with δ_soc(x) indicating a social observation; ε_soc → 0 treats social information as equally reliable as individual information (Results, 'Social Generalization', p. 4)
```

**Social parameter(s):** epsilon_soc (social noise): an additional observation-noise term applied only to social observations in the Gaussian Process posterior. Higher values shrink social observations toward the prior mean and keep their posterior variance high, i.e. less reliance on social information; epsilon_soc = 0 makes social information as reliable as individual information (pure generalized imitation).

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| AS (Asocial baseline, GP-UCB) | Gaussian Process regression (RBF) + UCB + softmax | 3 | leave-one-round-out cross-validated out-of-sample log-likelihood; pseudo-R-squared 0.1576; mean nLL 448.1; hierarchical Bayesian model selection pxp |
| DB (Decision Biasing) | GP-UCB with frequency-based mixing of individual and social policies (pi = (1-gamma)*pi_ind + gamma*pi_soc, pi_soc(x) proportional to n_xsoc, t-1) | 4 | pseudo-R-squared 0.3268; mean nLL 357.2 |
| VS (Value Shaping, value-sensitive prediction-error version) | GP-UCB with social prediction error on the value function (V(x) = V_x, ind + alpha*(V_x, soc - V_x, ind)) | 4 | pseudo-R-squared 0.2845; mean nLL 379.5 |
| SG (Social Generalization) | GP-UCB with social observations added to the GP posterior under an additional social noise term epsilon_soc | 4 | pseudo-R-squared 0.3273; mean nLL 356.9; pxp approximately 0.98 |
| Value-agnostic Value Shaping (variant, simulation only) | GP-UCB with V(x) = V_x, ind + alpha*n_xsoc, t-1 | 4 | simulation comparison only; canonical VS outperformed it (t(1998) = 8.4, d = 0.4, BF > 100) |
| Value-sensitive Decision Biasing (variant, simulation only) | GP-UCB with reward-weighted social policy | 4 | simulation comparison only; no difference from canonical DB (t(1998) = 0.3, d = 0.02, BF = 0.05) |
| Indiscriminate Social Generalization (edge case, epsilon_soc = 0) | SG with social information treated as equally reliable as individual information | 3 | simulation comparison only; discriminate SG better (t(1998) = 3.4, d = 0.2, BF = 18) |

**Comparison metric:** Leave-one-round-out cross-validated maximum-likelihood estimation; summed out-of-sample negative log-likelihood used as an approximation of model evidence, entered into hierarchical Bayesian model selection (Rigoux et al., 2014) yielding protected exceedance probabilities. Pseudo-R-squared reported relative to a random-choice model (1/121).

**Fitting method:** individual-level-fit (cross-validated MLE per participant, leave-one-round-out), then group-level hierarchical Bayesian model selection over the per-participant evidence approximations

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
- behavioral online study)

**Key regions:** N/A (no neuroimaging; behavioral online study)

### Peak coordinates (MNI)

N/A (no neuroimaging)

## Study methodology, limitations and future directions

**Field of study:** Psychology

**Method:** behavioral (online; recruited via Prolific, real-time four-person groups)

**Population:** healthy adults, general online population (Prolific) (mean 38.5 years plus or minus 12.7 SD; exact range not reported)

**Sample size:** N = 188 recruited; final N = 128 after excluding all groups containing a drop-out (mean age 38.5 plus or minus 12.7 SD; 44 female). 57 participants were best fit by SG (inferred from t(56) in the parameter tests). Groups of four.

**Publication type:** peer-reviewed journal

**Preregistered:** No

**Code / repository:** not reported

**Limitations (from the paper):**

- "this limits the scope of our current experiments to a spatial domain, whereas real-world social information may be conveyed on the basis of nonspatial features"
- "Therefore, we did not investigate effects of participant skill directly... it remains an open question how sensitive participants can be to others' perceived skill in this task, and in what way this would influence their decision-making"
- "we left group dynamics of exploration throughout the experiment largely unexplored"
- "the exact mechanism of this lowered exploration in a round-based task remains a subject for further research"
- "Our main experiments limited the environmental correlation to r = 0.6"
- "the threshold at which they stop relying on social information, whether they would over- or underweight social information before then, and how this could be influenced by the framing of the task, remains a question for further research"
- "in real life, we would expect to find some people with more similar tastes to us and others with more different tastes. How such varying correlations between participants would affect how social information is used remains an open question"
- "our task structure only maps to real-world scenarios in which it is not beneficial to learn about others' preferences"
- "Participants' natural skill at social learning may have been limited by the artificial experimental setting"
- "some social learning strategies, like copying the expert, were unavailable due to lack of information, potentially reducing participants' inclination to rely on social information overall"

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

- n_params in all_models_tested: MEDIUM - the paper never tabulates the number of free parameters; counts of 3 (AS: lambda, beta, tau) and 4 (each social model: + one social parameter) are inferred from the model equations, and the GP observation noise sigma_e^2 is not stated to be free or fixed. | Number of SG-best-fit participants (57): MEDIUM - inferred from the reported t(56) degrees of freedom rather than stated. | preregistered = No: MEDIUM - Exps. 1 and 1R are described as observational studies and only Exp. 2 is called 'a preregistered replication'; the absence of preregistration for Exp. 1 is implied rather than stated. | wc_rule8 = Partial: MEDIUM - model-predicted behavior (SI Fig. S14) was simulated from prior distributions, not from fitted parameters, so it validates qualitative signatures but is not a posterior predictive check. | population_age_range: MEDIUM - only mean and SD are reported, not a range. | model_class: MEDIUM - the paper does not use this label; it is my summary of the SG mechanism.

---

Study ID `c72bb99a740600288_s1` · [Open this study on the review website](../index.html#paper/witt2024a)
