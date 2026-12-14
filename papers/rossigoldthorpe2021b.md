# Rossi-Goldthorpe et al. (2021), Study 2 of 2

**Paranoia, self-deception and overconfidence**

Rossi-Goldthorpe, R. A., Leong, Y. C., Leptourgos, P., & Corlett, P. R. (2021). Paranoia, self-deception and overconfidence. *PLoS Computational Biology*, *17*(10), e1009453.

2021 · peer-reviewed journal · [DOI: 10.1371/journal.pcbi.1009453](https://doi.org/10.1371/journal.pcbi.1009453) · [code/repository](https://github.com/rosarossig/)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 3

Studies in this paper: [Study 1](rossigoldthorpe2021a.md) · Study 2

Tags: Wilson–Collins validated (simulation, parameter and model recovery, posterior predictive checks), code available, online, Clinical or lesion, Psychology

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** When the partner's bets carried real information, self-deceptive responding and the confidence attached to it fell in the high-paranoia group. The distortion therefore depends on how ambiguous the social evidence is rather than being a fixed feature of the person, though a heightened tendency to update on non-social evidence remained.

**Research question (LLM generated):** Whether making the partner's information genuinely informative reduces the self-serving distortion of judgment seen in people high in paranoia.

**Study focus (LLM generated):** Whether reducing the ambiguity of social information (partner bets correct 75% rather than 50% of the time) attenuates paranoia-linked self-deception

**Task description:** Participants classified 80 chimeric face/scene images as containing more face or more scene and rated confidence 1-7 after each choice (alone). They were then paired with a partner who was either a collaborator (bonus if the partner's bet was correct) or a competitor (loss if the partner's bet was correct), and reclassified the same 80 images after seeing the partner's bet on each trial. The only procedural change from Experiment 1 was that the partner's bets were correct 75% of the time.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Other (partner's bet; social) and world (chimeric images; non-social). Source: other + world. |
| Target (learns about) | World (image categorization tendency) and other (partner bet accuracy/reliability). Target: world + other. |
| f, model | hierarchical Gaussian filter |
| θ, parameters | ω_s, ω_ns, μ0_2, s, μ0_2, ns, η, β (count not confirmable; S3/S7 Tables inaccessible) |
| θ, social parameter | omega_s [S] |
| Y, fit to | choice behavior |

## Computational level

**Players:** Single agent (participant), single target (partner: cooperator or competitor; automated/uninformative)

**Agent constellation:** Dyadic-observation

**Topic (LLM generated):** Advice, instruction and communicated information; Modulators and contexts of learning; Learning strategies, modalities and selection; Uncertainty and change; Source credibility and expertise; Social cue integration; Uncertainty and change; Confidence and information weighting

**Agent goal:**

- Prediction: Predicting whether the partner's next bet will be correct, now against a genuinely 75% accurate bet history, and predicting the next image category.
- Inference: Inferring the ambiguous image's category and the partner's underlying bet accuracy, integrated as a precision-weighted combined belief.
- Evaluation: Rating trial-by-trial confidence in one's own classification, used to compute confidence-weighted self-deception.

**Partner type:** artificial (Scripted collaborator or competitor whose bets were correct 75% of the time and were placed before the image was shown.)

**Setting:** online

**Stimuli:** Chimeric face/scene images (varying ambiguity 0-100% scene), binary partner bets (face or scene), 1-7 confidence scale

### Main results and effect sizes

- Main Results:
- Increasing bet accuracy reduced self-deception in high paranoia relative to Experiment 1: t(192.12) = 3.0756, d = 0.358
- Confidence on self-deceptive trials also reduced in high paranoia: t(96.42) = 2.5655, d = 0.4157
- No comparable change in low paranoia participants (self-deception t(679.42) = 2.1347, d = 0.1488; confidence t(461.33) = -0.934, d = 0.0758)
- Elevated non-social learning rate in high paranoia preserved: F(1,319) = 6.4532, eta-squared = 0.021
- No paranoia-group difference in the social learning rate in this experiment: F(1,319) = 0.0225 (contrasting with Experiment 1)
- Stimulus ambiguity again drove self-deception, but self-deception to less ambiguous cues was less pronounced than in Experiment 1

**Effect sizes:**

- Increasing bet accuracy reduced self-deception in high paranoia relative to Experiment 1: t(192.12) = 3.0756, d = 0.358
- Confidence on self-deceptive trials also reduced in high paranoia: t(96.42) = 2.5655, d = 0.4157
- No comparable change in low paranoia participants (self-deception t(679.42) = 2.1347, d = 0.1488; confidence t(461.33) = -0.934, d = 0.0758)
- Elevated non-social learning rate in high paranoia preserved: F(1,319) = 6.4532, eta-squared = 0.021
- No paranoia-group difference in the social learning rate in this experiment: F(1,319) = 0.0225 (contrasting with Experiment 1)
- Stimulus ambiguity again drove self-deception, but self-deception to less ambiguous cues was less pronounced than in Experiment 1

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

**Field of study:** Psychology

**Method:** online / behavioral

**Population:** healthy adults

**Sample size:** N = 324 analyzed of 327 recruited via CloudResearch using its Data Quality feature (only 3 excluded). Same paranoia and anxiety cutoffs.

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Code / repository:** [https://github.com/rosarossig/](https://github.com/rosarossig/)

**Limitations (from the paper):**

- Our work involves online self-report of psychiatric symptoms. It is possible our high scoring participants were simply responding inattentively, and thus, our paranoid participants were not really paranoid but rather disengaged"
- "our task did not have a conduit for that over-confidence -- in terms of convincing others of one's insights or abilities"
- "A task with reciprocal exchange between participants would be enlightening

**Future directions (from the paper):**

None recorded.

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

Study ID `a9762e050e082aeee_s2` · [Open this study on the review website](../index.html#paper/rossigoldthorpe2021b)
