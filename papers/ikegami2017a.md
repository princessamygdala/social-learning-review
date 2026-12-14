# Ikegami et al. (2017)

**Shared Mechanisms in the Estimation of Self-Generated Actions and the Prediction of Other's Actions by Humans**

Ikegami, T., & Ganesh, G. (2017). Shared mechanisms in the estimation of self-generated actions and the prediction of other's actions by humans. eNeuro, 4(6), e0341-17.2017. https://doi.org/10.1523/ENEURO.0341-17.2017

2017 · peer-reviewed journal · [DOI: 10.1523/ENEURO.0341-17.2017](https://doi.org/10.1523/ENEURO.0341-17.2017)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 9

Tags: behavioral, Healthy adults, Neuroscience

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Research question (LLM generated):** Whether the same forward model that estimates the sensory outcomes of one's own actions is also used to predict the outcomes of others' observed actions, tested by whether learning to predict a novice's dart throws changes an expert's self-estimation and darts performance.

**Study focus (LLM generated):** Whether the same internal forward model supports both estimation of the sensory outcome of one's own actions (self-estimation) and prediction of the outcome of another person's observed actions. Expert darts players learned, over trials and with outcome feedback, to predict where a novice's throws would land (or how many bowling pins would fall); the study asks whether this observational learning changes the expert's own forward model, measured through deterioration in their darts performance and in their ability to estimate where their own unseen darts landed. STUDY 1 of 2 (Experiment 1, the 'trainable' observation sessions) - this is the only experiment with a computational model.

**Task description:** Expert darts players alternated blocks of real dart throwing with blocks in which they watched videos of a novice throwing darts or bowling and predicted, from 11 possible outcomes, where the dart would land or how many pins would fall, receiving the correct answer orally after each prediction. In the dart-throwing blocks the room light was switched off at release so the experts could not see where the dart landed, and after each throw they marked on a second dartboard behind them where they estimated their dart had landed (self-estimation).

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Social: another person's observed throwing kinematics (video) plus the experimenter's spoken correct outcome. Non-social (modelled loop): one's own self-estimated dart-landing position, used as feedback to update the next motor command. |
| Target (learns about) | Social: the outcome of the other person's throw (which of 11 dartboard zones, or how many pins). Non-social (modelled loop): one's own motor command and the sensory outcome of one's own throw. |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | delta5_CON (x), delta5_CON (y) (multiplicative deterioration of the controller in the fifth no-feedback block, one per spatial dimension), delta5_FOR (x), delta5_FOR (y) (additive deterioration of the outcome forward model, one per spatial dimension); λ, w1 and w2 fixed |
| Y, fit to | other: motor endpoint data - the participant's dart-landing positions (x, y, in cm from board center) and their self-estimated dart-landing positions, summarized as block-mean position biases and their trial-by-trial correlation. No choice data, no response times, no neural data. |

## Computational level

**Players:** Single agent (one darts expert per session), observing one pre-recorded model (a novice dart thrower or a novice ten-pin bowler); no interaction between them. An experimenter provides the correct outcome orally.

**Agent constellation:** Dyadic-observation

**Topic (LLM generated):** Learning strategies, modalities and selection; Affective, moral and prosocial learning; Observational learning; Self-other distinction [medium confidence]

**Agent goal:**

- Prediction: Predicting the outcome of each observed novice throw (which of 11 dartboard zones or how many pins) from the novice's kinematics, improving across blocks with oral correct-answer feedback in the trainable sessions.
- Simulation / planning: Using one's own outcome forward model to simulate the sensory consequence of an observed action and of one's own motor command (self-estimation of dart landing without visual feedback), with the forward model's additive deterioration explaining the drift of the expert's throws.

**Partner type:** human (Real novice dart throwers and novice ten-pin bowlers (three each), videorecorded from behind with the projectile trajectory and outcome masked; the experts watched pre-recorded throws and never interacted with the novices.)

**Setting:** lab

**Stimuli:** Video clips of a novice throwing darts or bowling, filmed from behind/right and partly masked so that kinematics up to release were visible but the dart/ball trajectory and the outcome were not; real darts and a physical dartboard; a magnetic dartboard for marking self-estimates; outcomes delivered as spoken categorical feedback (1 of 11 alternatives).

### Main results and effect sizes

- Outcome prediction of the observed novice improved above chance in both the darts observation session (t(15) = 6.544, 95% CI 7.242 to 16.138 percentage points above chance) and the bowling observation session (t(15) = 8.251, 95% CI 5.981 to 11.150)
- Darts error increased (performance deteriorated) only after darts observation (t(15) = 5.096, 95% CI 0.51 to 1.504 cm), not after bowling observation (t(15) = -0.110, 95% CI -0.789 to 0.722)
- Self-estimation error increased only after darts observation (t(15) = 2.614, 95% CI 0.033 to 1.370 cm), not after bowling observation (t(15) = -0.198, 95% CI -0.710 to 0.605)
- The deterioration was a shift in bias, not an increase in variability: 2D standard deviations of dart-landing and self-estimated positions did not change across blocks (partial eta-squared = 0.057 and 0.046) or sessions (partial eta-squared = 0.0005 and 0.034)
- Dart-landing position bias increased progressively across the five no-feedback blocks in the darts observation session (F(4,60) = 2.926, partial eta-squared = 0.163) but not in the bowling session (F(4,60) = 1.807, partial eta-squared = 0.108); self-estimated position bias did not change (F(4,60) = 1.466, partial eta-squared = 0.089)
- Dart-landing and self-estimated positions were strongly correlated within subjects (darts observation r = 0.645, SD 0.152; bowling observation r = 0.541, SD 0.214), indicating experts were not simply guessing near the board center
- Model comparison on fitting residual: C-multiplicative/F-multiplicative 0.93 cm (SD 0.31), C-additive/F-multiplicative 0.78 (SD 0.23), C-multiplicative/F-additive 0.68 (SD 0.19), C-additive/F-additive 0.59 (SD 0.15); one-way ANOVA F(3,45) = 12.972, partial eta-squared = 0.464. Only the fully multiplicative model was rejected on residual
- Only the C-multiplicative/F-additive model reproduced all three key behavioral observations (growing dart-landing bias, unchanged self-estimated bias, strong correlation between the two; simulated r = 0.590, SD 0.018); the C-additive models produced a growing self-estimated bias, violating observation 2
- Estimated deterioration factors under the winning model: controller delta5_CON = 0.50 (SD 0.30) for x and 0.34 (SD 0.28) for y; forward-model delta5_FOR = 1.78 (SD 1.80) for x and 2.18 (SD 2.05) for y
- Reduced-model analysis: forward-model deterioration alone reproduced all three key observations (simulated r = 0.602, SD 0.017), whereas controller deterioration alone did not (self-estimated bias decreased); the authors conclude the forward-model change is the critical component
- Sensitivity analysis over the fixed learning gain: fitting residual plateaued for gain <= -0.3 (F(10,150) = 26.078, partial eta-squared = 0.635; post hoc Tukey non-significant for any pair with gain <= -0.3), and the qualitative conclusions held across that range

**Effect sizes:**

- Partial eta-squared and correlation coefficients only; no Cohen's d reported. Dart-landing position bias across blocks, darts session partial eta-squared = 0.163; bowling session 0.108. Self-estimated position bias across blocks partial eta-squared = 0.089. 2D SD across blocks: dart-landing 0.057, self-estimated 0.046. Block x session interaction for dart-landing bias partial eta-squared = 0.130. Model-fitting accuracy across the four deterioration models F(3,45) = 12.972, partial eta-squared = 0.464. Learning-rate sensitivity ANOVA partial eta-squared = 0.635. Within-subject correlation between dart-landing and self-estimated positions: r = 0.645 (SD 0.152) darts observation, r = 0.541 (SD 0.214) bowling observation; simulated r = 0.590 (SD 0.018) for the winning model. For the key t tests the paper gives only t statistics with 95% CIs on the raw scale (self-estimation error change in the darts session t(15) = 2.614, CI 0.033 to 1.370 cm; darts error change t(15) = 5.096, CI 0.51 to 1.504 cm; outcome prediction change t(15) = 6.544, CI 7.242 to 16.138 percentage points).

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (a video-recorded novice dart thrower or ten-pin bowler), plus the experimenter who states the correct outcome aloud. For the modelled motor loop the source type is (non-social): self (the participant's own self-estimated dart-landing position). Coded as **joint** across the two loops, with the manipulated source social and the modelled source non-social. [social] |
| Source content | action/policy (the observed throwing kinematics of the novice, up to ball/dart release; the trajectory and landing were masked) and outcome (the correct landing zone or number of pins felled, given orally). For the modelled loop, source content (non-social): outcome (the self-estimated endpoint of one's own throw). **joint**. [social] |
| Target type | other (the novice thrower) for the observation-prediction task; (non-social): self (one's own motor command and its sensory consequence) for the modelled motor loop. **joint**. [social] |
| Target content | outcome (which of 11 dartboard zones the novice's dart will land in, or how many of 10 pins will fall). For the modelled loop, target content (non-social): outcome (the landing position of one's own dart). **joint**. No mental state, trait, preference or intention of the novice is ever learned - only the physical outcome of the observed movement. [social] |

## Algorithmic level

**Winning model:** C-multiplicative x F-additive state-space model: M(i) = (I - deltak_CON)*M(i-1) + Lambda*D_se(i-1) + sigma_M*epsilon; D_se(i) = M(i) + deltak_FOR + sigma_SE*eta; D_a(i) = M(i) + sigma_E*xi. Two free deterioration parameters per spatial dimension (delta5_CON multiplicative on the controller, delta5_FOR additive on the outcome forward model), with fixed learning gain lambda = -0.5 and fixed noise ratios w1 = 0.5, w2 = 1.

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Linear state-space model with additive Gaussian noise (trial-by-trial motor adaptation state-space model of the forward-model/controller architecture), with additive or multiplicative deterioration terms

**Class:** Forward-model based state estimation and error-driven trial-by-trial updating of the motor command (internal-model/sensorimotor adaptation); not reward prediction-error learning

**MB / MF / Bayesian:** N/A (not a reinforcement-learning model; a descriptive/generative linear state-space model of sensorimotor adaptation)

**Learning algorithm class (LLM generated):** Bayesian or probabilistic inference

**Parameters** ([S] marks a social parameter):

- Fixed a priori, not fitted: lambda (trial-by-trial feedback/learning gain on the self-estimated position, diagonal matrix; set to lambda_x = lambda_y = -0.5, with a sensitivity analysis over 0 to -1); w1 = 0.5 (ratio of self-estimation noise to execution noise SD, used to split Var(D_a - D_se) into sigma_SE and sigma_E); w2 = 1 (ratio of planning noise to execution noise SD, giving sigma_M). Noise terms: sigma_M (planning noise on the motor command), sigma_SE (self-estimation noise in the forward model), sigma_E (execution noise in the musculoskeletal system); all zero-mean Gaussian with unit-variance drivers. Free, fitted per subject and separately for the x and y dimensions: delta5_CON, deterioration of the controller in the fifth no-feedback block (mean 0.50, SD 0.30 for x; 0.34, SD 0.28 for y), and delta5_FOR [S], deterioration of the outcome forward model in the fifth no-feedback block (mean 1.78, SD 1.80 for x; 2.18, SD 2.05 for y). Intermediate blocks were constrained to a linear ramp, deltak = (k-1)*delta5/4, so only the block-5 values were free. Multiplicative deterioration parameters were searched over [0.01, 1] in steps of 0.01; additive over [-10, 10] in steps of 0.01.

**Update rule (LLM generated):**

$$
M(i) = M(i - 1) + \gamma \cdot D_{se}(i - 1) + \delta _M[\epsilon ^x; \epsilon ^y]
$$

**Social term (LLM generated):**

$$
\beta ^k_{FOR} in D_{se}(i) = M(i) + \beta ^k_{FOR} + \delta _{SE}[\eta ^x; \eta ^y]
$$

**Social parameter(s):** delta5_FOR [S] - the additive deterioration of the outcome forward model at the last no-visual-feedback block. It is the only parameter that carries the effect of the social manipulation: it indexes how much the participant's own action-to-outcome forward model was altered by having learned to predict another person's action outcomes. Fitted means 1.78 (SD 1.80) for x and 2.18 (SD 2.05) for y. The companion parameter delta5_CON captures the same manipulation's effect on the controller and is not treated as the social locus. Note that no parameter models the social learning itself (i.e. the acquisition of the ability to predict the novice's outcomes); the social process enters only as a free deterioration term.

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| Baseline no-deterioration state-space model (Eqs 1-3), used to simulate the bowling observation session | linear state-space with Gaussian noise | 3 | qualitative reproduction of unchanged position biases and of the dart-landing / self-estimated correlation (simulated r = 0.61, SD 0.02); the 3 parameters (lambda, w1, w2) were fixed a priori, not fitted |
| CxF x (multiplicative controller, multiplicative forward model) | linear state-space with Gaussian noise | 2 | mean fitting residual 0.93 cm (SD 0.31); rejected, significantly worse than the other three |
| C+F x (additive controller, multiplicative forward model) | linear state-space with Gaussian noise | 2 | mean fitting residual 0.78 cm (SD 0.23); rejected because the simulated self-estimated position bias increased, violating key observation 2 |
| CxF+ (multiplicative controller, additive forward model) - WINNER | linear state-space with Gaussian noise | 2 | mean fitting residual 0.68 cm (SD 0.19); the only model reproducing all three key behavioral observations |
| C+F+ (additive controller, additive forward model) | linear state-space with Gaussian noise | 2 | mean fitting residual 0.59 cm (SD 0.15), numerically the LOWEST residual, but rejected because the simulated self-estimated position bias increased, violating key observation 2 |
| F+ (reduced: additive forward-model deterioration only) | linear state-space with Gaussian noise | 1 | qualitative: reproduced all three key observations (simulated dart-landing bias F(4,60) = 7.456, partial eta-squared = 0.332; self-estimated bias unchanged, partial eta-squared = 0.05; r = 0.602, SD 0.017) |
| Cx (reduced: multiplicative controller deterioration only) | linear state-space with Gaussian noise | 1 | qualitative: reproduced the correlation (r = 0.601, SD 0.035) but not key observations 1 and 2 (self-estimated bias decreased) |

**Comparison metric:** Mean fitting residual in cm (root-mean-square difference between simulated and observed change from block nVF1 to nVF5 in the mean dart-landing and mean self-estimated positions, averaged over x and y), compared across models by repeated one-way ANOVA (F(3,45) = 12.972, partial eta-squared = 0.464) with post hoc Tukey tests; plus a qualitative criterion of whether the simulated data reproduce three pre-stated key observations. No BIC, AIC, LOOIC, exceedance probability, cross-validation or likelihood-ratio test was used - explicitly flagged in concerns.

**Fitting method:** individual-level-fit by simulate-and-compare: exhaustive grid search over the two deterioration parameters, with 20 simulations per parameter set per subject per spatial dimension, selecting the values minimizing the mean residual between simulated and experimental change in mean position from nVF1 to nVF5. Not maximum-likelihood and not Bayesian. The initial motor command for each simulation was set to that subject's mean self-estimated position in block nVF1. The three structural parameters (lambda, w1, w2) were fixed a priori rather than estimated.

**Fitted data:** other: motor endpoint data - the participant's dart-landing positions (x, y, in cm from board center) and their self-estimated dart-landing positions, summarized as block-mean position biases and their trial-by-trial correlation. No choice data, no response times, no neural data.

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | Yes |
| 3. Simulate, simulate, simulate | Yes |
| 4. Fit the parameters | Partial |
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

- N/A (no neuroimaging). The design contrasts are behavioral: darts observation session vs bowling observation session (within subject, Experiment 1), and no-visual-feedback blocks nVF1 through nVF5 across the interleaved observation-prediction blocks.

**Key regions:** N/A (no neuroimaging). The authors speculate in the Discussion that posterior parietal cortex, a candidate substrate of the forward model, overlaps with regions where mirror neurons have been recorded in macaques (anterior intraparietal area, area PFG), but they state explicitly that physiological evidence for this remains absent and they collected no neural data.

### Peak coordinates (MNI)

N/A (no neuroimaging)

## Study methodology, limitations and future directions

**Field of study:** Neuroscience

**Method:** behavioural (motor task with kinematic/endpoint measurement plus computational modeling)

**Population:** Healthy adult sports experts (male darts players of rank A or above on an international online darts scale) (22-48 years (darts experts); filmed novice models aged 30-35 (darts) and 30-34 (bowling))

**Sample size:** N = 16 male darts experts (rank A or above on the VSPHOENIX international online darts scale), aged 22-48 years, tested over 2 days with 2 sessions per day (only the first session of each day is analyzed here). Drawn from a total of 21 male darts experts recruited across the whole study. Observed models: 3 novice dart throwers (male, aged 30-35) and 3 novice bowlers (male, aged 30-34), one person serving as both.

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Code / repository:** not reported

**Limitations (from the paper):**

- We used a simplified state-space model in the study that does not consider body dynamics but estimates the internal state of the motor system as a whole to specify a motor command corresponding to the dart-landing position on the dartboard
- we used a minimalistic modeling approach
- first, we assumed that a common motor command is used for both action production and self-estimation
- second, we assumed the noise characteristics to be the same between the bowling and darts observation sessions - the gradual deviation of the dart-landing positions over the nVF blocks (nonstationarity) impedes estimation of the noise characteristics of the system in the darts observation session
- third, we assumed that the learning rate was not affected by the darts observation, and hence subjects used the same learning rate in the bowling and darts observation sessions
- fourth, we consider both an additive or multiplicative deterioration in the forward model and controller to explain the changes in the experts' darts performance and self-estimation
- although physiologic evidence for this [the function of mirror neurons in the forward modeling of actions] remains absent
- our results thus support the traditional view, that of distinct mechanisms for action prediction and motor command generation, however, further studies are needed to clearly show this distinction
- we chose a median learning gain and later show that this choice of parameters does not affect our conclusions.

**Future directions (from the paper):**

None recorded.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: none; target: partly; context: partly |
| Algorithmic | parametric; source |
| Neural | no imaging |

## Fields flagged low or medium confidence

- learning_mode_description - MEDIUM. The paper contains two concurrent learning loops and the schema expects one source/target pair. The manipulated loop is social (learning another's action outcomes), the modelled loop is non-social (own motor adaptation). Coded as joint and both spelled out; a coder taking only the modelled loop would legitimately code this study entirely non-social.
- model_class - MEDIUM. The paper never labels the model's functional class. 'Forward-model based state estimation with error-driven motor updating' is inferred from Eqs 1-3 and Fig 5, which are explicit about the architecture, but the wording is mine.
- social_param - MEDIUM. delta5_FOR is not called a social parameter by the authors. It is designated here because it is the only parameter through which the social manipulation enters the model. There is no parameter for the social learning process itself.
- winning_model formula - MEDIUM. The equations were reconstructed from a PDF-to-text conversion in which Greek letters and the +/x superscripts were rendered as (cid:NNN) placeholders. The model structure (which term is multiplicative and which additive) was cross-checked against three independent statements in Methods, Results and Discussion and is HIGH confidence; the exact typographic form of the noise terms is MEDIUM.
- wc_rule4 - MEDIUM, scored Partial. Parameters were fitted at the individual level, but by grid-search minimization of a residual on two summary statistics, not by maximum likelihood or Bayesian estimation.
- wc_rule10 - MEDIUM. Code is shared as Extended Data 1-8 and stated to cover the results central to the conclusions; the raw behavioral data are not stated to be shared and no repository or accession is given.
- effect_size - HIGH for the reported values but note the paper reports no Cohen's d and gives only t statistics with raw-scale CIs for its main t tests; partial eta-squared is reported for all ANOVAs.
- model_params fitted means - HIGH (Results text, quantifying-effects section), but the between-subject SDs exceed the means for delta5_FOR.
- population and sample - HIGH for Experiment 1 (N = 16 experts) but note the Subjects section reports 21 experts recruited overall across the paper's experiments; the per-experiment numbers are the ones used here.

---

Study ID `ef47e24a8f244ee71_s1` · [Open this study on the review website](../index.html#paper/ikegami2017a)
