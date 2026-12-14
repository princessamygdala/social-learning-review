# Lamba et al. (2026), Study 1 of 2

**Dissociable computational mechanisms of generalized and social anxiety in social interaction**

Lamba, A., & Saxe, R. (2026). Dissociable computational mechanisms of generalized and social anxiety in social interaction. PsyArXiv. https://doi.org/10.31234/osf.io/sdfn8_v2

2026 · preprint · [DOI: 10.31234/osf.io/sdfn8_v2](https://doi.org/10.31234/osf.io/sdfn8_v2)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 1

Studies in this paper: Study 1 · [Study 2](lamba2026b.md)

Tags: Wilson–Collins validated (simulation, parameter and model recovery, posterior predictive checks), preregistered, preprint, online, Clinical or lesion, Psychiatry / Computational psychiatry

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Research question (LLM generated):** Whether generalized and social anxiety are dissociable within a single social interaction, specifically whether generalized anxiety perturbs learning about partners under uncertainty through imprecise credit assignment (aversive overgeneralization) while social anxiety instead alters choice by increasing acceptance of disadvantageous, unfair offers.

**Study focus (LLM generated):** Computational psychiatry of social coordination: dissociating generalized anxiety (aversive overgeneralization / imprecise credit assignment across partners) from social anxiety (reduced disadvantageous inequity aversion, i.e. compliance with unfair offers) while learning four partners' bidding policies in an iterated asymmetric coordination game

**Task description:** Participants played 160 rounds of the Asymmetric Social Exchange (ASE) game, an iterated two-player leader-follower coordination game in which a pot is split into an unequal high and low offer (ratios 1.5:1 to 3:1, including \$0 low offers) and both players earn their bid only if one selects the high and the other the low offer; otherwise both earn \$0. Each round paired the participant with one of four interleaved partners (40 rounds each) identified by avatar color and username: a fixed high-bidding (coercive) agent, a fixed low-bidding (deferential) agent, and two dynamic agents that reversed their policy four times; participants saw their own and their partner's earnings after each round and self-reported generalized (GAD-7, STAI-T composite) and social (SIAS) anxiety after the task.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | other (partner agent presented as a human online partner): the partner's high/low bid on each round, revealed through the joint monetary outcome (own and partner earnings, \$0 on miscoordination) |
| Target (learns about) | other: each partner's bidding policy (fixed high, fixed low, or reversing), represented as a belief over the complementary bid to play with that partner; credit-assignment parameters index leakage of this learning to the group of partners |
| f, model | Bayesian belief updating (generic) |
| θ, parameters | ζ, ψ, gamma_high (gamma_pos), gamma_low (gamma_neg), AIA, DIA, CA_high (CA_pos), CA_low (CA_neg) |
| Y, fit to | choice behavior (binary high vs low bid on each of 160 trials, including miscoordination trials) |

## Computational level

**Players:** Single agent (participant), multi-target (4 computer-controlled partner agents presented as real online partners, interleaved; dyadic interaction on each round)

**Agent constellation:** Dyadic-interactive

**Topic (LLM generated):** Social exchange; Mentalizing and social inference; Uncertainty and change; Cooperation, collaboration and coordination; Fairness and inequity; Intention and goal inference; Credit assignment in social settings; Uncertainty and change

**Agent goal:**

- Prediction: Predicting whether the current partner will bid high or low on this round (partner-specific beta-distribution belief over the appropriate coordination policy, updated from outcomes with valence-specific decay)
- Inference: Inferring each partner's hidden bidding policy (coercive high, deferential low, or reversing) and attributing each outcome to the specific partner rather than to the group of partners (credit assignment precision CA_high and CA_low)
- Evaluation: Evaluating the utility of coordinating on a disadvantageous or advantageous unequal split (Fehr-Schmidt disadvantageous and advantageous inequity aversion penalizing the coordination policy)
- Action / policy: Selecting the high or low offer on each round (softmax over the belief mean with a bias term) so as to coordinate, or refusing to comply with the high-bidding partner

**Partner type:** artificial (Four preprogrammed computer agents (fixed high-bidding, fixed low-bidding, two policy-reversing) presented as real online partners with colored avatars and usernames; deception disclosed at debriefing, and a post-task suspicion rating was collected)

**Setting:** online

**Stimuli:** horizontal bar showing an unequal monetary split (option A beige vs option B gray), colored avatars (red, green, yellow, blue) with usernames identifying partners, outcome screen showing own and partner earnings

### Main results and effect sizes

- Participants selected a mixture of high and low bids with a slight high-bid bias (proportion high bid M = 0.587, SD = 0.170), increasing with larger relative offers (t = 2.554)
- Coordination was higher with the low-bidding than the high-bidding agent (t = 46.22) and dropped on the four trials after a dynamic agent's policy switch (stable vs switch t = -7.263)
- GA and SA symptom scores were highly correlated (r = 0.66); entered together as competing regressors
- SA, not GA, predicted greater coordination with all agents (high-bidding t = 3.445; low-bidding t = 2.326; dynamic 1 t = 2.974; dynamic 2 t = 3.728), strongest with the coercive high-bidding agent (slope test vs dynamic agents t-ratio = 2.425) and facilitated by rating that agent as dominating (interaction t = -2.891)
- GA, not SA, predicted reduced coordination with the low-bidding agent (t = -2.104) and the dynamic agents (t = -2.849; t = -2.720)
- Same double dissociation in participants above clinical cut-offs for only SA (N = 57) vs only GA (N = 112): high-SA coordinated more with every agent (t = 2.201 to 2.586)
- SA predicted accepting \$0 low bids from the high-bidding agent (t = 2.036); no GA effect, so compliance is not explained by money-seeking
- Lagged logistic regressions: partner-specific prior outcomes influenced choice up to three trials back (Lag1 t = 17.584; Lag2 t = 12.866; Lag3 t = 13.817); SA increased partner-specific updating (t = 4.500), GA reduced it (t = -3.143); partner-irrelevant outcomes also influenced choice (Lag1 t = 2.059; Lag2 t = 4.170; Lag3 t = 6.650) and GA, not SA, increased updating from irrelevant outcomes (GA t = 2.473; SA t = -1.428)
- The full B-RL model (decay + credit assignment + inequity aversion, 8 parameters) had the lowest delta-AIC among five nested models; simulations from fitted parameters reproduced behavioral trends; all eight parameters recovered (original-recovered r = 0.43 to 0.61, Fig. S3)
- Model parameters (fitted without anxiety scores) dissociated the phenotypes: GA predicted less precise credit assignment for negative outcomes (CA_low t = -1.988) but not positive outcomes; SA predicted more precise credit assignment for both (CA_low t = 2.462; CA_high t = 3.273); GA predicted a higher gamma_high (less forgetting of the high-bid policy, which the authors interpret as greater learning from positive outcomes; t = 2.097), with no effect on gamma_low and no SA effect on either gamma; SA, not GA, predicted lower disadvantageous inequity aversion (DIA t = -2.053; GA t = 1.595, ns); no effects on AIA
- Group-level parameter effects: gamma_high > gamma_low (t = -2.266 as reported), DIA > AIA (t = 4.611); higher gamma and CA and lower IA each predicted higher coordination rates (Fig. 4D)

**Effect sizes:**

- Mostly test statistics only (t values, t-ratios, F). Reported effect-size-type quantities: GA-SA correlation r = 0.66; proportion high bid M = 0.587 (SD = 0.170); parameter-recovery correlations (Fig. S3 diagonal) inverse temperature r = 0.53, bias r = 0.60, gamma_pos r = 0.54, gamma_neg r = 0.56, DIA r = 0.46, AIA r = 0.43, CA_pos r = 0.61, CA_neg r = 0.61. No d, eta-squared, standardized beta or R-squared reported.

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (one of four partner agents, presented as real online partners but computer controlled) [social] |
| Source content | action/policy (whether the partner bid high or low on that round, revealed through the round outcome) and outcomes (own and partner's earnings, which are **joint**: money is earned only if the two bids are complementary) [social] |
| Target type | other (each individual partner; the credit-assignment parameters capture the degree to which learning instead generalizes to the group of partners) [social] |
| Target content | action/policy (the partner's bidding policy, represented as a belief distribution over the complementary coordination policy to play with that partner) [social] |

## Algorithmic level

**Winning model:** Full Bayesian RL (B-RL) model 'Decay-CA-IA' (Table 1, model 5): one beta-Bernoulli belief distribution per partner j over the coordination policy, prior Beta(1,1); after each coordinated round alpha_j += 1 (should bid high) or beta_j += 1 (should bid low); hyperparameters then updated as alpha_{j, t+1} = alpha_{j, t} * (gamma_high - AIA * U_advan_{j, t}) * CA_high + (1 - CA_high) * alpha_{k, t} and beta_{j, t+1} = beta_{j, t} * (gamma_low - DIA * U_disadvan_{j, t}) * CA_low + (1 - CA_low) * beta_{k, t}, where alpha_k, beta_k are the mean hyperparameters of the other n-1 partners and U_advan/U_disadvan = |A1 money - A2 money| / 16 on advantageous/disadvantageous trials; choice p(high bid) = exp(zeta * mu_{j, t}) / (exp(zeta * mu_{j, t}) + exp(zeta * psi)) with mu_{j, t} = alpha/(alpha+beta). 8 free parameters: zeta, psi, gamma_high, gamma_low, AIA, DIA, CA_high, CA_low. Beliefs not updated after miscoordination.

**Family:** Bayesian belief updating (generic)

**Family, as the paper names it (from the paper):** Bayesian belief updating (beta-Bernoulli conjugate posterior per partner) with valence-dependent multiplicative decay, a Fehr-Schmidt inequity-aversion utility term, cross-partner belief mixing, and softmax choice with bias

**Class:** belief updating about a partner's policy with credit assignment (partner-specific vs generalized) and social-preference modulation of choice

**MB / MF / Bayesian:** Bayesian (authors label it Bayesian reinforcement learning, B-RL; approximates probabilistic inference over each partner's policy; not a model-based/model-free RL contrast)

**Learning algorithm class (LLM generated):** Bayesian or probabilistic inference

**Parameters** ([S] marks a social parameter):

- 8 free parameters, individually fitted (means read approximately from Fig. S2 bars; exact values not printed anywhere in text or supplement): zeta (inverse temperature; approx. 7, range 0-20); psi (bias toward bidding high vs low; approx. 0.47); gamma_high / gamma_pos (decay-learning parameter for the high-bid policy, higher = less forgetting; approx. 0.31); gamma_low / gamma_neg (decay for the low-bid policy; approx. 0.29; gamma_high > gamma_low at group level, t = -2.266 as printed); AIA [S] (advantageous inequity aversion, Fehr-Schmidt; approx. 0.42); DIA [S] (disadvantageous inequity aversion; approx. 0.51; DIA > AIA, t = 4.611); CA_high / CA_pos [S] (credit-assignment precision for positive outcomes, 1 = fully partner-specific, 0 = fully pooled across partners; approx. 0.53); CA_low / CA_neg [S] (credit-assignment precision for negative outcomes; approx. 0.54; no group-level CA difference). Naming inconsistency: text uses gamma_high/gamma_low and CA_high/CA_low; Table 1 and Fig. S2/S3 use pos/neg subscripts.

**Update rule (LLM generated):**

```text
Methods, 'Computational modeling' / 'Full model' (Decay-CA-IA, the winning model): per-partner beta-Bernoulli posterior with prior Beta(1,1), 'α_{j, t}, β_{j, t} = { α_{j, t} + 1, high bid policy; β_{j, t} + 1, low bid policy }'; full-model hyperparameter update: 'α_{j, t+1} = a_{j, t} ∙ (γ_high − AIA ∙ U_advan_{j, t}) ∙ CA_high + (1 − CA_high) ∙ a_{k, t}' and 'β_{j, t+1} = β_{j, t} ∙ (γ_low − DIA ∙ U_disadvan_{j, t}) ∙ CA_low + (1 − CA_low) ∙ β_{k, t}'; belief mean 'μ_{j, t} = (α_{j, t})/(α_{j, t} + β_{j, t})'; choice 'p(high bid) = e^{ζ*μ_{j, t}} / (e^{ζ*μ_{jt}} + e^{ζ*ψ})', 'p(low bid) = 1 − p(high bid)'. Beliefs are not incremented after miscoordination trials.
```

**Social term (LLM generated):**

```text
Social preferences (Fehr-Schmidt inequity aversion) and credit assignment both enter the update above. Utility terms (Methods, 'Social preferences'): 'U_advan_{j, t} = { (A1 money − A2 money)/max difference, A1 money > A2 money; 0, A1 money < A2 money }' and 'U_disadvan_{j, t} = { 0, A1 money > A2 money; (A2 money − A1 money)/max difference, A1 money < A2 money }' (max difference = $16). Credit assignment (Methods, 'Credit assignment'): 'a_{k, t} = sum(a_j other, t)/(n − 1)', 'β_{k, t} = sum(β_j other, t)/(n − 1)', where k denotes the set of unobserved partner agents; 'CA values of 0 would form a single coordination policy to implement with all agents... CA values of 1 reflect maximal policy differentiation'.
```

**Social parameter(s):** CA_low and CA_high [S]: credit-assignment precision, the degree to which beliefs about a partner are kept separate from (1) versus mixed with (0) the average beliefs about the other partners; CA_low indexes aversive overgeneralization (GA reduced CA_low; SA increased CA_low and CA_high). DIA and AIA [S]: Fehr-Schmidt disadvantageous and advantageous inequity aversion, which decay the coordination policy in proportion to the earnings difference (SA reduced DIA, indexing increased acceptance of disadvantageous offers to avoid social friction). All learning is about a social partner's policy, so gamma_high/gamma_low are also social-context learning parameters, but the authors treat CA and IA as the social mechanisms.

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| Model 1: Decay (base model; Lamba et al., 2020, 2024) | beta-Bernoulli Bayesian belief updating with valence-dependent decay, softmax with bias | 4 | AIC (delta-AIC relative to each participant's best-fitting model) |
| Model 2: Decay-IA | as model 1 plus Fehr-Schmidt inequity-aversion utility terms decaying the coordination policy | 6 | AIC |
| Model 3: Decay-CA | as model 1 plus credit-assignment mixing of each partner's beliefs with the mean of the other partners' beliefs | 6 | AIC |
| Model 4: CA-IA (control; decay fixed at 1) | credit assignment plus inequity aversion without free decay | 6 | AIC |
| Model 5: Decay-CA-IA (full model; WINNER) | decay + credit assignment + inequity aversion | 8 | AIC (lowest delta-AIC in the set, Fig. 5A) |
| Lagged logistic regressions (partner-specific and partner-irrelevant, lags 1-3), fitted per participant | logistic regression (model-free approximation of credit assignment; not part of the model comparison) | 3 slopes per participant per analysis | none (coefficients tested against zero and regressed on GA and SA) |

**Comparison metric:** AIC (delta-AIC between each participant's best-fitting model and each of the five nested models, minimized; Bayesian log-likelihood = negative sum of log choice probabilities)

**Fitting method:** individual-level-fit (maximum likelihood by gradient descent, 20 iterations per participant, in MATLAB 2022a); anxiety scores not included in fitting

**Fitted data:** choice behavior (binary high vs low bid on each of 160 trials, including miscoordination trials)

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | Yes |
| 3. Simulate, simulate, simulate | Partial |
| 4. Fit the parameters | Yes |
| 5. Check parameter recovery | Yes |
| 6. Check model recovery | No |
| 7. Fit real data and compare models | Yes |
| 8. Validate the winning model | Yes |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | No |

## Implementation level

**fMRI model type:** none

**Analysis type:** N/A

**Contrasts:**

- N/A (no neuroimaging)

**Key regions:** N/A (no neuroimaging)

### Peak coordinates (MNI)

N/A (no neuroimaging)

## Study methodology, limitations and future directions

**Field of study:** Psychiatry / Computational psychiatry

**Method:** behavioural (online; Prolific, jsPsych/JATOS)

**Population:** general population online adults (Prolific, US) with dimensional self-reported generalized and social anxiety; subclinical/clinical-cutoff subgroups defined by questionnaires, no diagnosis (not reported)

**Sample size:** N = 723 analyzed (744 recruited on Prolific, 21 excluded for failing attention checks); 3 further participants omitted from the logistic regression analyses; subgroups above clinical cut-offs for GA only N = 112 and SA only N = 57; US residents, English proficient; age and gender not reported

**Publication type:** preprint

**Preregistered:** Yes (Open Science Framework, prior to data collection: sample size, exclusion criteria, analyses, predicted behavioral and computational effects; links https://osf.io/ywaq6 and https://osf.io/9u32k)

**Code / repository:** not reported

**Limitations (from the paper):**

- predetermined categories capture only some of the phenotypical structure underlying anxiety subtypes
- the current task used deterministic computer-controlled agents to control variance in partner game play
- because these strategies were predetermined and fixed, participant strategies could not influence their partners' game play, which could be a major factor in shaping strategic choice
- our study did not include punishment as a possible outcome (e.g., shock) but incorporated negative outcomes, such as earning less than a partner
- we did not estimate valence-specific updating effects in our regression analyses due to insufficient data to reliably estimate separate coefficients by valence
- follow-up work should test whether GA-related aversive overgeneralization extends to nonsocial domains
- follow-up work should focus on whether these observable differences in task performance meaningfully translate to specific sources of distress for anxious individuals in their daily lives

**Future directions (from the paper):**

None recorded.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: partly; target: social; context: social |
| Algorithmic | structural; target |
| Neural | no imaging |

## Fields flagged low or medium confidence

- model_params mean values (read approximately from Fig. S2 bar heights, not printed; LOW); learning_mode_description (source/target coding is my inference; the paper frames the target as the 'coordination policy' with each agent, which is the complement of the partner's policy; MEDIUM); model_mb_mf (authors call it Bayesian RL and motivate it from model-free RL; coded Bayesian; MEDIUM); wc_rule3 (simulation reported only from fitted parameters, not before fitting; scored Partial; MEDIUM); wc_rule10 (preregistered but no data/code sharing statement found; scored No; MEDIUM); how_model_fit ('gradient descent', '20 iterations'; interpreted as individual MLE with 20 restarts; MEDIUM); publication year 2026 taken from the manifest (v2 of the PsyArXiv preprint); the text carries no date (MEDIUM); effect_size (only test statistics for the anxiety effects; HIGH that none are reported); population_age_range (not reported; HIGH that it is absent)

---

Study ID `eaad0dd30c1b64932_s1` · [Open this study on the review website](../index.html#paper/lamba2026a)
