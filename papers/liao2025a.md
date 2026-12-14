# Liao et al. (2025)

**Rule-Based Learning Among Older Adults: Overcoming Prior Beliefs for Better Trust-Related Decisions**

Liao, S., Chen, J., Chen, L., Chen, C., Zhang, H., & Zhang, X. (2025). Rule-based learning among older adults: Overcoming prior beliefs for better trust-related decisions. Psychology and Aging, 40(5), 449-461. https://doi.org/10.1037/pag0000897

2025 · peer-reviewed journal · [DOI: 10.1037/pag0000897](https://doi.org/10.1037/pag0000897)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 1

Tags: Wilson–Collins validated (simulation, parameter and model recovery, posterior predictive checks), behavioral, Older adults or lifespan, Psychology

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Research question (LLM generated):** Whether older adults initially weight nondiagnostic facial trustworthiness over diagnostic third-party behavioral evaluation more than younger adults in trust decisions, and whether they can learn from feedback to increase their reliance on the diagnostic cue.

**Study focus (LLM generated):** Rule-based learning of cue diagnosticity in trust-related decision making, and age differences therein. Participants must learn, from monetary feedback, to weight a third-party behavioral evaluation of a trustee (diagnostic) over the trustee's perceived facial trustworthiness (nondiagnostic). The paradigm is deliberately stripped of associative memory demands: each face is seen exactly once, so nothing can be learned about any individual trustee, only about which class of cue predicts outcome.

**Task description:** In a four-block, 96-trial one-shot trust game, participants decided whether to invest 100 yuan in each trustee, shown as a computer-generated neutral face together with a row of colored icons whose proportion conveyed the share of third-party advisors who judged that trustee trustworthy (90%, 50%, or 10%). Each face appeared only once, the win probability equaled the displayed behavioral evaluation level, and after each choice participants saw feedback ('you win/lose 20 yuan' or 'you did not invest').

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | self; own investment outcome feedback (win/lose 20 yuan), delivered with a probability set equal to the displayed third-party behavioral evaluation level |
| Target (learns about) | world / own policy; which cue type (third-party behavioral evaluation vs. facial trustworthiness) predicts a good outcome, expressed as decision weights on the two cues. Not about any individual trustee, who is never seen twice. |
| f, model | actor-critic |
| θ, parameters | W_E,1 (initial weight on third-party evaluation), W_F,1 (initial weight on facial trustworthiness), α (learning rate), β_0 (investment bias) |
| Y, fit to | choice behavior (trial-by-trial binary invest / do-not-invest decisions) |

## Computational level

**Players:** Single agent (participant); dyadic framing with 96 one-shot, non-responsive trustees (computer-generated faces), plus a nominal panel of third-party advisors represented only as icon proportions

**Agent constellation:** Individual

**Topic (LLM generated):** Advice, instruction and communicated information; Mentalizing and social inference; Groups, identity and social structure; Social cue integration; Source credibility and expertise; Trait and impression learning; Structure learning and generalization

**Agent goal:**

- Prediction: Predicting whether investing in the displayed trustee will win, as a sigmoid of the weighted combination of the behavioral evaluation cue and the facial trustworthiness cue plus a bias term.
- Action / policy: Deciding on each of 96 one-shot trials whether to invest 100 yuan in the displayed trustee.
- Rule acquisition: Learning the general rule that the third-party behavioral evaluation, not perceived facial trustworthiness, predicts outcomes, expressed as trial-by-trial updating of the two cue weights (W_E, W_F) by a policy-gradient rule.

**Partner type:** artificial (96 computer-generated (FaceGen) neutral male faces served as one-shot trustees, each seen once; investment outcomes were generated with a win probability equal to the displayed behavioral evaluation level; the third-party advisors existed only as proportions of colored icons. No trustee ever acted.)

**Setting:** lab

**Stimuli:** 96 computer-generated (FaceGen Modeller 3.4) neutral-expression Southeast Asian male faces, previously rated for trustworthiness by the same participant on a 7-point scale; rows of yellow/gray human icons encoding the proportion of positive third-party behavioral evaluations; text feedback of monetary win/loss

### Main results and effect sizes

- Older adults showed lower optimality (proportion of choices matching the majority behavioral evaluation) than younger adults, F(1, 207) = 68.83 (eta-squared_p = .25), surviving covariate control for self-rated health, socioeconomic status and education, F(1, 204) = 24.36 (eta-squared_p = .11)
- 2 (age) x 2 (block: first vs. last) ANOVA on optimality: main effect of age F(1, 207) = 73.40 (eta-squared_p = .26), main effect of block F(1, 207) = 36.19 (eta-squared_p = .15), age x block interaction not significant, F(1, 207) = 1.70; both age groups improved from first to last block
- The policy-gradient RL model with one common learning rate won model comparison on corrected AIC over a no-learning logistic-regression model and over an RL model with two separate learning rates; model-predicted optimality tracked observed optimality with R-squared = 0.99
- Older adults had a lower initial weight on behavioral evaluation W_E,1 than younger adults, t(207) = -2.41, but statistically indistinguishable initial weight on facial trustworthiness W_F,1, t(207) = 0.08; the authors therefore attribute older adults' poorer performance to insensitivity to the diagnostic cue rather than to heightened reliance on the face (H1a only partially supported)
- Older adults had a lower learning rate than younger adults, t(207) = -2.08, but learning rates were reliably above zero in both groups (older t(104) = 3.91; younger t(103) = 4.98)
- 2 (age) x 2 (time: initial vs. final weight) ANOVA on W_E: age F(1, 207) = 5.99 (eta-squared_p = .03), time F(1, 207) = 88.66 (eta-squared_p = .30), interaction F(1, 207) < 0.01; on W_F no effects reached significance (all ps > .13), contrary to H2a which predicted a decline in facial weighting
- Older adults had a smaller bias term beta_0 than younger adults, t(207) = -1.97, interpreted as greater risk aversion
- In both age groups optimality correlated positively with initial weight on behavioral evaluation W_E,0 and with learning rate alpha (rs > .40); W_E,0 correlated negatively with beta_0 (rs < -.27)
- Within older adults, learning rate correlated with backward digit span (r = .25), beta_0 correlated with initial facial weight W_F,0 (r = .22), and W_E,0 correlated negatively with W_F,0 (r = -.25); the last correlation was absent in younger adults (r = -.03). In younger adults W_F,0 correlated negatively with dispositional greed (r = -.27)

**Effect sizes:**

- eta-squared_p = .25 (age on overall optimality); eta-squared_p = .11 (age on optimality, ANCOVA); eta-squared_p = .26 (age) and .15 (block) on first-vs-last block optimality; eta-squared_p = .03 (age) and .30 (time) on W_E; R-squared = 0.99 (model-predicted vs. observed optimality); rs > .40 (optimality with W_E,0 and with alpha); rs < -.27 (W_E,0 with beta_0); r = .25 (older adults' alpha with backward digit span); r = .22 (older adults' beta_0 with W_F,0); r = -.25 (older adults' W_E,0 with W_F,0); r = -.03 (younger adults, same correlation); r = -.27 (younger adults' W_F,0 with dispositional greed); Table 1 sample-characteristic differences all |d| > 0.40. Age-group comparisons of the model parameters themselves are reported as t statistics only, with no accompanying d, and no fitted parameter means are given numerically.

### Source and target

| Role | Coded value |
|---|---|
| Source type | self (own investment outcome). Note: the outcome is nominally the trustee's reciprocation, but is in fact drawn from a probability set equal to the displayed behavioral evaluation level; no trustee ever acts. [non-social] |
| Source content | outcome (monetary win/loss of 20 yuan, or 'you did not invest') [non-social] |
| Target type | world (the cue-outcome contingency structure of the environment: which cue type predicts reward). The cues themselves are social in content (faces; third-party trustworthiness evaluations) but no social entity is the target of learning, because each trustee appears once only. [non-social] |
| Target content | action/policy (own decision weights W_E and W_F on the two cues). Marked policy rather than stimulus because the model is a policy-gradient learner that updates choice weights directly, with no value or trustworthiness estimate for any trustee. [non-social] |

## Algorithmic level

**Winning model:** Policy-gradient RL, single learning rate (W_E,1, W_F,1, alpha, beta_0); P(invest|E_t, F_t) = 1/(1 + exp(-W_E, t*E_t - W_F, t*F_t - beta_0)), with W_E, t+1 = W_E, t + alpha*E_t*R_t*(1 - P(invest|E_t, F_t)) and W_F, t+1 = W_F, t + alpha*F_t*R_t*(1 - P(invest|E_t, F_t))

**Family:** actor-critic

**Family, as the paper names it (from the paper):** Policy-gradient reinforcement learning (logistic/sigmoid policy over a linear combination of cues, with gradient-ascent weight updates; after Bennett, Niv & Langdon, 2021 and Sutton & Barto, 2018)

**Class:** Policy optimization / credit assignment over cue dimensions; direct learning of a choice policy without any explicit value or trustworthiness estimate (value-free RL)

**MB / MF / Bayesian:** MF (value-free policy-gradient reinforcement learning; the policy is updated directly from reward, with no model of the trustee and no state-value or trustworthiness representation)

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- W_E,1 [S] = initial decision weight on third-party behavioral evaluation, constrained to [0, 50]; W_F,1 [S] = initial decision weight on perceived facial trustworthiness, constrained to [0, 50]; alpha = single learning rate governing gradient-ascent updating of both weights, constrained to [0, 1]; beta_0 = bias term reflecting general preference to invest (risk preference), constrained to [-50, 50]. Cue values E_t and F_t are linearly mapped to [-1, 1]. Mean fitted values are not reported numerically anywhere in the main text; only group means plotted in Figure 4C and t tests between age groups are given.

**Update rule (LLM generated):**

```text
P(invest | E_t, F_t) = 1 / (1 + exp(−W_E, t E_t − W_F, t F_t − β_0)) (Eq. 2); W_E, t+1 = W_E, t + αE_t R_t (1 − P(invest | E_t, F_t)) (Eq. 3); W_F, t+1 = W_F, t + αF_t R_t (1 − P(invest | E_t, F_t)) (Eq. 4) (Method, 'Computational Modeling', policy-gradient RL model)
```

**Social term (LLM generated):**

```text
W_E, t and W_F, t in Eqs. 2-4 are the decision weights on the two social cues (E_t = third-party advisors' behavioral evaluation of the trustee, F_t = perceived facial trustworthiness), updated by gradient ascent from the investment feedback R_t; no separate social parameter
```

**Social parameter(s):** W_E [S], the decision weight on third-party advisors' behavioral evaluation of the trustee's trustworthiness (the diagnostic social cue), and W_F [S], the decision weight on perceived facial trustworthiness (the nondiagnostic social cue). The learning rate alpha governs how fast these two social-cue weights are displaced by feedback, and is described by the authors as indexing how rapidly prior beliefs are overwritten by experience.

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| Policy-gradient RL, one common learning rate (winning model) | policy-gradient RL | 4 | lowest corrected AIC (AICc) |
| Alternative Model 1: Logistic regression (no learning; W_E and W_F are free static parameters) | logistic regression / static cue-weighting | 3 | AICc, worse than winning model |
| Alternative Model 2: Policy-gradient RL with separate learning rates alpha_E and alpha_F for the two cues | policy-gradient RL | 5 | AICc, worse than winning model |

**Comparison metric:** Corrected Akaike information criterion (AICc); the model with the smallest AICc was selected. No BIC, no group-level Bayesian model selection, no exceedance probability reported.

**Fitting method:** individual-level-fit; maximum likelihood estimation of trial-by-trial choices, minimizing negative log likelihood with the MATLAB R2023a fmincon function from 30 random starting points to find the global optimum, separately for each model and each participant

**Fitted data:** choice behavior (trial-by-trial binary invest / do-not-invest decisions)

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | Yes |
| 3. Simulate, simulate, simulate | Partial |
| 4. Fit the parameters | Yes |
| 5. Check parameter recovery | Partial |
| 6. Check model recovery | No |
| 7. Fit real data and compare models | Yes |
| 8. Validate the winning model | Yes |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | Yes |

## Implementation level

**fMRI model type:** none

**Analysis type:** N/A

**Contrasts:**

- N/A (no neuroimaging). The authors list the absence of neural measures as their first limitation.

**Key regions:** N/A (no neuroimaging)

### Peak coordinates (MNI)

N/A (no neuroimaging)

## Study methodology, limitations and future directions

**Field of study:** Psychology

**Method:** behavioural (in-lab computerized task, Chinese interface; plus questionnaire and cognitive battery)

**Population:** Healthy adults, age-comparative. Younger adults recruited via a university newsletter; older adults recruited via community staff. Chinese sample. Older adults screened for neurological deficit with the MMSE (all > 26). (18-28 (younger adults, M = 21.38, SD = 2.41) and 60-77 (older adults, M = 65.55, SD = 4.15))

**Sample size:** N=209 in the analyzed feedback group: 104 younger Chinese adults (aged 18-28, M_age = 21.38, SD = 2.41; 31 male) and 105 older Chinese adults (aged 60-77, M_age = 65.55, SD = 4.15; 32 male). A further no-feedback group of N=97 was collected and analyzed only in Supplemental Material S6 (total N=306 recruited). Older adults were screened with the Mini-Mental State Examination, all scoring above 26 (M = 28.63, SD = 1.07). A priori power analysis (G*Power 3.1) indicated 158 participants for 95% power at f = .25; the authors deliberately over-recruited and state the final N was fixed before any analysis.

**Publication type:** peer-reviewed journal

**Preregistered:** No

**Code / repository:** not reported

**Limitations (from the paper):**

- our experiment focused exclusively on behavioral aspects without investigating the underlying neural mechanisms associated with learning
- our study examined decision making solely in a monetary context, it remained unclear whether older adults would display similar learning patterns with other incentives (such as time or effort), as prior work suggested that older adults' performance varied under different contextual factors
- our study did not include theory-indicated measures, particularly those assessing the rule-based reasoning processes that were central to our theoretical framework
- since risk preference was not our primary focus and we did not assess covariates related to loss prevention or maintenance goals, these findings should be interpreted with caution

**Future directions (from the paper):**

None recorded.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: none; target: partly; context: social |
| Algorithmic | parametric; source+target |
| Neural | no imaging |

## Fields flagged low or medium confidence

- eligibility_flag (MEDIUM): the social-context judgment is a genuine borderline call, argued in full in the flag itself; the paradigm is socially framed and uses social cues but contains no acting social agent and no social learning target. learning_mode_description target type/content (MEDIUM): coded as world / action-policy because each trustee is seen once and the model updates choice weights directly; a coder who treated 'diagnosticity of a social cue' as a social target would code this differently. model_params (HIGH for the parameter list and constraints, which are stated explicitly in the text; LOW for fitted values, which are not reported numerically at all). wc_rule5 (MEDIUM): scored Partial rather than Yes only because Supplemental Figure S4 could not be accessed, see other_notes. wc_rule3 (MEDIUM): simulation is described and performed, but for parameter recovery and for generating model-predicted performance, not as a design-validating simulation prior to fitting. model_mb_mf (MEDIUM): MF is inferred from the model's value-free policy-gradient form and the Bennett et al. (2021) framing; the paper never uses the model-based/model-free vocabulary. effect_size for age differences in model parameters (HIGH that none are reported): the paper gives t statistics only. Everything reported under Supplemental Materials S1-S6 (MEDIUM to LOW): unverifiable, supplement absent.

---

Study ID `d1b6d8cbbe6a67541_s1` · [Open this study on the review website](../index.html#paper/liao2025a)
