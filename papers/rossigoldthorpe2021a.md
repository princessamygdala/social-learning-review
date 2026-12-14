# Rossi-Goldthorpe et al. (2021), Study 1 of 2

**Paranoia, self-deception and overconfidence**

Rossi-Goldthorpe, R. A., Leong, Y. C., Leptourgos, P., & Corlett, P. R. (2021). Paranoia, self-deception and overconfidence. *PLoS Computational Biology*, *17*(10), e1009453.

2021 · peer-reviewed journal · [DOI: 10.1371/journal.pcbi.1009453](https://doi.org/10.1371/journal.pcbi.1009453) · [code/repository](https://github.com/rosarossig/)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 3

Studies in this paper: Study 1 · [Study 2](rossigoldthorpe2021b.md)

Tags: Wilson–Collins validated (simulation, parameter and model recovery, posterior predictive checks), code available, online, Clinical or lesion, Psychology

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Motivated distortion of one's own perceptual reports under social influence was stronger, and more confidently held, in people with higher paranoid ideation, and it occurred whether the partner was an ally or a rival. Paranoia here looks like a general readiness to let motivation shape belief under uncertainty rather than a specific sensitivity to coalitional threat.

**Research question (LLM generated):** Whether people high in paranoia are more willing to revise what they claim to perceive in a self-serving direction after seeing an uninformative bet from a partner, and whether they hold those revised judgments with more confidence.

**Study focus (LLM generated):** Paranoia, self-deception and overconfidence under uninformative social influence: whether paranoia predicts more, and more confident, self-deceptive perceptual choices when partner bets are correct only 50% of the time

**Task description:** Participants classified 80 chimeric face/scene images as containing more face or more scene and rated confidence 1-7 after each choice (alone). They were then paired with a partner who was either a collaborator (bonus if the partner's bet was correct) or a competitor (loss if the partner's bet was correct), and reclassified the same 80 images after seeing the partner's bet on each trial. Partner bets were correct exactly 50% of the time. Participants also completed the R-GPTS, Beck Anxiety Inventory and Beck Depression Inventory.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Other (partner's bet; social) and world (chimeric images; non-social). Source: other + world. |
| Target (learns about) | World (image categorization tendency) and other (partner bet accuracy/reliability). Target: world + other. |
| f, model | hierarchical Gaussian filter |
| θ, parameters | ω_s, ω_ns, μ0_2, s, μ0_2, ns, η, β (parameters named in text and extraction; the free/fixed status of each and the total count are in S3/S7 Tables, stored as TIFF and not accessible) |
| θ, social parameter | omega_s [S] |
| Y, fit to | choice behavior |

## Computational level

**Players:** Single agent (participant), single target (partner: cooperator or competitor; automated/uninformative)

**Agent constellation:** Dyadic-observation (Participant passively views a single partner's uninformative bet (cooperator or competitor) before each classification; the partner does not respond to or observe the participant's behavior, so there is no live back-and-forth exchange.)

**Topic (LLM generated):** Advice, instruction and communicated information; Modulators and contexts of learning; Learning strategies, modalities and selection; Uncertainty and change; Social cue integration; Source credibility and expertise; Uncertainty and change; Confidence and information weighting

**Agent goal:**

- Prediction: Predicting whether the partner's bet on the upcoming image will be correct (first-level belief x1, s) and whether the next image will be scene or face (x1, ns).
- Inference: Inferring the category of an ambiguous chimeric face/scene image, and inferring the underlying tendency of the partner's bets to be accurate, combined into a precision-weighted belief b(t).
- Evaluation: Rating confidence 1-7 in each perceptual choice, the metric used to build the confidence-weighted self-deception score.

**Partner type:** artificial (The 'collaborator' or 'competitor' partner was scripted: bets were correct exactly 50% of the time and were made before the image appeared, so the partner carried no real information.)

**Setting:** online

**Stimuli:** Chimeric face/scene images (varying ambiguity 0-100% scene), binary partner bets (face or scene), 1-7 confidence scale

