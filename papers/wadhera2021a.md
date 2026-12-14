# Wadhera & Kakkar (2021)

**Modeling risk perception using independent and social learning: Application to individuals with autism spectrum disorder**

Wadhera, T., & Kakkar, D. (2021). Modeling risk perception using independent and social learning: Application to individuals with autism spectrum disorder. *The Journal of Mathematical Sociology*, *45*(4), 223–245. https://doi.org/10.1080/0022250X.2020.1774877

2021 · peer-reviewed journal · [DOI: 10.1080/0022250X.2020.1774877](https://doi.org/10.1080/0022250X.2020.1774877)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 4

Tags: behavioral, Clinical or lesion, Psychiatry / Computational psychiatry

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Risk judgments in the autistic sample were weak but not absent, and improved after observing others, with a designated trainer exerting more influence than a peer group. Observational input is usable in this population, which supports training approaches, though the reliance on modeled influence parameters rather than a real interaction limits what can be said about everyday settings.

**Research question (LLM generated):** Whether autistic individuals can improve their judgments of risky situations by observing how a trainer or a group of peers classify the same situations.

**Study focus (LLM generated):** Risk perception learning through independent and social observational learning in autism spectrum disorder

**Task description:** Participants completed a two-alternative forced-choice task in which they classified animated traffic-light images as risky or safe across 120 trials. In a second phase, ASD participants observed the responses of either a trainer or a TD peer-group before re-evaluating their own responses.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Other (trainer) / group (TD peer-group); observing others' classification responses to risk stimuli |
| Target (learns about) | World; danger/safety state of traffic-related risk situations |
| f, model | weighted averaging or opinion pooling |
| θ, parameters | ω (priming memory factor), S_f (social influential factor); α, ε, θ fixed; p, m, d, τ set by rule |
| θ, social parameter | S_f |
| Y, fit to | choice behavior (binary risky/safe classifications across 120 trials) |

## Computational level

**Players:** Multi-agent (ASD participants + trainer or TD peer-group as social sources), single-target (risk stimuli). "Single agent (participant), multi-source (trainer or TD peer-group of 50)

**Agent constellation:** Group [low confidence] (Single study contains two distinct social-learning conditions that are not cleanly one topology: ASD participants observe either a single trainer's responses (would be Dyadic-observation) or a TD peer-group of 50 individuals' aggregated responses (Group). Coded as Group because the peer-group manipulation (multiple simultaneous others) is the paper's central novel social-learning contrast, but the trainer condition within the same study is more properly Dyadic-observation; flagged as a mixed design.)

**Topic (LLM generated):** Learning strategies, modalities and selection; Norms, conformity and collective influence; Affective, moral and prosocial learning; Observational learning; Copy strategies; Conformity and majority influence; Social threat and fear [medium confidence]

**Agent goal:**

- Inference: Inferring whether a depicted traffic situation is dangerous or safe, from visual cues, prior trials and (in phase 2) the observed responses of a trainer or peer group.
- Evaluation: Producing and then revising a risk-perception judgment (risky versus safe) for each stimulus, quantified as the model's RP value and as signal-detection d' and criterion c.

**Partner type:** human (Either a human trainer or the response patterns of the 50 typically-developing peers who had completed the same task; only ASD participants received the social phase.)

**Setting:** lab

**Stimuli:** Animated traffic-light images depicting risky and safe road situations, binary response (R/S keys)

**Keywords:** Autism spectrum disorder, mathematical, priming, risk-perception, social learning

### Main results and effect sizes

- Main Results:
- ASD participants showed intact but weak risk perception compared to TD (d' ASD = 0.427 vs. d' TD = 1.42; classification accuracy ASD = 51.67% vs. TD = 80.33%)
- RP significantly higher in ASD second phase (after social learning) vs. first phase, under trainer influence (Mean Difference = 0.318, t(49) = 28.43) and peer-group influence (Mean Difference = 0.189, t(49) = 27.71)
- Social influence factor: S_f = 0.3937 (trainer), S_f = 0.3197 (peer-group)
- Priming memory factor: omega = 0.6860 (ASD), omega = 0.4380 (TD)
- Negative correlation between RP and ADOS_SA (r = -0.54) and ADOS_RRB (r = -0.48)
- Positive correlations between RP and BRP subscales (r = 0.52–0.60)

**Effect sizes:**

- d' ASD = 0.427, d' TD = 1.42
- S_f (trainer) = 0.3937, S_f (peer-group) = 0.3197
- omega (ASD) = 0.6860, omega (TD) = 0.4380
- RMSE (ASD Phase 1) = 0.2263, RMSE (TD Phase 1) = 0.1783
- RMSE (ASD trainer influence) = 0.1738, RMSE (ASD TD influence) = 0.2470
- r(RP_ASD, ADOS_SA) = -0.54; r(RP_ASD, ADOS_RRB) = -0.48
- r(RP_ASD, BRP Risk Assessment) = 0.58; r(RP_ASD, BRP Fear) = 0.52; r(RP_ASD, BRP Peer Admiration) = 0.60; r(RP_ASD, BRP Seriousness) = 0.54

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (trainer) / group (TD peer-group) [social] |
| Source content | action/policy (others' classification responses to risk stimuli) [social] |
| Target type | world (traffic-related risk situations) [non-social] |
| Target content | state (danger/safety state of the stimulus situation) [non-social] |

## Algorithmic level

**Winning model:** Bayesian risk-perception model: D_n = [p * P_n + (m * B_n + tau) + d * D_{n-1}] / (p + m + d); RP(i) = 1 / [1 + exp(-alpha * D_i + epsilon)]; with social learning: P_n = P^IL_n + S_f * (beta_n - P^IL_n). Key fitted params: omega = 0.6860 (ASD), 0.4380 (TD); S_f = 0.3937 (trainer), 0.3197 (peer); alpha = 0.1, epsilon = 3.

**Family:** weighted averaging or opinion pooling

**Family, as the paper names it (from the paper):** Bayesian belief updating

**Class:** Prediction error learning / belief updating (sequential knowledge integration with social influence)

**MB / MF / Bayesian:** N/A

**Learning algorithm class (LLM generated):** Bayesian or probabilistic inference

**Parameters** ([S] marks a social parameter):

- alpha (sigmoid steepness): fixed at 0.1
- epsilon (sigmoid offset): fixed at 3
- omega (priming memory factor) [fitted]: 0.6860 (ASD), 0.4380 (TD)
- S_f (social influential factor) [S] [fitted]: 0.3937 (trainer), 0.3197 (peer-group)
- beta_n (other person's observed response) [S]: [0, 1]
- P^IL_n (independent learning; binary correctness): 0 or 1
- B_n (priming effect): computed from Eq. 5–6
- M_n (dynamic memory parameter): [0, 1], initialized at 0.5
- lambda (repetition/alternation indicator): +1 or -1
- theta (knowledge threshold): fixed at 0.2
- tau (small memorization constant): random in [0, 0.01]
- p (individual knowledge weight): 0, 0.5, or 1 (conditional)
- m (priming weight): 0 or 1 (conditional)
- d (past knowledge weight): 0.5 or 1 (conditional)

**Update rule (LLM generated):**

$$
D_n = [ p(P_n) + (m B_n + \tau ) + d D_{n-1} ] / (p + m + d)
$$

**Social term (LLM generated):**

$$
P^{SL}_n = S_f (\beta _n - P^{IL}_n)
$$

**Social parameter(s):** S_f (influential factor) [S] — quantifies the degree to which observing another person's (trainer or peer-group) response influences the individual's own knowledge/response. Range [0, 1]; 0 = no influence, 1 = full influence. Fitted values: 0.3937 (trainer), 0.3197 (peer-group).

**Social parameter, fitted value:** S_f = 0.3937

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| Risk-Perception Model (Phase 1, no social learning) | Bayesian belief updating | 7 | RMSE |
| Risk-Perception Model (Phase 2, with social learning) | Bayesian belief updating | 8 | RMSE |

**Comparison metric:** RMSE (root mean square error between model-simulated RP and participant experimental RP)

**Fitting method:** simulate-and-compare (1000 simulation rounds; best-fit parameter found by minimizing RMSE between model output and participant data)

**Fitted data:** choice behavior (binary risky/safe classifications across 120 trials)

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Partial |
| 2. Design good models | No |
| 3. Simulate, simulate, simulate | Partial |
| 4. Fit the parameters | Partial |
| 5. Check parameter recovery | No |
| 6. Check model recovery | No |
| 7. Fit real data and compare models | No |
| 8. Validate the winning model | Partial |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | Partial |

## Implementation level

**fMRI model type:** none

**Analysis type:** N/A

**Contrasts:**

- N/A (no neuroimaging)

**Key regions:** N/A (no neuroimaging)

### Peak coordinates (MNI)

N/A (no neuroimaging)

## Study methodology, limitations and future directions

**Study design:** experiment (two-phase risk-perception task: independent learning (phase 1) then social learning by observing trainer vs peer/TD responses (phase 2); ASD vs TD groups)

**Field of study:** Psychiatry / Computational psychiatry

**Method:** behavioral

**Population:** clinical (8–21)

**Sample size:** N = 100 (50 ASD, aged 8–21 years, M = 13.9, SD = 3.1, male:female = 9:1; 50 TD, aged 8–18 years, M = 11.8, SD = 2.9, male:female = 3:2). Two additional ASD participants excluded for IQ < 70. In Phase 2, ASD group split: 25 observed trainer, 25 observed TD peer-group.

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Role of modeling:** outcome / biomarker (S_f estimated from the social-learning phase was positive and higher under trainer (0.39) than peer (0.32) influence, and omega differed between ASD (0.69) and TD (0.44).)

**Code / repository:** not reported

**Limitations (from the paper):**

- The model considered only a single direction of influence (positive influence of trainer and peer-group)
- individuals with low IQ levels were not considered
- diversity in IQ and severity of ASD was not factored as covariates
- sub-groups within ASD sample not examined
- effect of cultural, gender, and age variations was not encountered
- behavioral issues of individuals had to be considered before initiating the task
- most affected individuals were reluctant requiring additional practice and rewards for participation

**Future directions (from the paper):**

- In the future, with more such learning programs, it is possible to naturally evoke and rehabilitate the risk feeling and decision ability in individuals with ASD.
- In future studies, the diversity in IQ and severity of ASD can be factored in as co-variates to realize the perception patterns in complex situations.
- It may be that sub-groups exist within the ASD sample, and comparison between these would be interesting.
- The effect of cultural, gender and age variations was not encountered while analyzing the effect of social learning in ASD and could be addressed.
- The present model has considered a single direction of influence, i.e., the positive influence of both trainer and peer-group in ASD, which future work could extend.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: none; context: social |
| Algorithmic | parametric; source+target |
| Neural | no imaging |

## Fields flagged low or medium confidence

- `model_family`: MEDIUM confidence — authors call this a "Bayesian framework" but it is a weighted averaging scheme, not formal Bayesian inference
- `eligibility_flag`: MEDIUM confidence — borderline computational modeling (simulation-based fitting, not formal likelihood-based)
- `all_models_tested`: LOW confidence — the paper does not formally compare models; the two "phases" are the same model with/without S_f
- `wc_guidelines` Rule 3: MEDIUM — simulations performed but for fitting, not for a priori model validation

---

Study ID `a95587b4f9d0dd433_s1` · [Open this study on the review website](../index.html#paper/wadhera2021a)
