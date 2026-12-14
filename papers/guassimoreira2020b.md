# Guassi Moreira et al. (2020), Study 2 of 2

**Is social decision making for close others consistent across domains and within individuals? (Study 2)**

Guassi Moreira, J. F., Tashjian, S. M., Galvan, A., & Silvers, J. A. (2020). Is social decision making for close others consistent across domains and within individuals? Journal of Experimental Psychology: General, 149(8), 1509-1526. https://doi.org/10.1037/xge0000719

2020 · peer-reviewed journal · [DOI: 10.1037/xge0000719](https://doi.org/10.1037/xge0000719)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 1

Studies in this paper: [Study 1](guassimoreira2020a.md) · Study 2

Tags: preregistered, behavioral, Adolescents, Psychology

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Research question (LLM generated):** Whether the parent-over-friend preferences and their consistency across the risk-taking, probabilistic learning and self-other similarity domains observed in Study 1 replicate in a larger, independent, preregistered confirmatory sample.

**Study focus (LLM generated):** Preregistered confirmatory replication of Study 1 in a larger independent sample: other-oriented social decision-making preferences between a nominated parent and a nominated friend across risky decision making, probabilistic reward learning on behalf of each close other, and self-other trait-similarity judgment. The learning component is prosocial/other-oriented reward learning, with a reinforcement learning model estimating parent-versus-friend reward weighting and recipient-specific learning rates.

**Task description:** An independent sample from the same subject pool nominated one parent and one close friend and completed the same three tasks as Study 1, with the change that most participants were assigned only two of the three tasks rather than all three, to reduce fatigue. Tasks, instructions, self-report measures, processing and computational and statistical models were otherwise identical to Study 1, and hypotheses were preregistered (osf.io/6278m).

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | world (four card decks) delivering point outcomes that accrue separately to one's nominated parent and nominated friend |
| Target (learns about) | which decks yield reward for the parent and which for the friend (separate anticipated-reward streams Q_parent and Q_friend per deck), plus the relative weighting of parent vs. friend reward in deck value |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | α (parent-friend reward weighting), lambda_P (parent learning rate), lambda_F (friend learning rate); softmax choice rule with no named or reported temperature parameter |
| Y, fit to | choice behavior (deck choices on 150 Social Gambling Task trials) |

## Computational level

**Players:** Single agent (participant), dyadic targets (one self-nominated parent and one self-nominated close friend; neither is present, neither acts, and neither receives real payoffs)

**Agent constellation:** Individual

**Topic (LLM generated):** Affective, moral and prosocial learning; Prosocial and altruistic learning; Social affiliation and relational value; Self-other distinction

**Agent goal:**

- Prediction: Predicting the anticipated reward for the parent and for the friend of each deck, updated by recipient-specific learning rates from the points each earned.
- Evaluation: Evaluating each deck's subjective value as the alpha-weighted combination of anticipated parent and friend rewards.
- Action / policy: Choosing which of four decks to draw from on each trial to earn points for parent and friend.

**Partner type:** human (One real parent and one real close friend nominated by the participant; absent, not acting, and receiving only hypothetical points.)

**Setting:** lab

**Stimuli:** Four colored card decks with probabilistic point feedback (Social Gambling Task); overturned cards with header information about number of loss cards and gain value (Columbia Card Task); ~120 trait adjectives rated on a 4-point Likert scale (Lexical Trait Judgment Task); running parent and friend point totals displayed on screen

### Main results and effect sizes

- Columbia Card Task: parent-over-friend preference replicated; participants were 19.92% more likely to favor their parent over their friend (beta = 0.182, SE = 0.034)
- Columbia Card Task task effects replicated: return (beta = 0.034, SE = 0.002) and risk (beta = -0.046, SE = 0.002)
- Relationship quality moderation replicated in both directions this time: greater parent relationship quality predicted greater parent preference (beta = 0.200, SE = 0.041) and greater friend relationship quality predicted greater friend preference (beta = -0.284, SE = 0.094)
- The Study 1 sex difference in social decision-making preference did NOT replicate (beta = 0.055, SE = 0.075)
- Social Gambling Task learning indices: parent preference replicated (M LI_parent = 26.67, SD = 26.81; M LI_friend = 14.47, SD = 29.58; Cohen's d = 0.385, noticeably smaller than Study 1's d = 0.566)
- Parent-friend reward weighting alpha was now marginally above the null value of 0.50 (M = 0.54, SD = 0.31; Cohen's d = 0.123)
- Parent and friend learning rates again did not differ (M lambda_parent = 0.34, SD = 0.36; M lambda_friend = 0.36, SD = 0.38; Cohen's d = -0.026)
- Excluding non-learners (N=109): learning index difference held (M LI_parent = 41.78, SD = 27.45; M LI_friend = 26.50, SD = 33.84; Cohen's d = 0.366); alpha similar in size but no longer marginal (M = 0.54, SD = 0.25; Cohen's d = 0.146); learning rates still did not differ (M lambda_parent = 0.41, SD = 0.35; M lambda_friend = 0.46, SD = 0.38; Cohen's d = -0.115)
- Lexical Trait Judgment Task: FAILED to replicate Study 1; self-parent and self-friend similarity did not differ (M parent = 0.721, SD = 0.13; M friend = 0.712, SD = 0.14; Cohen's d = 0.057); self-parent and self-friend similarity were related but less strongly than in Study 1 (r = .36 vs r = .61)
- Cross-domain replicated: parent learning index predicted marginally greater parent preference on the Columbia Card Task (beta = 0.009) and friend learning index predicted greater friend preference (beta = -0.009)
- Cross-domain partially replicated: alpha predicting Columbia Card Task preference was comparable in size to Study 1 but non-significant (beta = 0.295); it became marginal after excluding non-learners (beta = 0.908)
- Cross-domain not replicated: learning rates did not predict Columbia Card Task behavior in the full sample, though after excluding non-learners the friend learning rate did (beta = -0.232) while the parent learning rate did not
- Cross-domain not replicated: no systematic relationship between self-other similarity and Columbia Card Task preference, and none between Social Gambling Task metrics and self-other similarity; the one Study 1 link (self-friend similarity with parent learning index) failed to replicate (r = .12)

**Effect sizes:**

- Cohen's d = 0.385 (parent vs friend learning index, full sample); d = 0.366 (excluding non-learners); d = 0.123 and 0.146 (alpha vs 0.50, including/excluding non-learners); d = -0.026 and -0.115 (parent vs friend learning rate); d = 0.057 (self-parent vs self-friend similarity); 19.92% greater odds of favoring parent on the Columbia Card Task; fixed-effect betas: 0.182 (condition), 0.034 (return), -0.046 (risk), 0.200 (parent relationship quality), -0.284 (friend relationship quality), 0.055 (sex, ns), 0.009 / -0.009 (parent / friend learning index), 0.295 and 0.908 (alpha), -0.232 (friend learning rate, non-learners excluded); Pearson r = .36 (self-parent with self-friend similarity), r = .12 (failed replication). No model-fit effect sizes are reported for the reinforcement learning model.

### Source and target

| Role | Coded value |
|---|---|
| Source type | world (four colored card decks with fixed probabilistic contingencies; no social agent supplies information, and neither close other is present or acts) [non-social] |
| Source content | outcome (points won or lost by one's parent and by one's friend on each draw; parent and friend point totals shown on screen) [social] |
| Target type | world (deck reward contingencies) indexed to social recipients (parent, friend) - two separate anticipated-reward streams, Q_P and Q_F, are learned per deck [joint: non-social world + social other] |
| Target content | outcome (anticipated reward for the parent and anticipated reward for the friend), integrated into deck value by a social weighting parameter (alpha) [social] |

## Algorithmic level

**Winning model:** Same model as Study 1 (stated to be identical): V_ij = alpha*Q_Pij + (1 - alpha)*Q_Fij; Q_Pij = Q_Pi(j-1) + lambda_P*(R_Pj - Q_Pi(j-1)); Q_Fij = Q_Fi(j-1) + lambda_F*(R_Fj - Q_Fi(j-1)); softmax choice rule. Study 2 fitted means (full sample): alpha = 0.54 (SD 0.31), lambda_P = 0.34 (SD 0.36), lambda_F = 0.36 (SD 0.38). Excluding non-learners: alpha = 0.54 (SD 0.25), lambda_P = 0.41 (SD 0.35), lambda_F = 0.46 (SD 0.38). Only model fitted, so 'winning' means 'only'.

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Rescorla-Wagner / delta-rule reinforcement learning with a linearly weighted two-recipient value function and softmax choice rule

**Class:** prediction error learning combined with value integration across two beneficiaries (social weighting of anticipated outcomes)

**MB / MF / Bayesian:** MF

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- alpha [S] - parent-friend reward weighting, bounded 0-1; Study 2 mean 0.54 (SD 0.31) full sample, 0.54 (SD 0.25) excluding non-learners. lambda_P [S] - learning rate for anticipated parent reward; mean 0.34 (SD 0.36) full sample, 0.41 (SD 0.35) excluding non-learners. lambda_F [S] - learning rate for anticipated friend reward; mean 0.36 (SD 0.38) full sample, 0.46 (SD 0.38) excluding non-learners. As in Study 1, a softmax choice rule is used but no inverse-temperature parameter is named or reported.

**Update rule (LLM generated):**

$$
Q_{Pij} = Q_{Pi}(j-1) + \lambda _P(R_{Pj} - Q_{Pi}(j-1))
$$

**Social term (LLM generated):**

$$
V_{ij} = \alpha Q_{Pij} + (1 - \alpha )Q_{Fij}
$$

**Social parameter(s):** alpha - parent-friend reward weighting: the proportion of deck value derived from anticipated parent reward versus anticipated friend reward. lambda_P and lambda_F are recipient-specific learning rates indexing sensitivity to feedback about parent versus friend outcomes separately.

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| Delta-rule RL with parent-friend reward weighting and recipient-specific learning rates (Kwak et al., 2014 model) | Rescorla-Wagner / delta rule with weighted value integration and softmax | 3 | none - no alternative model was fitted and no model comparison metric is reported |

**Comparison metric:** None. Only one model was fitted; no BIC, AIC, LOOIC, exceedance probability, cross-validation, or likelihood-ratio test is reported anywhere in the main text.

**Fitting method:** individual-level-fit; parameters estimated per participant by minimizing the negative log likelihood with R's optim function, with starting values obtained via grid search (stated to be identical to Study 1)

**Fitted data:** choice behavior (deck choices on 150 Social Gambling Task trials)

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | No |
| 3. Simulate, simulate, simulate | No |
| 4. Fit the parameters | Yes |
| 5. Check parameter recovery | No |
| 6. Check model recovery | No |
| 7. Fit real data and compare models | No |
| 8. Validate the winning model | No |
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

**Field of study:** Psychology

**Method:** behavioural (in-lab computer tasks in PsychoPy plus questionnaires on Qualtrics)

**Population:** Healthy late adolescents and young adults (university undergraduate subject pool) (18-30 years eligibility window; M = 20.47, SD = 1.71)

**Sample size:** Total N=600 collapsed across the three tasks (448 female; M age = 20.47, SD = 1.71; eligibility 18-30 years and no prior participation in Study 1; 21% Hispanic/Latinx; 43% Asian, 28% White, 3% African American, 0.5% Native Hawaiian/Pacific Islander, 0.5% American Indian/Alaska Native, 12% Other, 7% mixed race, 6% refused). Sample sizes were set a priori at N=225 per task and most participants completed only two of the three tasks, giving cross-task cells of n=75. Analytic Ns: N=223 per single task (Columbia Card Task, Social Gambling Task, Lexical Trait Judgment Task); N=74 for cross-task analyses in Tables 3 and 4; N=109 for the Social Gambling Task after excluding non-learners; N=41 for cross-domain analyses after excluding non-learners. NOTE the internal inconsistency described in concerns: Table 2's note gives N=223 for a cross-task analysis that Tables 3 and 4 give as N=74.

**Publication type:** peer-reviewed journal

**Preregistered:** Yes - a priori hypotheses preregistered at osf.io/6278m and reprinted in the supplement; data and materials on OSF (osf.io/d42ar). Note the preregistration covers hypotheses and measures, not the computational model specification.

**Code / repository:** not reported

**Limitations (from the paper):**

- our use of a partially between-subjects task design (chosen to reduce the possibility of participant fatigue) yielded more modest sample sizes for cross-domain comparisons when compared to other social decision-making studies
- lack of a 'self' condition in the risk taking and probabilistic learning tasks - it was unclear how individuals prioritize between multiple close others compared to themselves, and some individuals may have viewed one of the two close others as being included as part of the self
- constraints on the generalizability of our results, such as regional/state differences in qualitative aspects of close relationships, cultural differences among different genders and ethnic groups, economic climate, and potential age differences
- our reinforcement learning model assumes learning for at least one close other - if a participant does not learn the task at all, the learning rate metrics may be unreliable, and it is difficult to tell if differences in learning rate results including and excluding nonlearners are due to this factor or chance
- our measurement of self-other similarity may have been inaccurate and the traits we selected were somehow antithetical to how individuals truly choose to define themselves and others
- many of the traits in the LTJT had nothing to do with semantic knowledge related to risk taking or probabilistic learning
- our data were not properly equipped to address cultural dynamics resting along dimensions such as collectivism-individualism
- simply because similar preferences emerged across value-based domains does not mean that the mechanisms or computations within each domain are identical
- there may be hidden moderators at the individual level (e.g., cognitive ability, reward sensitivity) that simultaneously explain between-domain variability and weaken group effects

**Future directions (from the paper):**

None recorded.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: partly; target: partly; context: social |
| Algorithmic | parametric; source+target |
| Neural | no imaging |

## Fields flagged low or medium confidence

- model_params - MEDIUM: the softmax inverse-temperature is neither named nor given a fitted value; the count of 3 free parameters is inferred from the three parameters actually reported. all_models_tested (n_params) - MEDIUM, same reason. sample_size - MEDIUM: the paper's own Ns are internally inconsistent (Table 2 note N=223 vs Tables 3-4 N=74 for structurally equivalent cross-task analyses), and the a priori 225-per-task figure does not multiply to the stated total of 600. learning_mode_description target type - MEDIUM: coded as joint world+other; the paper does not itself frame the target this way. model_family and model_class - HIGH: the equations are given explicitly in the Study 1 Methods and Study 2 states the models are identical. effect_size - HIGH where reported, but no confidence intervals are given anywhere. eligibility_flag - MEDIUM: judgment call, written so a reviewer can overturn it.

---

Study ID `93a79ab3b1e180dae_s2` · [Open this study on the review website](../index.html#paper/guassimoreira2020b)
