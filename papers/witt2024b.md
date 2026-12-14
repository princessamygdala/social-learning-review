# Witt et al. (2024), Study 2 of 3

**Humans flexibly integrate social information despite interindividual differences in reward (Experiment 1R: low social correlation replication)**

Witt, A., Toyokawa, W., Lala, K. N., Gaissmaier, W., & Wu, C. M. (2024). Humans flexibly integrate social information despite interindividual differences in reward. Proceedings of the National Academy of Sciences, 121(39), e2404928121. https://doi.org/10.1073/pnas.2404928121

2024 · peer-reviewed journal · [DOI: 10.1073/pnas.2404928121](https://doi.org/10.1073/pnas.2404928121)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 1

Studies in this paper: [Study 1](witt2024a.md) · Study 2 · [Study 3](witt2024c.md)

Tags: Wilson–Collins validated (simulation, parameter and model recovery, posterior predictive checks), online, Healthy adults, Psychology

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Research question (LLM generated):** Whether participants' use of social information is sensitive to its actual relevance, that is, whether they stop relying on others' choices and outcomes when the social correlations between group members' rewards are minimal (r = 0.1) while instructions are unchanged.

**Study focus (LLM generated):** Whether people's use of social information is sensitive to how relevant that information actually is. Experiment 1R repeats Experiment 1 with identical task structure and identical instructions but lowers the correlation between group members' reward environments to r = 0.1 plus or minus 0.05, so that another person's outcomes carry almost no information about one's own grid. It functions as a control against the possibility that the Experiment 1 result was an artifact of instructions pushing participants to use social information indiscriminately.

**Task description:** Identical to Experiment 1 - four real participants each searched their own 11x11 reward grid over 8 group rounds of 14 clicks while permanently seeing the other three participants' chosen tiles and obtained rewards - except that the reward landscapes of the four group members were correlated at only r = 0.1 plus or minus 0.05 instead of r = 0.6. Instructions were unchanged from Experiment 1.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | other group members' tile choices and obtained rewards (social), alongside own reward outcomes (individual); social information is displayed but nearly uninformative |
| Target (learns about) | world; the reward function over one's own weakly correlated search grid |
| f, model | Gaussian process |
| θ, parameters | λ (generalization), β (uncertainty-directed exploration), τ (softmax temperature) |
| Y, fit to | choice behavior (trial-by-trial tile selections) |

## Computational level

**Players:** Multi-agent (groups of four real co-participants), symmetric; each participant is simultaneously an actor and an observed demonstrator. No communication.

**Agent constellation:** Group

**Topic (LLM generated):** Learning strategies, modalities and selection; Modulators and contexts of learning; Social exchange; Observational learning; Individual versus social learning trade-off; Exploration and exploitation; Collective foraging and resource sharing

**Agent goal:**

- Prediction: Predicting the reward of each tile on one's own grid by Gaussian-process generalization from own and others' observed choices and rewards, where others' information is nearly uninformative (r = 0.1).
- Evaluation: Assigning UCB values to tiles from individual (and, if used, socially generalized) reward estimates.
- Action / policy: Choosing which tile to click next via a softmax over UCB values; the question is whether the policy still draws on others' choices when their grids are barely correlated.

**Partner type:** human (Three other real Prolific participants in a real-time group of four, whose chosen tiles and obtained rewards were displayed after every click, but whose grids were correlated with the participant's at only r = 0.1.)

**Setting:** online

**Stimuli:** 11x11 grid of tiles with a color-coded reward scale, numeric reward feedback per click, plus three grids showing the other participants' choices and outcomes; 'alien ocean salt sampling' cover story.

### Main results and effect sizes

- With social correlations lowered to r = 0.1, the Asocial (GP-UCB) model became the dominant model in hierarchical Bayesian model selection (protected exceedance probability pxp_AS = 0.999), reversing the Experiment 1 result where SG won at pxp approximately 0.98.
- Among the minority of participants still best fit by SG (N = 33 of 156 per SI Fig. S6b), social noise was higher than in the high-correlation condition (epsilon_soc approximately 14.29 vs approximately 12.55 in Exp. 1; t(141) = 2.8, d = 0.6, BF = 7.1), i.e. even those participants relied on social information less than under r = 0.6.
- The authors read this as evidence that participants are sensitive to the relevance of social information rather than using it indiscriminately, and that the Experiment 1 result is not an artifact of the instructions.
- Complementary evolutionary simulations (SI Fig. S5) show SG has the best normative performance for social correlations down to r = 0.2 plus or minus 0.05, i.e. r = 0.1 sits below the range where social generalization pays.

**Effect sizes:**

- pxp_AS = 0.999; social noise comparison across correlation levels d = 0.6, BF = 7.1 (epsilon_soc approximately 14.29 at r = 0.1 vs approximately 12.55 at r = 0.6). No further effect sizes are reported for this experiment; it is described in one paragraph of the main text plus SI Fig. S6. No p-values reported here.

### Source and target

| Role | Coded value |
|---|---|
| Source type | other / group (the three other members of a four-person group of real, anonymous co-participants). Parallel non-social source: Source type (non-social): self (own sampled tiles). [social] |
| Source content | joint of action/policy and outcome (which tile each other member chose and the reward they obtained). Parallel non-social content: outcome (own reward). [social] |
| Target type | world - the participant's own reward function over the 11x11 grid. [non-social] |
| Target content | outcome - expected reward and its uncertainty for each tile of one's own grid. [non-social] |

## Algorithmic level

**Winning model:** AS (Asocial baseline): GP-UCB with an RBF kernel and softmax choice rule (lambda, beta, tau); no social parameter

**Family:** Gaussian process

**Family, as the paper names it (from the paper):** Gaussian Process regression (RBF kernel) with upper confidence bound sampling and a softmax choice rule

**Class:** value generalization / function learning with uncertainty-directed exploration; no integration of social information in the winning model

**MB / MF / Bayesian:** Bayesian (Gaussian Process function learning with UCB exploration)

**Learning algorithm class (LLM generated):** Bayesian or probabilistic inference

**Parameters** ([S] marks a social parameter):

- lambda (generalization / RBF length-scale); beta (uncertainty-directed exploration); tau (softmax temperature). Fitted mean values for the winning AS model in this experiment are not reported. For the SG subgroup: epsilon_soc [S] approximately 14.29. Social parameters of the non-winning models: gamma [S] (DB), alpha [S] (VS).

**Update rule (LLM generated):**

$$
m(x*|D_t) = K^_{*,t}(K_{t,t} + \sigma ^{2}_\epsilon  I)^{-1} y_t; v(x*|D_t) = K_{*,*} - K^_{*,t}(K_{t,t} + \sigma ^{2}_\epsilon  I)^{-1} K_{*,t} [2]; k_{RBF}(x,x) = exp(-x - x^{2} / 2\lambda ^{2}); UCB(x) = m(x|D_t) + \beta  \sqrt{}v(x|D_t) [3]; \pi (x) \propto  exp(UCB(x)/\tau ) [4]
$$

**Social term (LLM generated):**

```text
Winning AS model has no social term. In the runner-up SG model: σ²_ε|x = σ²_ε, ind + δ_soc(x) · σ²_ε, soc [7] (Results, 'Social Generalization', p. 4)
```

**Social parameter(s):** epsilon_soc (social noise) belongs to the non-winning SG model here; in the SG-best-fit subgroup it was approximately 14.29, higher than the approximately 12.55 seen at r = 0.6, indicating even weaker reliance on social information. The winning model for this experiment (AS) contains no social parameter.

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| AS (Asocial baseline, GP-UCB) | Gaussian Process regression (RBF) + UCB + softmax | 3 | hierarchical Bayesian model selection, protected exceedance probability = 0.999 (winner) |
| DB (Decision Biasing) | GP-UCB with frequency-based mixing of individual and social policies | 4 | pxp not separately reported; shown only in SI Fig. S6a |
| VS (Value Shaping, prediction-error version) | GP-UCB with social prediction error on the value function | 4 | pxp not separately reported; shown only in SI Fig. S6a |
| SG (Social Generalization) | GP-UCB with social observations added to the GP posterior under a social noise term epsilon_soc | 4 | pxp not separately reported; best fit for 33 of 156 participants per SI Fig. S6b |

**Comparison metric:** Leave-one-round-out cross-validated maximum-likelihood estimation; summed out-of-sample log-likelihood as an approximation of model evidence, entered into hierarchical Bayesian model selection (Rigoux et al., 2014) yielding protected exceedance probabilities.

**Fitting method:** individual-level-fit (cross-validated MLE per participant, leave-one-round-out), then group-level hierarchical Bayesian model selection

**Fitted data:** choice behavior (trial-by-trial tile selections)

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | Yes |
| 3. Simulate, simulate, simulate | Yes |
| 4. Fit the parameters | Yes |
| 5. Check parameter recovery | Partial |
| 6. Check model recovery | Partial |
| 7. Fit real data and compare models | Yes |
| 8. Validate the winning model | No |
| 9. Analyze the winning model | Partial |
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

**Population:** healthy adults, general online population (Prolific) (mean 36.9 years plus or minus 10.7 SD; exact range not reported)

**Sample size:** N = 200 recruited; final N = 156 after excluding all groups containing a drop-out (mean age 36.9 plus or minus 10.7 SD; 87 female). 33 of 156 were best fit by SG (SI Fig. S6b). Groups of four.

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Code / repository:** not reported

**Limitations (from the paper):**

- "the threshold at which they stop relying on social information, whether they would over- or underweight social information before then, and how this could be influenced by the framing of the task, remains a question for further research"
- "Our main experiments limited the environmental correlation to r = 0.6"
- "this limits the scope of our current experiments to a spatial domain, whereas real-world social information may be conveyed on the basis of nonspatial features"
- "Additionally, in real life, we would expect to find some people with more similar tastes to us and others with more different tastes. How such varying correlations between participants would affect how social information is used remains an open question"

**Future directions (from the paper):**

None recorded.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: partly; context: social |
| Algorithmic | general; source+target+context |
| Neural | no imaging |

## Fields flagged low or medium confidence

- wc_rule5 and wc_rule6 = Partial: MEDIUM - parameter recovery (SI Fig. S10) and the confusion/inversion matrices (SI Fig. S9) were computed from parameters fitted to Experiment 1 and Experiment 2 group rounds only; the same four models are used in Exp. 1R, so recovery is demonstrated for the model set but not under this experiment's low-correlation environments. | wc_rule9 = Partial: MEDIUM - the winning model here is AS and no AS parameter estimates are reported for Exp. 1R; the only parameter analysis given is of epsilon_soc in the non-winning SG subgroup. | wc_rule8 = No: HIGH - no validation of the winning model is reported for this experiment. | eligibility_flag: MEDIUM - a judgment call. The experiment is a social setting with social models fitted, but the winning model is asocial. | Sample size of the SG subgroup (N = 33): MEDIUM - read from the SI Fig. S6b axis label 'N=33/156', not from body text. | The t(141) = 2.8 statistic: LOW as reported in the main text; MEDIUM as I have interpreted it (a between-correlation comparison), which is inferred from SI Fig. S6b showing p = .005 between the r = 0.1 and r = 0.6 groups with N = 33/156 and N = 110/260. | preregistered = Not reported: MEDIUM - Exps. 1 and 1R are called observational studies; only Exp. 2 is described as preregistered, and no preregistration is claimed or denied for 1R.

---

Study ID `c72bb99a740600288_s2` · [Open this study on the review website](../index.html#paper/witt2024b)
