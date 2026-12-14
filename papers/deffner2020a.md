# Deffner et al. (2020)

**Dynamic social learning in temporally and spatially variable environments**

Deffner, D., Kleinow, V., & McElreath, R. (2020). Dynamic social learning in temporally and spatially variable environments. *Royal Society Open Science*, *7*, 200734. https://doi.org/10.1098/rsos.200734

2020 · peer-reviewed journal · [DOI: 10.1098/rsos.200734](https://doi.org/10.1098/rsos.200734) · [code/repository](https://github.com/DominikDeffner/Dynamic-Social-Learning)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 1

Tags: Wilson–Collins validated (simulation, parameter and model recovery, posterior predictive checks), preregistered, code available, behavioral, Healthy adults, Neuroscience

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** The account that best described behavior is one in which reliance on social information is not a fixed disposition but shifts over the course of learning and after environmental change, with weight given both to what is common and to who is experienced. Social learning strategies are better treated as states that vary with circumstances than as stable individual types.

**Research question (LLM generated):** How people combine their own experience with what others are doing when the environment changes both over time and across locations.

**Study focus (LLM generated):** Social learning strategies (conformist and experience-biased) in dynamic environments with spatial and temporal variation; how individuals combine individual and social information after migration and environmental change.

**Task description:** Groups of four participants played a four-armed bandit task ("farming game") over 100 rounds, choosing among four crops to maximize points. Participants periodically migrated between two regions (spatial change) and experienced temporal changes in which option was optimal, with access to group members' previous choices and experience levels via mouselab.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | group; others' choices and experience levels in current region |
| Target (learns about) | world; which of four options yields optimal payoff in current environment |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | sigma_tmin, sigma_tmax, kappa_tmin, kappa_tmax, f_tmin, f_tmax, beta_tmin, beta_tmax, lambda_tmin, lambda_tmax, phi_tmin, phi_tmax (individual level; plus population-level δ step vectors) |
| θ, social parameter | σ |
| Y, fit to | Choice behavior |

## Computational level

**Players:** Multi-agent (groups of 4, two groups per session), symmetric within group; migration between groups every 5 rounds.

**Agent constellation:** Group (Groups of 4 participants played simultaneously with access to each other's choices/experience via mouselab; migration between 2 groups is a periodic reshuffling of group membership, not an explicit modeled network/graph, so Group fits better than Network.)

**Topic (LLM generated):** Learning strategies, modalities and selection; Norms, conformity and collective influence; Groups, identity and social structure; Copy strategies; Individual versus social learning trade-off; Conformity and majority influence; Cultural transmission

**Agent goal:**

- Prediction: Predicting which of four crops currently yields the highest average payoff in the region the participant is currently in, given that the optimum differs across regions and changes between phases.
- Evaluation: Updating attraction/value scores for each of the four crops from one's own experienced payoffs (experience-weighted attraction learning).
- Action / policy: Choosing a crop each round, and choosing a learning strategy: how heavily to weight social information, whether to follow the majority choice, and whether to bias copying toward more experienced group members.

**Partner type:** human (Real, anonymous co-participants: two groups of four per session, with one member migrating between groups every five rounds; no deception was used.)

**Setting:** lab

**Stimuli:** Four crop options (wheat, potatoes, corn, rice), numerical payoff feedback, social information boxes showing others' choices and experience levels.

**Keywords:** social learning, cultural evolution, computational modelling, collective behaviour, decision-making

### Main results and effect sizes

- Participants learned the locally optimal crop both after migration into a new region and after temporal environmental change; in the first round after migration performance was already well above the 25% chance level, apparently supported by copying residents
- Temporal changes initially produced below-chance performance (individuals continued their previous choice), whereas migration-related drops were smaller because resident social information buffered them
- The individual-learning control group (n = 37) learned more slowly and showed no clear difference between spatial and temporal changes, indicating the pattern is driven by the social environment
- Social information use was high: participants viewed 75-90% of choice boxes and 50-65% of experience boxes, with more search around migration and temporal change events ("copy-when-uncertain")
- Baseline multi-level EWA posterior means (89% HPDI): weight of social learning σ = 0.29 [0.27-0.32]; conformity exponent f = 3.30 [2.21-4.35]; experience bias β = 0.50 [0.10-0.96]; weight of experience bias κ = 0.21 [0.07-0.36]; updating rate ϕ = 0.72 [0.64-0.79]; inverse exploration rate λ = 0.13 [0.12-0.14]
- Individual differences in strategy predicted payoffs: σ (r = 0.35 [0.29-0.41]), ϕ (r = 0.18 [0.13-0.24]) and λ (r = 0.27 [0.16-0.37]) correlated positively with total points; κ (r = 0.05), f (r = 0.01) and β (r = 0.07) did not
- Contrast analysis: participants relied substantially more on social learning and were more conformist in the first five rounds after spatial than after temporal changes (posterior for f after spatial change lay entirely above 1; after temporal change substantial mass at or below 1); only 31% of group members chose the optimal option in the first five rounds after a temporal change versus 53% after a spatial change
- No distinct spatial-versus-temporal difference in experience bias β or in the relative weight κ of experience versus frequency information
- Time-varying (monotonic-effects) model: social learning weight was highest immediately after migration (σ ≈ 0.55), halved after about five rounds and eventually fell below 0.2, with large inter-individual variability; conformity and the tendency to copy more experienced members both declined over time; the updating rate ϕ declined and participants became less exploratory (higher λ) with time in a region
- Gaussian-process versions, which make no assumption about functional form, reproduced these dynamics (social information use highest at the start, dropping sharply in the first rounds; conformity peaking after migration then remaining relatively high)
- Post hoc agent-based simulations from the fitted posteriors learned considerably more slowly than the human participants, indicating the EWA model omits cognitive features of real learners (e.g. categorical use of the instruction that exactly one option is optimal)

**Effect sizes:**

- No d, η² or BF reported. Bayesian posterior means with 89% HPDIs for EWA parameters (σ = 0.29 [0.27-0.32]; κ = 0.21 [0.07-0.36]; f = 3.30 [2.21-4.35]; β = 0.50 [0.10-0.96]; λ = 0.13 [0.12-0.14]; ϕ = 0.72 [0.64-0.79]) and parameter-payoff correlations across individuals: r_σ, Pay = 0.35 [0.29-0.41]; r_ϕ, Pay = 0.18 [0.13-0.24]; r_λ, Pay = 0.27 [0.16-0.37]; r_κ, Pay = 0.05 [-0.09-0.19]; r_f, Pay = 0.01 [-0.19-0.20]; r_β, Pay = 0.07 [-0.13-0.26].

### Source and target

| Role | Coded value |
|---|---|
| Source type | group (other group members) [social] |
| Source content | action/policy (others' choices) + state (others' experience levels) [social] |
| Target type | world (which crop/option is optimal) [non-social] |
| Target content | outcome (optimal payoff option in current environment) [non-social] |

## Algorithmic level

**Winning model:** Multi-level EWA with time-varying parameters (monotonic effects variant): A_{i, j, t+1} = (1-ϕ_j)A_{i, j, t} + ϕ_j π_{i, j, t}; choice = (1-σ_j)P_A + σ_j[(1-κ_j)P_C + κ_j P_E]; conformity via f_j exponent; experience bias via β_j; time-varying σ, f, β, κ, ϕ, λ via monotonic effects or Gaussian processes.

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** EWA

**Class:** Prediction error learning + frequency-dependent (conformist) and experience-biased social learning

**MB / MF / Bayesian:** MF

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- σ [S]: weight of social vs. individual learning (0→1); mean = 0.29
- κ [S]: weight of experience bias vs. frequency bias (0→1); mean = 0.21
- f [S]: conformity exponent (0→∞); mean = 3.30
- β [S]: experience bias strength/direction (−∞→∞); mean = 0.50
- λ: inverse exploration rate / inverse temperature (0→∞); mean = 0.13
- ϕ: updating/learning rate (0→1); mean = 0.72
- In monotonic model: additional δ parameters for time steps, σ_tmin, σ_tmax per individual
- In GP model: η², ρ², σ² covariance parameters

**Update rule (LLM generated):**

```text
Eq. (2.1), Methods 2.7.1 'Experience-weighted attraction models' (p. 5): A_{i, j, t+1} = (1 − ϕ_j) A_{i, j, t} + ϕ_j π_{i, j, t} [attraction A of option i for actor j; π = experienced payoff; ϕ_j = weight of recent experience]; asocial choice Eq. (2.3): P_{A, i, j, t+1} = exp(λ_j A_{i, j, t}) / Σ_{m=1}^{4} exp(λ_j A_{m, j, t})
```

**Social term (LLM generated):**

```text
Eq. (2.2), Methods 2.7.1 (p. 5): P(i | A_{i, j, t}, θ_j)_{t+1} = (1 − σ_j) P_{A, i, j, t+1} + σ_j P_{S, i, j, t+1}; Eq. (2.4): P_{S, i, j, t+1} = (1 − κ_j) P_{C, i, j, t+1} + κ_j P_{E, i, j, t+1}; Eq. (2.5) conformist: P_{C, i, j, t+1} = n_{i, t}^{f_j} / Σ_{m=1}^{4} n_{m, t}^{f_j}; Eq. (2.6) experience bias: P_{E, i, j, t+1} = Σ_{k=1}^{n_{i, t}} exp(β_j E_{k, t}) / Σ_{m=1}^{4} Σ_{k=1}^{n_{m, t}} exp(β_j E_{k, t}); time-varying σ Eq. (2.7): σ_{j, ℓ} = σ_{tmin, j} − (σ_{tmin, j} − σ_{tmax, j}) Σ_{m=0}^{ℓ−1} δ_m
```

**Social parameter(s):** σ (weight of social learning), κ (experience vs. frequency bias weight), f (conformity exponent), β (experience bias) -- all four govern how social information from group members is weighted and combined.

**Social parameter, fitted value:** σ = 0.29

### Model comparison

- Baseline multi-level EWA (constant parameters): 6 participant-level params (σ, κ, f, β, λ, ϕ) + multi-level structure
- metric: Bayesian posterior (MCMC/Stan)
- Multi-level EWA with monotonic time-varying effects: same params with time-varying extensions
- metric: Bayesian posterior
- Multi-level EWA with Gaussian process time-varying effects: same params with GP extensions
- metric: Bayesian posterior
- Spatial vs temporal contrast model (indicator/dummy variables for first 5 rounds after each change type)
- Note: No formal model comparison metric (BIC/AIC/WAIC) is reported between these model variants. The authors treat them as complementary analyses rather than competing models.

**Comparison metric:** No formal model comparison metric reported between model variants. All models fitted via Bayesian MCMC (Stan/HMC). Convergence assessed via Gelman-Rubin R-hat ≤ 1.01, >1000 effective samples.

**Fitting method:** Individual-level fit (multi-level Bayesian with participant-specific varying effects estimated via HMC in Stan)

**Fitted data:** Choice behavior

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | Partial |
| 3. Simulate, simulate, simulate | Yes |
| 4. Fit the parameters | Yes |
| 5. Check parameter recovery | Yes |
| 6. Check model recovery | No |
| 7. Fit real data and compare models | No |
| 8. Validate the winning model | Partial |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | Yes |

## Study methodology, limitations and future directions

**Study design:** experiment (spatial change (migration) vs temporal environmental change; expertise gradient in 4-armed bandit microsociety)

**Field of study:** Neuroscience

**Method:** behavioral (laboratory, oTree platform)

**Population:** healthy adults (M=30.2)

**Sample size:** N = 237 (200 social learning experiment [127 women, 73 men; mean age 30.2, SD 11.8]; 37 individual learning control [18 women, 19 men; mean age 29.9, SD 13.8]); 25 sessions of 8 participants each for the social condition.

**Publication type:** peer-reviewed journal

**Preregistered:** Yes (https://osf.io/a5bkg/)

**Role of modeling:** outcome / biomarker (EWA parameters were contrasted between change types; reliance on social learning (sigma) and conformity (f) were substantially higher after spatial than temporal changes, consistent with adaptive predictions.)

**Code / repository:** [https://github.com/DominikDeffner/Dynamic-Social-Learning](https://github.com/DominikDeffner/Dynamic-Social-Learning)

**Limitations (from the paper):**

- "Simulated agents showed similar overall patterns of behaviour but learned much slower than real human participants"
- "our model is most definitely missing some important cognitive detail typical of real human participants"
- "the way our model estimates time-varying learning parameters through monotonic effects and Gaussian processes is purely stochastic, i.e. relying on statistical associations, and not mechanistic, i.e. grounded in cognitive processing"
- WEIRD sample -- "participants in our study were also predominantly Western, relatively educated, and from an industrialized, rich, and democratic country"
- "Experiments are gross simplifications of reality.

**Future directions (from the paper):**

- Analyzing full search strategies using for instance information foraging models would be a fruitful avenue for future research.
- This prediction could be tested by comparing social learning in similar communities that are characterized by more or less spatial structure and/or different rates of temporal environmental change.
- Future experiments could test this idea by implementing a learning cost or forcing participants to either learn or exploit a known option in every given trial.
- Implementing more realistic individual learning models from computational neuroscience based on, for example, variational inference could be fruitful avenues for future research.
- Developing a formal framework for licensed transfers of causal effects to new populations for cross-cultural generalizability would be a major advance.
- To understand how culture evolved and how it facilitates flexible human adaptation, we need to develop more formal theory and empirical tests of the mechanisms underlying cultural evolution in highly dynamic scenarios.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: none; context: social |
| Algorithmic | parametric; source+target+context |
| Neural | no imaging |

## Fields flagged low or medium confidence

- model_comparison_metric (LOW -- no formal comparison metric between model variants); all_models_tested n_params (MEDIUM -- exact parameter counts for time-varying extensions not enumerated); effect_size for spatial vs temporal contrast (MEDIUM -- posterior distributions shown in figures but exact summary statistics for contrasts not reported in text)

## Task figure

![Task figure](../task_figures/a49c01d79541cb445.jpg)

Automatically extracted from the paper PDF: the largest image on the page carrying the Figure 1 caption. Occasionally this is the wrong panel.

---

Study ID `a49c01d79541cb445_s1` · [Open this study on the review website](../index.html#paper/deffner2020a)
