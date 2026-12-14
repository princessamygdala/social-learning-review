# Guassi Moreira et al. (2020), Study 1 of 2

**Is social decision making for close others consistent across domains and within individuals? (Study 1)**

Guassi Moreira, J. F., Tashjian, S. M., Galvan, A., & Silvers, J. A. (2020). Is social decision making for close others consistent across domains and within individuals? Journal of Experimental Psychology: General, 149(8), 1509-1526. https://doi.org/10.1037/xge0000719

2020 · peer-reviewed journal · [DOI: 10.1037/xge0000719](https://doi.org/10.1037/xge0000719)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 1

Studies in this paper: Study 1 · [Study 2](guassimoreira2020b.md)

Tags: behavioral, Adolescents, Psychology

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Research question (LLM generated):** Whether other-oriented social decision-making preferences favouring a parent over a friend are consistent across the risk-taking, probabilistic learning and self-other similarity domains, and whether individual differences in preference magnitude are conserved across domains within individuals (exploratory study).

**Study focus (LLM generated):** Other-oriented social decision-making preferences between two close others (a nominated parent vs. a nominated friend), tested across three domains: risky decision making, probabilistic reward learning on behalf of each close other, and self-other trait-similarity judgment. The learning component is prosocial/other-oriented reward learning: participants learn probabilistic deck-reward contingencies that pay out separately to their parent and to their friend, and the model estimates how they weight anticipated parent vs. friend reward and how fast they update anticipated reward for each close other.

**Task description:** Participants nominated one parent and one close friend, then completed three tasks: a 'hot' Columbia Card Task in which flipping cards produced gains for one close other and losses for the other (run order counterbalanced), a 150-trial Social Gambling Task in which they drew from four decks whose orthogonal 2x2 contingencies paid points separately to parent and friend (deck identities re-shuffled every 50 trials), and a Lexical Trait Judgment Task rating ~120 trait adjectives for self, parent, and friend. All rewards were hypothetical points; participants were told to treat them as consequential.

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

- Prediction: Predicting the anticipated reward for the parent (Q_P) and for the friend (Q_F) of each of the four decks, updated by separate learning rates from the points each close other actually earned.
- Evaluation: Evaluating the subjective value of each deck as a weighted combination of anticipated parent and friend rewards (V = alpha*Q_P + (1-alpha)*Q_F), where alpha is the parent-friend reward weighting.
- Action / policy: Choosing which of four decks to draw from on each of 150 trials (deck identities reshuffled every 50 trials) to earn points for parent and friend.

**Partner type:** human (One real parent and one real close friend nominated by the participant, made salient by writing memories and descriptors; neither was present, neither acted, and neither received real payoffs (hypothetical points).)

**Setting:** lab

**Stimuli:** Four colored card decks with probabilistic point feedback (Social Gambling Task); overturned cards with header information about number of loss cards and gain value (Columbia Card Task); ~120 trait adjectives rated on a 4-point Likert scale (Lexical Trait Judgment Task); running parent and friend point totals displayed on screen

### Main results and effect sizes

- Columbia Card Task: parent-over-friend preference replicated; expected odds of flipping a card 35.93% greater in the 'parent gain / friend lose' condition than the reverse (beta = 0.303, SE = 0.050; odds ratio = 1.3539)
- Perceived relationship quality with friends moderated Columbia Card Task preference toward friends (beta = -0.253); parent relationship quality did not (beta = 0.020), a failure to replicate the authors' earlier work
- Reported relationship quality was higher for friends than parents (M = 4.29, SD = 0.49 vs M = 3.86, SD = 0.62; Cohen's d = -0.680)
- Female participants favored parents more than male participants did (45.94% vs 14.80% more likely to favor parent); this sex moderation was not present in the authors' prior work
- Social Gambling Task learning indices: participants learned parent-relevant contingencies better than friend-relevant ones (M LI_parent = 30.19, SD = 20.23; M LI_friend = 12.98, SD = 28.12; Cohen's d = 0.566)
- Parent-friend reward weighting alpha did not differ from the null value of 0.50 (M = 0.53, SD = 0.27; Cohen's d = 0.111)
- Parent and friend learning rates did not differ (M lambda_parent = 0.47, SD = 0.37; M lambda_friend = 0.45, SD = 0.38; Cohen's d = 0.040)
- Higher alpha (greater parent weighting) correlated with a higher/less stable friend learning rate (r = .59) and with a higher parent learning index (r = .36); friend learning rate correlated negatively with friend relationship quality (r = -.42)
- Lexical Trait Judgment Task: marginally greater self-parent than self-friend similarity (Cohen's d = 0.281; d = 0.252 after removing Social Gambling Task outliers); self-parent and self-friend similarity strongly related (r = .61)
- Cross-domain: higher friend learning index on the Social Gambling Task predicted greater friend preference on the Columbia Card Task (beta = -0.005); parent learning index initially did not (beta = 0.002)
- Cross-domain: greater alpha (parent reward weighting) predicted greater parent preference on the Columbia Card Task (beta = 0.313), an effect that fell out of significance once non-learners were removed (beta = 0.252)
- Cross-domain: greater self-parent trait similarity predicted REDUCED parent preference on the Columbia Card Task (beta = -1.049); greater self-friend similarity marginally predicted reduced friend preference (beta = 0.547)
- Social Gambling Task and Lexical Trait Judgment Task metrics showed no systematic relationships; the lone significant link was self-friend similarity with parent learning index (r = .32 excluding learning-index outliers; r = .10 including them)

**Effect sizes:**

- Cohen's d = 0.566 (parent vs friend learning index); d = 0.111 (alpha vs 0.50); d = 0.040 (parent vs friend learning rate); d = 0.281 and 0.252 (self-parent vs self-friend similarity); d = -0.680 (friend vs parent relationship quality); odds ratio = 1.3539 / 35.93% greater odds (Columbia Card Task condition effect); standardized-scale fixed-effect betas: 0.303 (condition), -0.253 (friend relationship quality moderation), 0.020 (parent relationship quality moderation), -0.005 (friend learning index), 0.002 (parent learning index), 0.313 (alpha), -1.049 (self-parent similarity), 0.547 (self-friend similarity); Pearson r = .59, .36, -.42, .61, .32, .10. No model-fit effect sizes (no R-squared, pseudo-R-squared, BF, or model comparison statistic) are reported for the reinforcement learning model itself.

### Source and target

| Role | Coded value |
|---|---|
| Source type | world (four colored card decks with fixed probabilistic contingencies; no social agent supplies information, and neither close other is present or acts) [non-social] |
| Source content | outcome (points won or lost by one's parent and by one's friend on each draw; parent and friend point totals shown on screen) [social] |
| Target type | world (deck reward contingencies) indexed to social recipients (parent, friend) - two separate anticipated-reward streams, Q_P and Q_F, are learned per deck [joint: non-social world + social other] |
| Target content | outcome (anticipated reward for the parent and anticipated reward for the friend), integrated into deck value by a social weighting parameter (alpha) [social] |

## Algorithmic level

**Winning model:** Delta-rule reinforcement learning with recipient-specific value streams and a social weighting parameter: V_ij = alpha*Q_Pij + (1 - alpha)*Q_Fij; Q_Pij = Q_Pi(j-1) + lambda_P*(R_Pj - Q_Pi(j-1)); Q_Fij = Q_Fi(j-1) + lambda_F*(R_Fj - Q_Fi(j-1)); V translated to choice probability via softmax. Study 1 fitted means: alpha = 0.53 (SD 0.27), lambda_P = 0.47 (SD 0.37), lambda_F = 0.45 (SD 0.38). This is the only model the paper fits, so 'winning' means 'only'.

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Rescorla-Wagner / delta-rule reinforcement learning with a linearly weighted two-recipient value function and softmax choice rule

**Class:** prediction error learning combined with value integration across two beneficiaries (social weighting of anticipated outcomes)

**MB / MF / Bayesian:** MF

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- alpha [S] - parent-friend reward weighting, bounded 0-1 (1 = value assigned exclusively to anticipated parent outcomes, 0 = exclusively friend); Study 1 mean 0.53 (SD 0.27). lambda_P [S] - learning rate for updating anticipated parent reward; mean 0.47 (SD 0.37). lambda_F [S] - learning rate for updating anticipated friend reward; mean 0.45 (SD 0.38). A softmax choice rule is stated but no inverse-temperature parameter is named, reported, or given a fitted value anywhere in the main text; whether it was fitted or fixed cannot be determined without the supplement, which is not available locally.

**Update rule (LLM generated):**

$$
Q_{Pij} = Q_{Pi}(j-1) + \lambda _P(R_{Pj} - Q_{Pi}(j-1))
$$

**Social term (LLM generated):**

$$
V_{ij} = \alpha Q_{Pij} + (1 - \alpha )Q_{Fij}
$$

**Social parameter(s):** alpha - parent-friend reward weighting: the proportion of deck value derived from anticipated parent reward versus anticipated friend reward, i.e. a direct index of which close other the participant prioritizes. lambda_P and lambda_F are recipient-specific learning rates, indexing sensitivity to feedback about parent outcomes versus friend outcomes separately.

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| Delta-rule RL with parent-friend reward weighting and recipient-specific learning rates (Kwak et al., 2014 model) | Rescorla-Wagner / delta rule with weighted value integration and softmax | 3 | none - no alternative model was fitted and no model comparison metric is reported |

**Comparison metric:** None. Only one model was fitted; no BIC, AIC, LOOIC, exceedance probability, cross-validation, or likelihood-ratio test is reported anywhere in the main text.

**Fitting method:** individual-level-fit; parameters estimated per participant by minimizing the negative log likelihood with R's optim function, with starting values obtained via grid search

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

**Population:** Healthy late adolescents and young adults (university undergraduate subject pool) (18-23 years (M = 20.17, SD = 1.34))

**Sample size:** N=46 final (31 female; M age = 20.17 years, SD = 1.34, range 18-23; 27% Hispanic/Latinx; 39% Asian, 27% White, 4% mixed race, 2% African American, 12% Other, 16% declined). 49 run, 3 excluded (one could not follow instructions, two physically ill). Per-task analytic Ns differ: Columbia Card Task N=45 (one participant's data not recorded due to technical failure), Social Gambling Task N=43 (three non-learners excluded), Lexical Trait Judgment Task N=46.

**Publication type:** peer-reviewed journal

**Preregistered:** No (Study 1 is described as exploratory; the paper states hypotheses for the probabilistic learning and self-other similarity aims were not preregistered because they are exploratory, and sample size was set arbitrarily). Data, code and materials are on OSF (osf.io/534mz).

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

- model_params - MEDIUM: the softmax inverse-temperature is neither named nor given a fitted value; the count of 3 free parameters is inferred from the three parameters the paper actually reports. all_models_tested (n_params) - MEDIUM, same reason. preregistered - MEDIUM: the wording 'we did not preregister hypotheses associated with these second and third aims' leaves open whether the first (replication) aim was preregistered; no Study 1 preregistration link is given, only an OSF data project. learning_mode_description target type - MEDIUM: coded as joint world+other because the learned quantity is a deck contingency but is tracked in two recipient-specific value streams; the paper does not itself frame the target this way. model_mb_mf - HIGH for MF (pure delta-rule value updating with no transition or state model). effect_size - HIGH where reported, but note the paper gives betas and Pearson r without confidence intervals throughout. sample_size (per-task Ns) - HIGH, taken from the text and table notes. eligibility_flag - MEDIUM: whether a three-domain study whose learning component is confined to one domain should be flagged is a judgment call; the flag is written so a reviewer can overturn it.

---

Study ID `93a79ab3b1e180dae_s1` · [Open this study on the review website](../index.html#paper/guassimoreira2020a)
