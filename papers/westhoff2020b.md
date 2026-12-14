# Westhoff et al. (2020), Study 2 of 2

**Developmental asymmetries in learning to adjust to cooperative and uncooperative environments**

Westhoff, B., Molleman, L., Viding, E., van den Bos, W., & van Duijvenvoorde, A. C. K. (2020). Developmental asymmetries in learning to adjust to cooperative and uncooperative environments. *Scientific Reports*, *10*, 21761. https://doi.org/10.1038/s41598-020-78546-1

2020 · peer-reviewed journal · [DOI: 10.1038/s41598-020-78546-1](https://doi.org/10.1038/s41598-020-78546-1)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 2

Studies in this paper: [Study 1](westhoff2020a.md) · Study 2

Tags: Wilson–Collins validated (simulation, parameter and model recovery, posterior predictive checks), online, Children, Behavioral economics / Economics

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** The same asymmetry appears in coordination: adjusting to the friendly environment improves with age while adjustment to the unfriendly one is largely in place early. Together with the trust results this suggests that age differences in social learning reflect changing social preferences that gate what people are willing to act on, alongside expectations that stabilize earlier in older participants than in children.

**Research question (LLM generated):** How learning to coordinate with friendly versus unfriendly peers changes across development when matching the partner means accepting either an advantage or a disadvantage.

**Study focus (LLM generated):** learning to coordinate with friendly vs unfriendly social environments across development (acceptance of advantage vs disadvantage)

**Task description:** The same participants played 30 one-shot Coordination Games, each with a new anonymous age-matched peer from a Friendly or Unfriendly environment (73% vs 27% choosing X), where payoffs were maximized by matching the partner's choice, requiring acceptance of a disadvantage with Unfriendly partners and of an advantage with Friendly partners. Over trials they had to learn each environment's typical behavior and coordinate accordingly.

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

**Agent constellation:** Group

**Topic (LLM generated):** Social exchange; Norms, conformity and collective influence; Cooperation, collaboration and coordination; Fairness and inequity; Norm learning [medium confidence]

**Agent goal:**

- Prediction: Predicting whether the next partner from a given environment will choose X or Y, so that the participant's own choice can be matched to it.
- Evaluation: Valuing the coordinated outcomes under advantageous and disadvantageous inequality aversion, which determines whether accepting a disadvantage (with Unfriendly partners) is subjectively worth its monetary gain.
- Action / policy: Choosing A or B on each trial so as to match the current partner's expected choice.

**Partner type:** human (Pre-recorded choices of real age-matched peers from the pre-test sample, with real point consequences for the matched pre-test partner.)

**Setting:** lab

**Stimuli:** Abstract payoff matrices (dot representations of points), color-coded environment indicators for other players

### Main results and effect sizes

- The Coordination Game (N = 202) used the same 30 one-shot structure with the same two social environments, but here participants maximized earnings by matching their partner's choice, accepting a disadvantage against the Unfriendly environment and an advantage against the Friendly environment, so both advantageous and disadvantageous inequality aversion could bear on the decision
- The same asymmetry appeared: differentiation between environments increased with age (environment x age B = -0.458), driven entirely by learning to accept a disadvantage when coordinating with the Unfriendly environment (age linear B = -0.446), while accepting an advantage from the Friendly environment did not change with age because participants of every cohort adjusted quickly to it
- Both social preferences related to choices here, greater disadvantageous inequality aversion predicting fewer choices to accept a disadvantage (B = 0.134, P = 0.048) and greater advantageous inequality aversion predicting more (B = 0.172, P = 0.009)
- Mediation reproduced the Trust Game result: the age-related improvement in coordinating with the Unfriendly environment (direct effect beta = 0.374) was partly explained by declining disadvantageous inequality aversion (indirect effect = 0.042, SE = 0.020, 95% CI [0.005, 0.083]), and this partial mediation did not hold when advantageous inequality aversion was added as a second mediator
- Model comparison again favored reinforcement learning extended with social preferences and decaying learning rates, with older participants showing the strongest decay in learning rates over trials and younger cohorts updating expectations more throughout
- Taken with the Trust Game, the paper's finding is that adjusting to environments requiring uncooperative behavior is in place from a young age while adjusting to environments requiring cooperative behavior develops through adolescence, and that this asymmetry is driven by waning aversion to being worse off than others rather than by changing prior expectations

**Effect sizes:**

- environment x age B = -0.458; age linear B = -0.446; B = 0.134, P = 0.048; B = 0.172, P = 0.009; direct effect beta = 0.374; indirect effect = 0.042, SE = 0.020, 95% CI [0.005, 0.083]

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (anonymous age-matched peers from two environments) [social] |
| Source content | action/policy (choice X or Y by interaction partners) [social] |
| Target type | group (social environment -- Trustworthy vs. Untrustworthy; Friendly vs. Unfriendly) [social] |
| Target content | state (mental state; cooperativeness/trustworthiness of the environment) [social] |

## Algorithmic level

**Winning model:** Same model family and same winner as the Trust Game: reinforcement-learning expectation updating with social preferences plus decaying learning rates (lowest summed BIC of four variants), with parameters estimated separately for this game and per age cohort; older cohorts showed the strongest learning-rate decay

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
Coordination Game: 'social preferences can affect the weights of both A and B: w_A = p · α · (a′ − a), and w_B = p · β · (d − d′), where β denotes advantageous inequality aversion' (as printed, Methods p. 12); baseline weights w_{A, t} = p_t · a + (1 − p_t) · b and w_{B, t} = p_t · c + (1 − p_t) · d; Pr(A) = [1 + e^{−θ(w_A − w_B)}]^{−1}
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

**Field of study:** Behavioral economics / Economics

**Method:** online / behavioral

**Population:** children (8–23)

**Sample size:** N = 202 analyzed (same cross-sectional sample of 245 aged 8-23; the reduced N reflects exclusions on the Dictator/Ultimatum-Game-derived inequality-aversion covariates, chiefly advantageous inequality aversion); SHARES participants with _s1

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Code / repository:** not reported

**Limitations (from the paper):**

- Cross-sectional design, as longitudinal studies are necessary to identify developmental patterns
- controlled social environments are less complex than real-life social interactions
- prior expectations were stated rather than revealed preferences
- adult participants mainly recruited through university advertisements limiting representativeness
- limited number of observations for individual-level model fitting
- participants given prior information about different environments rather than needing to discover base rates independently

**Future directions (from the paper):**

None recorded.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: social; context: social |
| Algorithmic | parametric; source+target+context |
| Neural | no imaging |

## Fields flagged low or medium confidence

- model_params confidence: HIGH for parameter values (Table S7); MEDIUM for social preference parameter values (alpha, beta transformed values shown in Figure S4 but exact cohort means not tabulated)
- wc_5 (parameter recovery): MEDIUM -- supplement describes model recovery (correct model identified) but does not clearly report parameter-level recovery (generating vs. recovered parameter correlations)

---

Study ID `ab89196503af91f3e_s2` · [Open this study on the review website](../index.html#paper/westhoff2020b)
