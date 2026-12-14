# Zhang et al. (2026), Study 1 of 2

**Learning to adaptively cooperate through social interactions during childhood and adolescence**

Zhang, R., Zhang, L., Hao, X.-M., Dreher, J.-C., & Qu, C. (2026). Learning to adaptively cooperate through social interactions during childhood and adolescence. npj Science of Learning. Advance online publication. https://doi.org/10.1038/s41539-026-00423-9

2026 · peer-reviewed journal (article in press, unedited accepted manuscript) · [DOI: 10.1038/s41539-026-00423-9](https://doi.org/10.1038/s41539-026-00423-9)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 1

Studies in this paper: Study 1 · [Study 2](zhang2026g.md)

Tags: Wilson–Collins validated (simulation, parameter and model recovery, posterior predictive checks), behavioral, Children, Developmental psychology

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Research question (LLM generated):** Whether preschoolers adapt their cooperative and competitive choices to opponents with different behavioral tendencies in a repeated social dilemma, and whether this adaptation is better explained by reward-based or belief-based reinforcement learning.

**Study focus (LLM generated):** Development of cooperation learning in a repeated social dilemma: preschoolers learning to adapt Swerve/Go-straight choices to high- vs low-competitive opponents in a child-friendly Chicken game; comparison of reward-based versus belief-based reinforcement learning accounts

**Task description:** Preschoolers played a child-friendly Chicken game on a computer, believing they were playing online with other children: on each trial two cars approached an intersection and the child chose Swerve or Go straight, then saw both choices and a flower payoff (GS > SS = SG > GG, no losses). They played 40 trials against a high-competitive opponent (70% Go straight) and 40 against a low-competitive opponent (30% Go straight) in separate counterbalanced blocks (4 blocks of 10 trials per opponent, 80 trials), with stickers awarded according to flowers earned.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | other (pre-programmed opponent) and joint outcome: opponent's Swerve/Go-straight choice and the flower payoff jointly determined by both choices |
| Target (learns about) | other: each opponent's competitiveness (tendency to Go straight), expressed in the winning model as the value of own Swerve vs Go-straight against that opponent |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | alpha_h, alpha_l, θ (Swerve preference), β (inverse temperature) |
| Y, fit to | choice behavior (trial-by-trial Swerve vs Go straight) |

## Computational level

**Players:** Single agent (participant), two targets (two pre-programmed opponents, HCO and LCO, presented as peer children with their own avatars); dyadic play, opponents blocked

**Agent constellation:** Dyadic-interactive

**Topic (LLM generated):** Social exchange; Mentalizing and social inference; Learning strategies, modalities and selection; Cooperation, collaboration and coordination; Competition; Strategic and recursive reasoning; Strategy arbitration and selection

**Agent goal:**

- Prediction: Predicting whether each opponent will Swerve or Go straight on the next trial (belief-based family: tracked probability p updated from the observed opponent action; not the winning family for preschoolers)
- Inference: Inferring each opponent's competitiveness (high versus low tendency to Go straight) from their choice history, checked post-task by asking which action each opponent showed more often
- Evaluation: Evaluating the value of Swerve versus Go straight against each opponent, either from experienced flower rewards (reward-based M1-3, the winning model, with separate learning rates for the two opponents) or from the payoff matrix weighted by the opponent's predicted action
- Action / policy: Choosing Swerve (cooperate) or Go straight (compete) on each trial, with a preference parameter theta for Swerve and temperature beta

**Partner type:** artificial (Two preprogrammed opponents (Go straight on 70% versus 30% of trials, E-Prime) presented as other children of the same age and gender playing online, each with an avatar)

**Setting:** lab

**Stimuli:** Cartoon cars at an intersection, self-selected avatars for participant and opponent, opponent image (1500 ms), small red flowers as reward feedback (green = flowers, red = no payoff); E-Prime 2.0

### Main results and effect sizes

- Opponent x Block interaction on cooperation (Swerve) rate, F(2.29, 117.14) = 4.00, partial eta-squared = 0.07: higher cooperation against HCO than LCO in block 3 (d = -0.39) and block 4 (d = -0.46), not in blocks 1-2; against HCO cooperation rose from block 1 to block 4 (d = -0.34)
- Main effect of Opponent, F(1, 153) = 11.77, partial eta-squared = 0.18; more Swerve against HCO than LCO (d = -0.24); no main effect of Block
- Model comparison (LOOIC): all learning models beat M0; models with theta beat those without; learning + preference models beat preference-only M4; M1-3 (reward-based, two learning rates + preference) was the best model (LOOIC = 4564.48); PPC trial-level correlations r_LCO = 0.86, r_HCO = 0.85; model recovery supported identifiability (Figure 2b)
- Group-level learning rate higher for HCO (M = 0.32, SD = 0.11, 95% HDI [0.105, 0.561]) than LCO (M = 0.20, SD = 0.15, 95% HDI [0.00002, 0.519]); Bayesian Wilcoxon BF10 > 100
- Preference theta > 0 (Swerve preference), M = 0.09, SD = 0.19, BF+0 > 100; low inverse temperature (M = 0.37, SD = 0.15) indicating exploratory choice
- Individual-level theta predicted mean cooperation rate, B = 0.17, R-squared = 0.91, 95% CI [0.159, 0.189]
- Language development quotient (CNBS) correlated negatively with theta, r = -0.30
- 26 of 52 children (50%) answered both post-task opponent-detection questions correctly (chance 25%)

**Effect sizes:**

- partial eta-squared: Opponent x Block 0.07, Opponent main effect 0.18; Cohen's d: HCO vs LCO block 3 -0.39, block 4 -0.46, overall -0.24, HCO block 4 vs block 1 -0.34; BF10 > 100 (alpha_h vs alpha_l), BF+0 > 100 (theta > 0); R-squared = 0.91 (theta predicting cooperation, B = 0.17); r = -0.30 (language DQ with theta); PPC r = 0.86 (LCO), 0.85 (HCO)

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (pre-programmed opponent presented as a same-age, same-gender child) together with self; the payoff on each trial is determined jointly by both players' choices [social, joint] |
| Source content | outcomes (flower reward, jointly determined) and action/policy (opponent's Swerve vs Go straight, visible in feedback) [joint] |
| Target type | other (each of two opponents; separate learning rates alpha_h and alpha_l) [social] |
| Target content | action/policy (opponent's competitiveness / tendency to Go straight); in the winning reward-based model this is operationalized as the value of the participant's own Swerve vs Go-straight actions against each opponent [social] |

## Algorithmic level

**Winning model:** M1-3: Rescorla-Wagner reward-based model with opponent-specific learning rates and a Swerve-preference term. V_t+1 = V_t + alpha_(h|l) (R_t - V_t); EV = V_Swerve - V_GoStraight; P(Swerve) = 1/(1 + exp(-(beta EV + theta))). Group-level means: alpha_h = 0.32, alpha_l = 0.20, theta = 0.09, beta = 0.37

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Rescorla-Wagner (delta-rule value updating with softmax choice and additive preference bias); hierarchical Bayesian estimation

**Class:** prediction error learning of own action values, conditioned on opponent identity

**MB / MF / Bayesian:** MF (winning model M1-3 is model-free reward-based updating; the competing M2 belief-based family derives action values from the payoff matrix and tracked opponent policy, which the authors describe as model-based)

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- alpha_h [S] (learning rate vs high-competitive opponent, range [0,1]; group mean 0.32, SD 0.11); alpha_l [S] (learning rate vs low-competitive opponent; group mean 0.20, SD 0.15); theta (Swerve preference, prior N(0,1); group mean 0.09, SD 0.19); beta (inverse temperature, range [0,10]; group mean 0.37, SD 0.15). Individual-level parameters drawn from group normal distributions with mu ~ N(0,1) and sigma ~ half-Cauchy(0,3)

**Update rule (LLM generated):**

```text
"V_{t+1} = V_t + α(R_t − V_t) (1)"; "EV = V^{Swerve} − V^{Go Straight} (2)"; "P(Swerve) = 1 / (1 + e^{−β*EV}) (3)"; with the preference term of M1-3: "P(Swerve) = 1 / (1 + e^{−(β*EV+θ)}) (4)". Belief-based family (M2): "p_{t+1} = p_t + α(O_t − p_t) (5)"; "V^{Swerve} = p_t × SS + (1 − p_t) × SG (6)"; "V^{Go Straight} = p_t × GS + (1 − p_t) × GG (7)"; "EV = 1 − 3p_t (8)". Second-order belief family (M3, not selected): "p_{t+1} = p_t + α(O_t − p_t) + κ(Q_t − q_t) (9)"; "q_t = 1/3 + (1/(3β)) log((1 − p_t)/p_t) (10)". Location: main text, Methods, 'Computational modeling'.
```

**Social term (LLM generated):**

```text
"Based on M1-2, M1-3 added parameter θ~Norm(0,1) to capture the preference of Swerve option (Eq. 4)." — "P(Swerve) = 1 / (1 + e^{−(β*EV+θ)}) (4)" (main text, Methods, 'Computational modeling'). The two social learning rates enter Eq. 1 as α = α_h against the high-competitive opponent and α = α_l against the low-competitive opponent: "M1-2 posited the existence of two learning rates α_h and α_l, specifically attributed to different opponents." Group means (Study 1): α_h = 0.32, α_l = 0.20, θ = 0.09, β = 0.37.
```

**Social parameter(s):** alpha_h and alpha_l: opponent-specific learning rates that let the update from each outcome depend on which social partner (competitive vs cooperative) the child faces; theta: preference for the cooperative action (Swerve), interpreted by the authors as a cooperative orientation

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| M0 non-learning | no learning (alpha = 0); softmax over fixed values | 1 | LOOIC (hierarchical Bayesian, RStan) |
| M1-1 reward-based, one learning rate | Rescorla-Wagner: V_t+1 = V_t + alpha (R_t - V_t); P(Swerve) = 1/(1 + exp(-beta EV)), EV = V_Swerve - V_GoStraight | 2 | LOOIC |
| M1-2 reward-based, two learning rates (alpha_h HCO, alpha_l LCO) | Rescorla-Wagner | 3 | LOOIC |
| M1-3 reward-based, two learning rates + Swerve preference theta | Rescorla-Wagner; P(Swerve) = 1/(1 + exp(-(beta EV + theta))) | 4 | LOOIC |
| M2-1 belief-based, one learning rate | delta-rule belief tracking of opponent's P(Swerve): p_t+1 = p_t + alpha (O_t - p_t); V_Swerve = p_t SS + (1 - p_t) SG; V_GoStraight = p_t GS + (1 - p_t) GG (fictitious-play type) | 2 | LOOIC |
| M2-2 belief-based, two learning rates | delta-rule belief tracking | 3 | LOOIC |
| M2-3 belief-based, two learning rates + Swerve preference theta | delta-rule belief tracking + preference term in softmax | 4 | LOOIC |
| M3-1 second-order belief, one learning rate + kappa | influence model: p_t+1 = p_t + alpha (O_t - p_t) + kappa (Q_t - q_t); q_t = 1/3 + (1/(3 beta)) log((1 - p_t)/p_t) | 3 | LOOIC |
| M3-2 second-order belief, two learning rates + kappa | influence model | 4 | LOOIC |
| M3-3 second-order belief, two learning rates + kappa + theta | influence model + preference term | 5 | LOOIC |
| M4-1 preference-only baseline (reward-based family) | static bias: theta + beta, no trial-by-trial updating | 2 | LOOIC |
| M4-2 preference-only baseline (belief-based family) | static bias: theta + beta, no trial-by-trial updating | 2 | LOOIC |

**Comparison metric:** LOOIC (PSIS-LOO via R package loo), Bayesian model averaging with stacking weights within each model family to compare family-level support, then best sub-model within the winning family; posterior predictive check (trial-level Pearson r between observed and simulated cooperation rates); model recovery (confusion matrix); parameter recovery (30 iterations, reported in supplement)

**Fitting method:** group-level-fit and individual-level-fit (hierarchical Bayesian MCMC in RStan; 4 chains, 3000 warmup + 1000 sampling iterations; Rhat < 1.1)

**Fitted data:** choice behavior (trial-by-trial Swerve vs Go straight)

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | Yes |
| 3. Simulate, simulate, simulate | Partial |
| 4. Fit the parameters | Yes |
| 5. Check parameter recovery | Partial |
| 6. Check model recovery | Yes |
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

**Method:** behavioural (computerized task in a kindergarten classroom; CNBS developmental assessment)

**Population:** typically developing preschool children (healthy; CNBS developmental quotients all >= 70) (5.27-6.41 years (M = 5.88, SD = 0.34))

**Sample size:** N = 52 preschoolers analyzed (59 recruited, 7 excluded for technical malfunction); ages 5.27-6.41 years, M = 5.88, SD = 0.34; 26 girls; senior kindergarten in China; power 97% for f = 0.25

**Publication type:** peer-reviewed journal (article in press, unedited accepted manuscript)

**Preregistered:** Not reported

**Code / repository:** not reported

**Limitations (from the paper):**

- the present findings are based on a specific strategic interaction paradigm
- the developmental patterns observed here may depend on the structure of the task and payoff matrix
- future work using alternative paradigms will be important to further test the generality of these learning patterns
- because task variants were age-appropriate (simplified vs. full payoff matrix), we refrain from strong cross-study causal claims and emphasize within-study patterns
- the simplified payoff matrix for preschoolers reduced computational demands, whereas 6-8-year-olds faced a full matrix that included losses, which may have increased task difficulty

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

- citation volume/article number (article in press, no volume or article number yet; HIGH on authors, year, journal, DOI); payoff values for Study 1 (GS = 3, SS = SG = 1, GG = 0 inferred from Fig. 1 legend and equation 8, EV = 1 - 3p_t; MEDIUM); learning_mode_description target content (paper does not use source/target language; coding of 'opponent competitiveness' as action/policy is my inference; MEDIUM); model_mb_mf (authors call reward-based 'model-free' and belief-tracking 'model-based' in the Introduction; MEDIUM); wc_rule5 Partial because the recovery figure is in the inaccessible supplement (MEDIUM); wc_rule3 Partial (LOW; depends on whether recovery simulations count); effect sizes: d values are reported with SE and negative sign as given by JASP, direction described in text (HIGH); n_params counts per model are my count from the equations, not stated by the authors (MEDIUM)

---

Study ID `ed92e4b7018ea35fa_s1` · [Open this study on the review website](../index.html#paper/zhang2026f)
