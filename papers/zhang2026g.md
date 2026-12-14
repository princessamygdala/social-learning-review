# Zhang et al. (2026), Study 2 of 2

**Learning to adaptively cooperate through social interactions during childhood and adolescence**

Zhang, R., Zhang, L., Hao, X.-M., Dreher, J.-C., & Qu, C. (2026). Learning to adaptively cooperate through social interactions during childhood and adolescence. npj Science of Learning. Advance online publication. https://doi.org/10.1038/s41539-026-00423-9

2026 · peer-reviewed journal (article in press, unedited accepted manuscript) · [DOI: 10.1038/s41539-026-00423-9](https://doi.org/10.1038/s41539-026-00423-9)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 1

Studies in this paper: [Study 1](zhang2026f.md) · Study 2

Tags: Wilson–Collins validated (simulation, parameter and model recovery, posterior predictive checks), behavioral, Children, Developmental psychology

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Research question (LLM generated):** Whether school-age children and adolescents rely more on reward-based or on belief-based reinforcement learning when adapting their choices to high- and low-competitive opponents, and how that reliance changes with age.

**Study focus (LLM generated):** Development of cooperation learning in a repeated social dilemma from middle childhood to adolescence: school-age children and adolescents (grades 1-2, 4-5, 7-9, 10-12) learning to adapt Swerve/Go-straight choices to high- vs low-competitive opponents in a Chicken game; age-related shift in relative support for reward-based versus belief-based reinforcement learning

**Task description:** Children and adolescents in four grade groups (grades 1-2, 4-5, 7-9, 10-12) played a computerized Chicken game believing they faced other children online: on each trial they chose Swerve or Go straight against one of two opponents shown by avatar, then saw both choices and a point payoff with the full ordering GS > SS > SG > GG, where a mutual Go-straight crash cost points. The high-competitive opponent (70% Go straight) and low-competitive opponent (30% Go straight) were randomly intermixed across 100 trials (50 per opponent, five blocks), and points were converted to money.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | other (pre-programmed opponent) and joint outcome: opponent's Swerve/Go-straight choice (belief-based winning model, grades 4-12) and the point payoff jointly determined by both choices (reward-based winning model, grades 1-2) |
| Target (learns about) | other: each opponent's probability of Swerving / competitiveness (grades 4-12, M2-3); value of own actions against each opponent (grades 1-2, M1-3) |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | alpha_h, alpha_l, θ, β (M2-3 belief-based for grades 4-5, 7-9 and 10-12; M1-3 reward-based with the same four parameters for grades 1-2) |
| Y, fit to | choice behavior (trial-by-trial Swerve vs Go straight) |

## Computational level

**Players:** Single agent (participant), two targets (two pre-programmed opponents, HCO and LCO, presented as peer children with avatars); dyadic play, opponents randomly intermixed trial by trial

**Agent constellation:** Dyadic-interactive

**Topic (LLM generated):** Social exchange; Mentalizing and social inference; Learning strategies, modalities and selection; Cooperation, collaboration and coordination; Competition; Strategic and recursive reasoning; Strategy arbitration and selection

**Agent goal:**

- Prediction: Predicting whether each opponent will Swerve or Go straight on the next trial (belief-based M2-3, the best-supported model for grades 4-12: probability p updated from the observed opponent action with opponent-specific learning rates)
- Inference: Inferring each opponent's competitiveness from their choice history (post-task detection questions answered correctly by 67-82% per grade group); a second-order belief model of the opponent's inference about the participant was tested and not supported
- Evaluation: Evaluating the value of Swerve versus Go straight against each opponent, from the payoff matrix weighted by the predicted opponent action (belief-based, grades 4-12) or from experienced point rewards (reward-based M1-3, grades 1-2)
- Action / policy: Choosing Swerve or Go straight on each of 100 trials, with a Swerve-preference parameter theta (negative in grades 1-2, 7-9 and 10-12, positive in grades 4-5) and temperature beta

**Partner type:** artificial (Two preprogrammed opponents (Go straight on 70% versus 30% of trials) presented as other children playing online, each shown by avatar, randomly intermixed across trials)

**Setting:** lab

**Stimuli:** Cartoon cars at an intersection, participant and opponent avatars, opponent image (1500 ms), point feedback (gains and losses, e.g., a crash costing 30 points); E-Prime 2.0; BIS/BAS questionnaire

### Main results and effect sizes

- Opponent x Block interaction on cooperation (Swerve) rate, F(3.75, 532.48) = 2.84, partial eta-squared = 0.02: more Swerve against HCO than LCO in block 2 (d = -0.34), block 3 (d = -0.35), block 4 (d = -0.42) and block 5 (d = -0.53), not in block 1; no Grade x Opponent or Grade x Opponent x Block interaction, so opponent differentiation was similar across grades
- Grade x Block interaction, F(12, 568) = 2.55, partial eta-squared = 0.05: grades 1-2 cooperated less than grades 4-5 in blocks 3-5 (d = -0.89, -0.99, -0.89) and less than grades 7-9 in blocks 4-5 (d = -0.79, -0.98)
- Main effects of Opponent, F(1, 568) = 32.39, partial eta-squared = 0.18 (HCO > LCO, d = -0.35), and Grade, F(3, 142) = 10.19, partial eta-squared = 0.17 (grades 1-2 below grades 4-5, d = -0.81; 7-9, d = -0.67; 10-12, d = -0.46); cooperation peaked in grades 4-5
- Model comparison (LOOIC, stacking BMA, PPC), by grade group: grades 1-2 reward-based family best, M1-3 (LOOIC = 4520.28; PPC r_LCO = 0.69, r_HCO = 0.68); grades 4-5 belief-based family best, M2-3 (LOOIC = 4604.05; r = 0.74 / 0.75); grades 7-9 belief-based M2-3 (LOOIC = 5223.59; r = 0.70 / 0.75); grades 10-12 M2-3 slightly lower LOOIC (3829.76; r = 0.60 / 0.80) but model weights non-decisive versus the reward-based model; M3 second-order belief models did not justify their extra parameters; PSIS-LOO diagnostics not uniformly ideal for complex variants, so authors interpret as relative support
- Opponent-specific learning rates (Bayesian Wilcoxon, all BF10 > 100): grades 1-2 alpha_l (M = 0.09) > alpha_h (M = 0.05); grades 4-5 alpha_h (0.015) > alpha_l (0.009); grades 7-9 alpha_h (0.019) > alpha_l (0.008); grades 10-12 alpha_l (0.012) > alpha_h (0.010)
- Across grades 4-12, alpha_l was higher in grades 4-5 than 7-9 and highest in grades 10-12; alpha_h peaked in grades 7-9 (all BF10 > 100)
- Preference theta: negative (Go straight) in grades 1-2 (M = -0.57, SD = 0.11), 7-9 (M = -0.05) and 10-12 (M = -0.18), positive (Swerve) in grades 4-5 (M = 0.06); theta declined from grades 4-5 to 10-12 (BF10 > 100); inverse temperature lowest (most random) in grades 1-2 (M = 0.80, SD = 0.76)
- Individual-level theta predicted mean cooperation rate, B = 0.24, R-squared = 0.96, 95% CI [0.239, 0.254]
- BAS scores differed by grade, F(3, 137) = 8.00, partial eta-squared = 0.15 (grades 1-2 above 4-5, d = 1.01, and 7-9, d = 0.92); in a regression theta ~ Grade + BAS, grade beta = 0.11 and BAS beta = -0.07 (higher reward sensitivity, more Go straight)
- Post-task detection questions answered fully correctly by 82% (grades 1-2), 67% (4-5), 73% (7-9) and 70% (10-12)

**Effect sizes:**

- partial eta-squared: Opponent x Block 0.02, Grade x Block 0.05, Opponent 0.18, Grade 0.17, BAS by grade 0.15; Cohen's d: HCO vs LCO blocks 2-5 -0.34, -0.35, -0.42, -0.53, overall -0.35; grades 1-2 vs 4-5 blocks 3-5 -0.89, -0.99, -0.89; vs 7-9 blocks 4-5 -0.79, -0.98; grade main effect 1-2 vs 4-5 -0.81, vs 7-9 -0.67, vs 10-12 -0.46; BAS grades 1-2 vs 4-5 d = 1.01, vs 7-9 d = 0.92; BF10 > 100 for all learning-rate, theta and temperature comparisons; R-squared = 0.96 (theta predicting cooperation, B = 0.24); regression betas: grade 0.11, BAS -0.07 on theta; PPC r by group 0.60-0.80

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (two pre-programmed opponents presented as same-age, same-gender children) together with self; the point payoff on each trial is determined jointly by both players' choices [social, joint] |
| Source content | action/policy (opponent's Swerve vs Go straight, O_t, the update signal in the belief-based winning model for grades 4-12) and outcomes (points, the update signal in the reward-based winning model for grades 1-2) [joint] |
| Target type | other (each of two opponents; separate learning rates alpha_h and alpha_l) [social] |
| Target content | action/policy (opponent's probability p_t of Swerving), from which the expected value of own actions is derived via the payoff matrix; for grades 1-2 the winning model instead learns the value of own actions against each opponent [social] |

## Algorithmic level

**Winning model:** Grade-dependent. Grades 4-5, 7-9 and (with non-decisive weights) 10-12: M2-3 belief-based model with opponent-specific learning rates and Swerve preference: p_t+1 = p_t + alpha_(h|l) (O_t - p_t); V_Swerve = p_t SS + (1 - p_t) SG; V_GoStraight = p_t GS + (1 - p_t) GG; P(Swerve) = 1/(1 + exp(-(beta EV + theta))). Grades 1-2: M1-3 reward-based Rescorla-Wagner with two learning rates + theta (as in Study 1). Group-level means: grades 1-2 alpha_h = 0.05, alpha_l = 0.09, theta = -0.57, beta = 0.80; grades 4-5 alpha_h = 0.015, alpha_l = 0.009, theta = 0.06; grades 7-9 alpha_h = 0.019, alpha_l = 0.008, theta = -0.05; grades 10-12 alpha_h = 0.010, alpha_l = 0.012, theta = -0.18 (betas for grades 4-12 not given numerically in main text)

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Delta-rule belief updating of opponent action probability with payoff-matrix expected value (fictitious-play type; Hampton et al. 2008 / Zhu et al. 2012 lineage) for grades 4-12; Rescorla-Wagner reward-based updating for grades 1-2; hierarchical Bayesian estimation

**Class:** belief updating about the opponent's policy feeding expected-value choice (grades 4-12); prediction error learning of own action values (grades 1-2)

**MB / MF / Bayesian:** MB for grades 4-12 (belief-based M2-3: values derived from the payoff matrix and a tracked opponent policy; authors frame belief tracking as model-based); MF for grades 1-2 (reward-based M1-3)

**Learning algorithm class (LLM generated):** model-based RL

**Parameters** ([S] marks a social parameter):

- alpha_h [S] (learning rate vs high-competitive opponent, [0,1]); alpha_l [S] (learning rate vs low-competitive opponent); theta (Swerve preference, prior N(0,1)); beta (inverse temperature, [0,10]). Group means by grade: 1-2 alpha_h 0.05 (SD 0.10), alpha_l 0.09 (SD 0.03), theta -0.57 (SD 0.11), beta 0.80 (SD 0.76); 4-5 alpha_h 0.015 (SD 0.02), alpha_l 0.009 (SD 0.03), theta 0.06 (SD 0.12); 7-9 alpha_h 0.019 (SD 0.02), alpha_l 0.008 (SD 0.02), theta -0.05 (SD 0.11); 10-12 alpha_h 0.010 (SD 0.02), alpha_l 0.012 (SD 0.02), theta -0.18 (SD 0.13). The M3 kappa (second-order belief weight) was estimated but M3 was not selected. Priors: mu ~ N(0,1), sigma ~ half-Cauchy(0,3)

**Update rule (LLM generated):**

```text
"V_{t+1} = V_t + α(R_t − V_t) (1)"; "EV = V^{Swerve} − V^{Go Straight} (2)"; "P(Swerve) = 1 / (1 + e^{−β*EV}) (3)"; with the preference term of M1-3: "P(Swerve) = 1 / (1 + e^{−(β*EV+θ)}) (4)". Belief-based family (M2): "p_{t+1} = p_t + α(O_t − p_t) (5)"; "V^{Swerve} = p_t × SS + (1 − p_t) × SG (6)"; "V^{Go Straight} = p_t × GS + (1 − p_t) × GG (7)"; "EV = 1 − 3p_t (8)". Second-order belief family (M3, not selected): "p_{t+1} = p_t + α(O_t − p_t) + κ(Q_t − q_t) (9)"; "q_t = 1/3 + (1/(3β)) log((1 − p_t)/p_t) (10)". Location: main text, Methods, 'Computational modeling'.
```

**Social term (LLM generated):**

```text
The learned variable is itself the social one: "we assumed that participants tracked the opponent's probability p_t (with an initial p = 0.5) of choosing Swerve. O_t is the observed action of opponents, equal to 1 if the opponent chose Swerve and equal to 0 if the opponent chose Go Straight" — "p_{t+1} = p_t + α(O_t − p_t) (5)", feeding "V^{Swerve} = p_t × SS + (1 − p_t) × SG (6)" and "V^{Go Straight} = p_t × GS + (1 − p_t) × GG (7)"; α = α_h or α_l according to opponent type; θ enters the choice rule as in Eq. 4. (Main text, Methods, 'Computational modeling'.)
```

**Social parameter(s):** alpha_h and alpha_l: opponent-specific learning rates on the belief about the opponent's Swerve probability (M2-3) or on own action values (M1-3); the belief p_t itself is a social latent variable (opponent's policy); theta: preference for the cooperative action (Swerve)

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
| M3-1 second-order belief, one learning rate + kappa | influence model: p_t+1 = p_t + alpha (O_t - p_t) + kappa (Q_t - q_t); q_t equation modified for the Study 2 payoff matrix (given only in Supplementary Materials, not accessible) | 3 | LOOIC |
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

**Method:** behavioural (computerized task in a school classroom; BIS/BAS scales)

**Population:** typically developing children and adolescents (healthy), four grade groups (6.64-17.04 years (grades 1-2 M = 7.7; 4-5 M = 11.08; 7-9 M = 13.95; 10-12 M = 16.1))

**Sample size:** N = 146 analyzed (148 recruited, 2 excluded for technical malfunction): grades 1-2 N = 39 (6.64-8.6 years, M = 7.7, SD = 0.65, 15 girls); grades 4-5 N = 36 (9.38-12.67 years, M = 11.08, SD = 0.75, 19 girls); grades 7-9 N = 41 (12.8-15.43 years, M = 13.95, SD = 0.64, 28 girls); grades 10-12 N = 30 (15.27-17.04 years, M = 16.1, SD = 0.47, 17 girls); Chinese schools; power 99% for f = 0.25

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
| Algorithmic | parametric; source+target |
| Neural | no imaging |

## Fields flagged low or medium confidence

- citation volume/article number (article in press; HIGH on authors, year, journal, DOI); winning_model (grade-dependent; for grades 10-12 the authors describe support as partial and non-decisive; MEDIUM); model_family and model_class (two families depending on grade; MEDIUM); model_mb_mf (authors' own MF/MB framing of reward- vs belief-based; MEDIUM); learning_mode_description (source/target coding is my inference from the model equations; MEDIUM); exact Study 2 payoff values unknown (only GS > SS > SG > GG and a 30-point crash cost; LOW on any numeric reconstruction, none attempted); beta values for grades 4-12 not reported numerically (only ordinal comparisons; MEDIUM); n_params per model my own count (MEDIUM); wc_rule5 Partial because recovery figure is in inaccessible supplement (MEDIUM); wc_rule3 Partial (LOW)

---

Study ID `ed92e4b7018ea35fa_s2` · [Open this study on the review website](../index.html#paper/zhang2026g)
