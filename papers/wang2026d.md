# Wang et al. (2026)

**Trusting Wisely? Developmental Changes in How Children Learn and Adapt to Partner Trustworthiness**

Wang, Y. R., & Warneken, F. (2026). Trusting wisely? Developmental changes in how children learn and adapt to partner trustworthiness. Developmental Science, 29, e70205. https://doi.org/10.1111/desc.70205

2026 · peer-reviewed journal · [DOI: 10.1111/desc.70205](https://doi.org/10.1111/desc.70205)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 1

Tags: preregistered, online, Children, Developmental psychology

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Research question (LLM generated):** Whether and how quickly 6- to 11-year-old children learn a novel partner's trustworthiness through repeated experience and adjust their own trust decisions accordingly, and whether that learning process differs by age.

**Study focus (LLM generated):** Trust learning in childhood: how 6- to 11-year-old children learn the trustworthiness of two novel, probabilistically reciprocating partners through experience in a repeated Trust Game, how prior trust expectations act as learning priors, and how the learning rate and its decay differ across three age cohorts.

**Task description:** Children played a computerized child-friendly repeated Trust Game ("coin game") as trustor for 40 trials, 20 with each of two putative peer partners (blue and green avatars, interleaved in a fixed semi-randomized order), deciding on each trial whether to keep 1 coin or push a 4-coin tray to the partner, who then either split it 2:2 or kept all 4 (0:4). Unbeknownst to the children, one partner reciprocated on 80% and the other on 20% of trials (first two trials with each partner always congruent, four incongruent trials interspersed), and coins were exchanged for prizes at the end; before the game children reported how many of the 4 coins each partner would keep (baseline trust expectation) and afterwards gave post-game trustworthiness impressions.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | other (preprogrammed peer partner); partner's reciprocation outcome (2:2 split vs 0:4) after the child's share decision |
| Target (learns about) | other (each partner); partner's trustworthiness (probability of reciprocating), used to set the expected value of sharing vs keeping |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | lambda0 (initial learning rate), τ (learning-rate decay), θ (softmax decision sensitivity); plus a per-child self-reported prior p_prior that is fixed from self-report but penalized as a 4th parameter in the BIC |
| Y, fit to | choice behavior (binary share vs keep on each trial); self-report ratings enter only as the fixed prior |

## Computational level

**Players:** Single agent (child participant as trustor), dyadic with two alternating targets (two anonymous peer partners presented as other children playing from home; responses preprogrammed, 80% vs 20% reciprocation)

**Agent constellation:** Dyadic-interactive

**Topic (LLM generated):** Mentalizing and social inference; Social exchange; Trust and trustworthiness; Trait and impression learning; Reciprocity

**Agent goal:**

- Prediction: Predicting whether each partner will reciprocate (split 2:2) or keep all four coins on the next trial (expectation p updated by a learning rate lambda times the prediction error, starting from the child's self-reported baseline trust expectation)
- Inference: Inferring each partner's trustworthiness as a stable attribute from their reciprocation history (post-game identification of which partner shared more and how often each shared)
- Evaluation: Evaluating the expected payoff of sharing (2p) against keeping (1 coin) on each trial
- Action / policy: Choosing on each trial whether to keep one coin or push the four-coin tray to the partner (softmax over the two expected payoffs with sensitivity theta)

**Partner type:** artificial (Two preprogrammed trustees (blue and green avatars) presented as other kids playing from home; reciprocation fixed at 80% and 20% in a predetermined trial order; 71 of 96 children reported believing the partners were real)

**Setting:** online

**Stimuli:** Computerized coin-tray apparatus (PsychoPy/Pavlovia) with a blocker and 4-coin tray; two partner avatars differing only in color (blue vs green); virtual coins collected in a piggy bank and exchanged for prizes; binary outcome display (2:2 split or 0:4)

### Main results and effect sizes

- Children shared more with the trustworthy than the untrustworthy partner (main effect of condition, standardized beta = -0.076, SE = 0.021, t(95) = -3.68; model R-squared = 0.035).
- Older children shared more overall (beta = 0.026, SE = 0.012); the condition x age interaction was not significant (beta = -0.021, SE = 0.012) and adding it did not improve fit over the condition-only model.
- Baseline trust expectations predicted sharing with both partners beyond condition and age (beta = 0.081, SE = 0.023; model R-squared = 0.135).
- Trial-level GLMM: no increasing differentiation between partners over trials and no age moderation of differentiation over trials; main effect of age persisted.
- Among the 60/96 children who correctly identified the more generous partner post-game, the condition effect was larger (beta = -0.126, SE = 0.028, t(58) = -4.47) with no age effect or interaction.
- Reinforcement learning: the authors report that Model 4 (individual baseline trust prior + decaying learning rate) was best fitting for all three age cohorts based on the BIC-difference-from-random metric (Figure 4, Table S3); initial learning rate increased with age (6-7: lambda0 = 0.068, SE 0.052; 8-9: lambda0 = 0.122, SE 0.032; 10-11: lambda0 = 0.314, SE 0.051) and decay was slowest in the youngest cohort (tau = 0.973, SE 0.862) and at the upper bound in the two older cohorts (tau = 4.999, SE 6.4e-06), so learning rates were near zero after about trial 5 in all cohorts.
- Post-game: 60/96 children correctly identified the trustworthy partner; older children were more likely to do so (chi-squared(1) = 8.26, OR = 1.72 per year, 95% CI [1.19, 2.48]).
- Robustness: same winning model with a 2-cohort split (6-8: lambda0 = 0.06; 9-11: lambda0 = 0.24) and after dropping the first two trials per partner; posterior predictive simulations (200 datasets per cohort) reproduced trial-by-trial trust rates (Figure S2).

**Effect sizes:**

- Standardized betas from mixed models: condition -0.076 (SE 0.021); age 0.026 (SE 0.012); condition x age -0.021 (SE 0.012); baseline trust 0.081 (SE 0.023); condition among correct identifiers -0.126 (SE 0.028). Model R-squared: 0.035 (condition only), 0.056 (+age, interaction), 0.135 (+baseline). OR = 1.72 (95% CI 1.19-2.48) for age predicting correct post-game identification. RL fit: BIC per model per cohort in Table S3 (e.g., 10-11: Model 4 BIC 1527.62 vs Model 2 1528.02; 6-7: Model 2 1619.52 vs Model 4 1621.95; 8-9: Model 2 2037.17 vs Model 4 2038.46). No d, r or eta-squared reported.

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (anonymous peer partner, in reality preprogrammed; two partners, 80% vs 20% reciprocation) [social] |
| Source content | outcome (partner's reciprocation vs defection on trials where the child shared; the child observes nothing about the partner on keep trials) [social] |
| Target type | other (each partner separately) [social] |
| Target content | state (mental state / trait: expected probability p that the partner reciprocates, i.e., trustworthiness) [social] |

## Algorithmic level

**Winning model:** Model 4: Rescorla-Wagner / delta-rule update of reciprocation expectancy with individual self-report prior and power-law decaying learning rate. p_{t+1} = p_t + lambda_t * PE, PE = partner behavior_t - p_t; lambda_t = lambda0 * i^(-tau) (i = trial number 1-20 with that partner); p_1 = p_prior = mean expected coins returned / 4 (self-reported baseline); expected payoffs w_S, t = 2 * p_t, w_K, t = 1; softmax choice with decision-sensitivity theta (formula not rendered in the text file; described as a standard softmax). Group-level MLE estimates: 6-7 years lambda0 = 0.068, tau = 0.973, theta = 0.982; 8-9 years lambda0 = 0.122, tau = 4.999, theta = 1.062; 10-11 years lambda0 = 0.314, tau = 4.999, theta = 0.792.

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Rescorla-Wagner (delta-rule expectancy update with power-law decaying learning rate; softmax choice)

**Class:** prediction error learning (trustworthiness expectancy updating with prior expectations)

**MB / MF / Bayesian:** MF

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- lambda0 [S] (initial learning rate on the partner's reciprocation prediction error; bounded 0-1): 6-7 years 0.068 (SE 0.052), 8-9 years 0.122 (SE 0.032), 10-11 years 0.314 (SE 0.051). tau [S] (power-law decay of the learning rate over trials with a partner; bounded 0-5): 6-7 years 0.973 (SE 0.862), 8-9 years 4.999 (SE 6.39e-06), 10-11 years 4.999 (SE 6.37e-06). theta (softmax decision sensitivity / inverse exploration; bounded 0-5, higher = less exploration): 6-7 years 0.982 (SE 0.103), 8-9 years 1.062 (SE 0.088), 10-11 years 0.792 (SE 0.097). p_prior [S] (initial reciprocation expectancy; not a free parameter, set per child from self-reported baseline expected coins / 4; group mean about 0.32, from 2.77 and 2.66 coins expected kept out of 4). All estimates are group-level (pooled likelihood per age cohort), Model 4, Table S3.

**Update rule (LLM generated):**

```text
"Formally, on each trial (t), expectation (p) that the partner would choose to reciprocate is updated by a proportion of the prediction error (PE), estimated as the learning rate (λ): p_{t+1} = p_t + λ · PE" (main text §3, 'Reinforcement Learning Models' methods; "PE is the difference between the partner's behavior on trial t and the expectation prior p"). Decaying learning rate of the winning Model 4: "λ_t = λ_0 · i^{−τ} where i denotes trial number (between 1 and 20) and τ denotes a free parameter that reflects the speed of the decay" (same section). Choice: "w_{S, t} = p_t · pay_a + (1 − p_t) · pay_b; w_{K, t} = p_t · pay_c + (1 − p_t) · pay_d" with pay_a = 2, pay_b = 0, pay_c = 1, pay_d = 1, "therefore, effectively, w_{S, t} = 2 · p_t and w_{K, t} = 1"; "The probability of choosing S is determined by a standard softmax function" with decision sensitivity θ (the softmax formula itself is an image and is not rendered in the .txt; no other equation display in main text or Supporting Information).
```

**Social term (LLM generated):**

```text
Everything learned in the model is about the partner: PE = (partner's behavior on trial t) − p_t, where p_t is the expectation that the partner reciprocates, and p is learned separately for the trustworthy and the untrustworthy partner. Prior over the partner (the feature that makes Models 2 and 4 win): "In models that incorporated individual baseline trust expectations, we allowed p to be the individual-level self-reported baseline trust expectations between 0 and 1 ... p_prior = Mean expected coins / 4" (main text §3, 'Reinforcement Learning Models'; in models without it, p_1 = 0.5).
```

**Social parameter(s):** lambda0 and tau: rate and decay of updating of the partner's expected reciprocation probability p from experienced partner behavior; p_prior: each child's self-reported baseline trust expectation of the partners, entered as the starting expectancy. Every learned quantity in the model concerns the partner's trustworthiness.

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| Model 1: no prior (p_1 = 0.5), constant learning rate | Rescorla-Wagner delta rule + softmax | 2 | BIC (6-7: 1663.71; 8-9: 2103.81; 10-11: 1536.94); deviance improvement over random model 6.00 / 9.73 / 21.81 |
| Model 2: individual baseline trust prior, constant learning rate | Rescorla-Wagner delta rule + softmax | 2 free (lambda, theta) + individual self-report prior (penalized as a 3rd parameter in the BIC) | BIC (6-7: 1619.52; 8-9: 2037.17; 10-11: 1528.02); deviance improvement 53.27 / 79.54 / 33.78 |
| Model 3: no prior, decaying learning rate lambda_t = lambda0 * i^(-tau) | Rescorla-Wagner delta rule with power-law learning-rate decay + softmax | 3 | BIC (6-7: 1666.79; 8-9: 2107.74; 10-11: 1539.99); deviance improvement 6.00 / 8.98 / 21.81 (tau estimated at ~0, collapsing to Model 1) |
| Model 4: individual baseline trust prior + decaying learning rate (reported winner) | Rescorla-Wagner delta rule with power-law learning-rate decay + softmax | 3 free (lambda0, tau, theta) + individual self-report prior (penalized as a 4th parameter) | BIC (6-7: 1621.95; 8-9: 2038.46; 10-11: 1527.62); deviance improvement 53.92 / 81.43 / 37.22 |
| Random choice model (reference) | null (p(share) = 0.5) | 0 | deviance = 2 * N_trials * ln 2 (reference for the BIC-difference column) |

**Comparison metric:** BIC (reported); the Figure 4 and Table S3 'BIC difference' column equals the deviance (G2) of a random-choice model minus the model deviance, i.e., an unpenalized fit improvement. Negative log-likelihood (G2 = -2LL) minimized; likelihood ratio tests for the GLMM steps.

**Fitting method:** group-level-fit (maximum likelihood, Nelder-Mead in R optim, likelihood summed over all participants within each of three age cohorts, 10 random starts; Hessian standard errors; individual self-report priors entered as fixed per-child inputs)

**Fitted data:** choice behavior (binary share vs keep on each trial); self-report ratings enter only as the fixed prior

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | Yes |
| 3. Simulate, simulate, simulate | No |
| 4. Fit the parameters | Yes |
| 5. Check parameter recovery | No |
| 6. Check model recovery | No |
| 7. Fit real data and compare models | Yes |
| 8. Validate the winning model | Yes |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | Yes |

## Implementation level

**fMRI model type:** none

**Analysis type:** N/A

**Contrasts:**

- N/A (no neuroimaging)

**Key regions:** N/A (no neuroimaging)

### Peak coordinates (MNI)

N/A (no neuroimaging)

## Study methodology, limitations and future directions

**Field of study:** Developmental psychology

**Method:** behavioural (in-person at parks and museums, n = 43, and online via Zoom screen-share, n = 53; collapsed after no format difference)

**Population:** typically developing children (6-11 years (M = 8.89, SD = 1.65))

**Sample size:** N = 96 children aged 6-11 years (M = 8.89, SD = 1.65; 47 girls, 48 boys, 1 not reported); cohorts 6-7 (n = 30), 8-9 (n = 38), 10-11 (n = 28); 43 tested in person (9 parks, 34 museums), 53 online; 6 additional children excluded for failing comprehension checks; 64.6% White, 85.4% non-Hispanic, 60.4% caregivers with graduate degrees

**Publication type:** peer-reviewed journal

**Preregistered:** Yes (AsPredicted, https://aspredicted.org/mpt8-hz5g.pdf; the RL modeling and trial-level GLMM are described as exploratory; age was mean-centered as a deviation from the preregistration)

**Code / repository:** not reported

**Limitations (from the paper):**

- we cannot be certain whether all participants had the goal to maximize reward, as there might be heterogeneity in motivations when children played the repeated Trust Game
- the cognitive demands of the task may have differentially impacted children's performance, putting substantial demands on working memory, sustained attention, and motivation, particularly among younger participants
- a significant portion of our sample came from highly educated, high-income family backgrounds and therefore is not representative of the national population
- the trial orders were predetermined with two congruent trials first and were fixed across participants, a design choice that increases experimental control but may limit ecological validity in terms of stochastic trust interactions in real life and may introduce anchoring effects
- our sample was tested both in-person and online, with unequal distribution of participants across the testing formats, and the testing environment differs in social presence and potentially how the task is perceived

**Future directions (from the paper):**

None recorded.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: partly; target: social; context: social |
| Algorithmic | parametric; target |
| Neural | no imaging |

## Fields flagged low or medium confidence

- citation volume/page (29, e70205 taken from the PMC header; MEDIUM); winning_model softmax (equation dropped in text conversion, reconstructed from prose as standard softmax over w_S = 2p and w_K = 1 with theta; MEDIUM); model_mb_mf (delta-rule expectancy learning classed MF although expectancy is mapped to payoffs through a known payoff matrix; MEDIUM); model_params p_prior group mean (computed from reported mean expected coins kept, not stated by the authors; MEDIUM); all_models_tested n_params (parameter counts inferred from BIC penalties and equations, not stated; MEDIUM); learning_mode_description (source/target coding is my inference; HIGH on content); publication_type (manifest says preprint but the file is the published Developmental Science article, PMC13111782; HIGH that it is published); eligibility (partners preprogrammed but presented as human peers; treated as eligible, see other_notes; MEDIUM)

---

Study ID `407cae5b025d530cb_s1` · [Open this study on the review website](../index.html#paper/wang2026d)
