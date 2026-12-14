# Westhoff et al. (2020), Study 1 of 2

**Developmental asymmetries in learning to adjust to cooperative and uncooperative environments**

Westhoff, B., Molleman, L., Viding, E., van den Bos, W., & van Duijvenvoorde, A. C. K. (2020). Developmental asymmetries in learning to adjust to cooperative and uncooperative environments. *Scientific Reports*, *10*, 21761. https://doi.org/10.1038/s41598-020-78546-1

2020 · peer-reviewed journal · [DOI: 10.1038/s41598-020-78546-1](https://doi.org/10.1038/s41598-020-78546-1)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 2

Studies in this paper: Study 1 · [Study 2](westhoff2020b.md)

Tags: Wilson–Collins validated (simulation, parameter and model recovery, posterior predictive checks), online, Children, Behavioral economics / Economics

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Development in this kind of social learning is asymmetric: children already withhold trust where it would be exploited, while the capacity to extend trust where it will be repaid keeps improving into adulthood. The improvement is partly accounted for by a declining aversion to ending up worse off than a partner, so what develops is less the detection of untrustworthiness than the willingness to accept a possible disadvantage in order to gain.

**Research question (LLM generated):** How the ability to adjust trust to cooperative versus uncooperative social environments changes between childhood and adulthood.

**Study focus (LLM generated):** learning to adjust trust to cooperative vs uncooperative social environments across development

**Task description:** Participants aged 8-23 played 30 one-shot Trust Games, each with a new anonymous age-matched peer drawn from one of two color-cued environments in which 73% vs 27% of players were trustworthy, choosing to trust or withhold trust and then seeing the partner's choice and both payoffs (points convertible to lottery tickets for both parties). Over trials they had to learn which environment was the trustworthy one and direct their trust accordingly.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Other (anonymous peers); their cooperative/uncooperative choices (X or Y) in economic games |
| Target (learns about) | Group; cooperativeness/trustworthiness of two social environments |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | λ_0 (initial learning rate), τ (learning-rate decay), θ (decision sensitivity); α, β (inequality aversion) and p_0 fixed at cohort means |
| θ, social parameter | alpha |
| Y, fit to | Choice behavior |

## Computational level

**Players:** Single agent (participant), multi-target (anonymous age-matched peers from two social environments, 15 per environment)

**Agent constellation:** Group [medium confidence] (Each trial is structurally a two-player economic game (Trust Game or Coordination Game), but the partner is a different anonymous age-matched peer drawn from a pool of 15 per social environment on each round; participants learn about the cooperativeness of the environment/population rather than tracking one persistent partner, so coded as Group (multi-partner rounds) rather than Dyadic-interactive.)

**Topic (LLM generated):** Mentalizing and social inference; Social exchange; Trust and trustworthiness; Reciprocity; Fairness and inequity

**Agent goal:**

- Prediction: Predicting whether the next partner from a given color-cued environment will choose X (reciprocate trust) or Y (defect); this expectation p is updated by a prediction error with learning rate lambda.
- Evaluation: Converting the monetary payoffs of each outcome into a subjective value using Fehr-Schmidt inequality-aversion weights, which is what makes trusting aversive for participants high in disadvantageous inequality aversion.
- Action / policy: Choosing on each trial whether to trust (A) or withhold trust (B) from the current partner, and directing trust toward the trustworthy environment over trials.

**Partner type:** human (Real age-matched peers from a separate high-school and adult pre-test sample; their pre-recorded choices were replayed and the combined choices determined real point payoffs for both the participant and the matched pre-test partner.)

**Setting:** lab

**Stimuli:** Abstract payoff matrices (dot representations of points), color-coded environment indicators for other players

### Main results and effect sizes

- The Trust Game (N = 244 of a cross-sectional sample aged 8 to 23) had participants play 30 one-shot trials, each with a new anonymous player drawn from a Cooperative environment (73% of members chose the cooperative option) or an Uncooperative one (27%), with the other players' choices taken from a genuine pre-test so outcomes had real consequences for both sides
- Learning to adjust was asymmetric across development: participants differentiated the two environments more with age (environment x age B = -0.307; environment x age quadratic B = 0.205, P = 0.015), but this came almost entirely from learning to trust the Trustworthy environment, which improved rapidly into mid-adolescence (age linear B = -0.384, P = 0.006; quadratic B = 0.316, P = 0.020), while withholding trust from the Untrustworthy environment improved only slightly and monotonically (B = 0.233, P = 0.031)
- Of the three candidate mechanisms, only social preferences changed with age: disadvantageous inequality aversion declined (age linear B = -0.098, beta = -0.308, 95% CI [-0.139, -0.057]), whereas advantageous inequality aversion did not (P = 0.133), nor did prior expectations of others' trustworthiness (P = 0.209)
- Greater disadvantageous inequality aversion predicted fewer trusting choices (B = 0.215, P = 0.012), and a mediation analysis showed the age-related improvement in adjusting to the Trustworthy environment was partly explained by declining disadvantageous inequality aversion (direct effect beta = 0.172, P = 0.026; indirect effect = 0.057, SE = 0.026, 95% CI [0.011, 0.113]), while prior expectations were unrelated to choices in either game
- Reinforcement-learning models extended with measured social preferences and exponentially decaying learning rates fit better than models without either, confirming that social preferences enter through a subjective transformation of expected payoffs rather than through the learning process itself
- Learning rates revealed a further developmental difference: in the 8-11 year olds the estimated rate was constant across the game, so the youngest participants were still updating their expectations in the final trials, whereas in the older cohorts learning rates started near 1 and decayed rapidly, so expectations formed early and then stabilized

**Effect sizes:**

- environment x age B = -0.307; environment x age quadratic B = 0.205, P = 0.015; age linear B = -0.384, P = 0.006; quadratic B = 0.316, P = 0.020; B = 0.233, P = 0.031; age linear B = -0.098, beta = -0.308, 95% CI [-0.139, -0.057]; B = 0.215, P = 0.012; direct effect beta = 0.172, P = 0.026; indirect effect = 0.057, SE = 0.026, 95% CI [0.011, 0.113]

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (anonymous age-matched peers from two environments) [social] |
| Source content | action/policy (choice X or Y by interaction partners) [social] |
| Target type | group (social environment -- Trustworthy vs. Untrustworthy; Friendly vs. Unfriendly) [social] |
| Target content | state (mental state; cooperativeness/trustworthiness of the environment) [social] |

## Algorithmic level

**Winning model:** Reinforcement-learning model of expectation updating extended with social preferences (inequality aversion transforming expected payoffs) AND exponentially decaying learning rates; lowest summed BIC of the four variants; learning rates lambda estimated by maximum likelihood per age cohort and per game, with the strongest early updating in younger cohorts

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Rescorla-Wagner

**Class:** Prediction error learning

**MB / MF / Bayesian:** MF

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- lambda_0: initial learning rate (bounded 0-1) -- Trust Game values by cohort: 8-11: 0.12, 12-14: 0.82, 15-18: 1.00, 19-23: 0.96; Coordination Game: 8-11: 0.67, 12-14: 0.61, 15-18: 1.00, 19-23: 1.00
- tau: decay rate for learning rate (bounded 0-5) -- Trust Game: 8-11: 0.00, 12-14: 1.27, 15-18: 5.00, 19-23: 5.00; Coordination Game: 8-11: 1.94, 12-14: 1.31, 15-18: 5.00, 19-23: 5.00
- theta: decision sensitivity (bounded 0-5) -- Trust Game: 8-11: 0.15, 12-14: 0.12, 15-18: 0.23, 19-23: 0.24; Coordination Game: 8-11: 0.63, 12-14: 0.46, 15-18: 0.53, 19-23: 0.69
- alpha [S]: disadvantageous inequality aversion (transformed from UG indifference points, fixed at cohort mean)
- beta [S]: advantageous inequality aversion (transformed from DG indifference points, fixed at cohort mean; Coordination Game only)
- prior: initial expectation p_0 (fixed at cohort mean prior)

**Update rule (LLM generated):**

```text
p_{t+1} = p_t + λ · PE, where PE = p − choice of other (1 if X, 0 otherwise) ('Computational modelling', Methods, Sci Rep 10:21761, p. 12); learning rate decays over trials as λ_t = λ_0 · r^{−τ}, where r denotes the trial number (p. 12)
```

**Social term (LLM generated):**

```text
Trust Game: expected payoffs w_{A, t} = p_t · a + (1 − p_t) · b and w_{B, t} = p_t · c + (1 − p_t) · d, with option A penalized by disadvantageous inequality aversion α: w_A = p · a + (1 − p_t) · [ b − α · (b′ − b) ] ('As for option B the payoffs for both partners are always equal, w_B is unaffected by social preferences'); Pr(A) = [1 + e^{−θ(w_A − w_B)}]^{−1}; initial p_0 set to the cohort mean prior expectation (Methods, p. 12)
```

**Social parameter(s):** alpha (disadvantageous inequality aversion) and beta (advantageous inequality aversion) -- Fehr-Schmidt social preference parameters that modulate the subjective valuation of payoffs, capturing how much participants weight unequal outcomes. These are measured externally (UG, DG) and fixed in the RL model, not freely estimated.

**Social parameter, fitted value:** alpha

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| Basic RL | Rescorla-Wagner | 2 | BIC |
| RL + decay | Rescorla-Wagner | 3 | BIC |
| RL + social preferences (SP) | Rescorla-Wagner | 2 | BIC |
| RL + SP + decay | Rescorla-Wagner | 3 | BIC |

**Comparison metric:** BIC (summed across age cohorts)

**Fitting method:** Group-level fit (data pooled per age cohort; MLE)

**Fitted data:** Choice behavior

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
| 8. Validate the winning model | Partial |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | Yes |

## Implementation level

**fMRI model type:** none

**Analysis type:** N/A

### Peak coordinates (MNI)

N/A (no neuroimaging)

## Study methodology, limitations and future directions

**Study design:** mixed (social environment cooperativeness (cooperative vs uncooperative others in Trust and Coordination games), crossed with cross-sectional age (8-23 years))

**Field of study:** Behavioral economics / Economics

**Method:** Behavioral (online economic games administered in school/university settings)

**Population:** children (8–23)

**Sample size:** N = 244 analyzed (final sample 245 of 269 recruited: 20 excluded for technical loss of learning data, 4 for other reasons; ages 8-23, 58.4% female; cohorts 8-11 n=54, 12-14 n=73, 15-18 n=57, 19-23 n=61); SHARES participants with _s2 (order counterbalanced)

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Role of modeling:** mediator / correlate (RL learning rates were fit per age cohort and game (older cohorts showed stronger learning-rate decay), and disadvantageous inequality aversion decreased with age and mediated the age-related increase in cooperative adjustment.)

**Code / repository:** not reported

**Limitations (from the paper):**

- Cross-sectional design, as longitudinal studies are necessary to identify developmental patterns
- controlled social environments are less complex than real-life social interactions
- prior expectations were stated rather than revealed preferences
- adult participants mainly recruited through university advertisements limiting representativeness
- limited number of observations for individual-level model fitting
- participants given prior information about different environments rather than needing to discover base rates independently

**Future directions (from the paper):**

- Future work should explore whether other factors underlie the age-related changes in social preferences and their mediating effects on cooperative (adjusting) behaviors.
- Future studies are necessary to further disentangle whether such self-regulatory behaviors drive the development of social preferences and their influence on cooperative behaviors ... whether strengthening self-regulatory processes is a promising pathway for stimulating cooperative behavior in young people.
- Whether fast-updating better fits children's and adolescents' experienced social environments is an interesting question for future studies.
- Future studies, e.g., field studies or studies using virtual reality, could aim to further approach the complexity of real-life social interactions, while retaining experimental control.
- Future studies will need to assess whether our developmental findings hold in settings where participants need to figure out base rates of cooperativeness and exploitation on their own.
- A final limitation of the current study is its cross-sectional design, as longitudinal studies are necessary to identify developmental patterns.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: social; context: partly |
| Algorithmic | structural; source+target+context |
| Neural | no imaging |

## Fields flagged low or medium confidence

- model_params confidence: HIGH for parameter values (Table S7); MEDIUM for social preference parameter values (alpha, beta transformed values shown in Figure S4 but exact cohort means not tabulated)
- wc_5 (parameter recovery): MEDIUM -- supplement describes model recovery (correct model identified) but does not clearly report parameter-level recovery (generating vs. recovered parameter correlations)

---

Study ID `ab89196503af91f3e_s1` · [Open this study on the review website](../index.html#paper/westhoff2020a)