### Main results and effect sizes

- Main Results:
- Motivational bias: bet x group interaction z = 8.802, b = 0.1319, 95% CI [0.1025, 0.1612]
- High paranoia made more self-deceptive choices: F(1,659) = 13.65, partial eta-squared = 0.020
- Higher confidence on self-deceptive trials in high paranoia: F(1,620) = 81.691, eta-squared = 0.116
- Confidence-weighted self-deception higher in high paranoia: F(1,620) = 58.06, eta-squared = 0.086
- No paranoia x cooperation/competition interaction, contradicting coalitional accounts of paranoia
- Self-deception occurred mostly for the most ambiguous images (ambiguity x paranoia z = 5.853)
- High paranoia showed elevated non-social (F(1,654) = 18.68) and social (F(1,654) = 9.425) learning-rate parameters

**Effect sizes:**

- Motivational bias: bet x group interaction z = 8.802, b = 0.1319, 95% CI [0.1025, 0.1612]
- High paranoia made more self-deceptive choices: F(1,659) = 13.65, partial eta-squared = 0.020
- Higher confidence on self-deceptive trials in high paranoia: F(1,620) = 81.691, eta-squared = 0.116
- Confidence-weighted self-deception higher in high paranoia: F(1,620) = 58.06, eta-squared = 0.086
- No paranoia x cooperation/competition interaction, contradicting coalitional accounts of paranoia
- Self-deception occurred mostly for the most ambiguous images (ambiguity x paranoia z = 5.853)
- High paranoia showed elevated non-social (F(1,654) = 18.68) and social (F(1,654) = 9.425) learning-rate parameters

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (cooperating or competing partner) [social] |
| Source content | action/policy (partner's bet on image category) [social] |
| Target type | world (image categorization: face vs. scene) [non-social] |
| Target content | stimulus (perceived image category tendency) [non-social] |

## Algorithmic level

**Winning model:** 2-stream HGF (2-level, parallel social + non-social arms; perceptual model P1 with scaled-omega_s; response model R1 softmax with decision noise only). Parameters: omega_s, omega_ns, m0_2, s, m0_2, ns, eta, beta.

**Family:** hierarchical Gaussian filter

**Family, as the paper names it (from the paper):** HGF

**Class:** Bayesian belief updating

**MB / MF / Bayesian:** Bayesian

**Learning algorithm class (LLM generated):** Bayesian or probabilistic inference

**Parameters** ([S] marks a social parameter):

- omega_s: variance of 2nd-level belief on social stream (perceived volatility of bet accuracy). High paranoia > low paranoia (F = 9.425, eta_p2 = 0.013) [S]
- omega_ns: variance of 2nd-level belief on non-social stream (perceived volatility of image categorization tendency). High paranoia > low paranoia (F = 18.68, eta_p2 = 0.027)
- m0_2, s: initial prior belief about bet accuracy (2nd level social). Cooperation > competition (F = 16.74, eta_p2 = 0.039) [S]
- m0_2, ns: initial prior belief about image tendency (2nd level non-social). Fitted values not reported.
- eta: scaling parameter on omega_s in social sigmoid (multiplicative term, eta * omega_s). Fitted values not reported.
- beta: inverse temperature (softmax response model). Fitted values not reported.
- recency bias: deterministic function of previous image ambiguity (not a free parameter)  Note: Mean fitted parameter values are not reported in the main text. S3 Table and S7 Table (initial prior values) are referenced but stored as TIFF images and not accessible.

**Update rule (LLM generated):**

$$
\Delta \mu _2(t) \propto  (\pi _1(t) / \pi _2(t)) \delta _1(t)
$$

**Social term (LLM generated):**

$$
\mu _{1,s}(t) = 1 / (1 + e^{-\eta  \omega _s \mu _{2,s}(t-1)})
$$

**Social parameter(s):** omega_s [S]: perceived volatility of partner bet accuracy; m0_2, s [S]: initial prior belief about partner bet accuracy (distinguishes cooperation vs. competition groups); eta [S]: scales the influence of omega_s on social prediction

**Social parameter, fitted value:** omega_s [S] = 9.425

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| M1: P1 (HGF scaled-omega_s) + R1 (softmax, decision noise only) [winning] | HGF | not explicitly stated (estimated ~6: omega_s, omega_ns, m0_2s, m0_2ns, eta, beta) | family-wise BMS (protected exceedance probability) |
| P2: HGF with additive bias on social sigmoid | HGF | unknown | family-wise BMS |
| P3: HGF with multiplicative bias on social sigmoid | HGF | unknown | family-wise BMS |
| P4: HGF with combined additive + multiplicative bias | HGF | unknown | family-wise BMS |
| R1: Softmax (decision noise only) [winning response model] | softmax | 1 | family-wise BMS (PXP=0.979) |
| R2: Softmax with weighting term | softmax | 2+ | family-wise BMS |
| Rescorla-Wagner model | RW | unknown | BMS (poor fit) |

**Comparison metric:** Family-wise Bayesian model selection (BMS) with protected exceedance probability

**Fitting method:** individual-level-fit (model inversion using MATLAB HGF toolbox)

**Fitted data:** choice behavior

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
| 10. Report results transparently | Yes |

## Study methodology, limitations and future directions

**Study design:** experiment (uninformative social influence from a collaborator vs competitor partner (bets); stimulus ambiguity; bet accuracy 50% vs 75% (Exp2); high vs low paranoia groups (questionnaire-based))

**Field of study:** Psychology

**Method:** behavioral / online

**Population:** healthy adults

**Sample size:** N = 663 analyzed of 719 recruited via CloudResearch (48 rejected for nonsensical free responses; participants declining >30% of survey responses auto-rejected). 334 competition, 329 cooperation. High paranoia defined by R-GPTS persecution score >= 11.

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Role of modeling:** mediator / correlate (omega_ns was elevated in high paranoia and correlated with confidence-weighted self-deception (correlation stronger in high paranoia), while the social prior mu0_2s was higher in the cooperation than the competition group.)

**Code / repository:** [https://github.com/rosarossig/](https://github.com/rosarossig/)

**Limitations (from the paper):**

- Our work involves online self-report of psychiatric symptoms. It is possible our high scoring participants were simply responding inattentively, and thus, our paranoid participants were not really paranoid but rather disengaged"
- "our task did not have a conduit for that over-confidence -- in terms of convincing others of one's insights or abilities"
- "A task with reciprocal exchange between participants would be enlightening

**Future directions (from the paper):**

- Neural data could further illuminate the issue of social and non-social contributions to belief updating and paranoia.
- Our task did not have a conduit for that over-confidence in terms of convincing others of one's insights or abilities
- a task with reciprocal exchange between participants would be enlightening.
- Given the debate about self-deception and delusions, it will be important to establish whether the same effects are present in people with confirmed delusional beliefs.
- Boosting self-esteem by conditioning positive self-associations appears to mollify paranoia, and it ought to similarly diffuse self-deception.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: partly; target: partly; context: social |
| Algorithmic | parametric; source+target+context |
| Neural | no imaging |

## Fields flagged low or medium confidence

- model_params (MEDIUM): mean fitted values not reported in main text; S3 Table and S7 Table are TIFF images not accessible
- all_models_tested (MEDIUM): exact number of parameters for alternative models and full model space not fully specified in main text; S4 Table (model space) is a TIFF image
- winning_model n_params (LOW): not explicitly stated; estimated from parameter descriptions (~6 free parameters)

## Task figure

![Task figure](../task_figures/a9762e050e082aeee.jpg)

Automatically extracted from the paper PDF: the largest image on the page carrying the Figure 1 caption. Occasionally this is the wrong panel.

---

Study ID `a9762e050e082aeee_s1` · [Open this study on the review website](../index.html#paper/rossigoldthorpe2021a)
