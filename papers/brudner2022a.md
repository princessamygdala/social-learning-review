# Brudner et al. (2022)

**Social feedback promotes positive social sharing, trust, and closeness**

Brudner, E. G., Fareri, D. S., Shehata, S. G., & Delgado, M. R. (2022). Social feedback promotes positive social sharing, trust, and closeness. Emotion. Advance online publication. https://doi.org/10.1037/emo0001182

2022 · peer-reviewed journal (accepted-manuscript version; volume, issue and page numbers are not present in the file read, so the citation uses the APA advance-online-publication form) · [DOI: 10.1037/emo0001182](https://doi.org/10.1037/emo0001182)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 8

Tags: preregistered, behavioral, Healthy adults, Psychology

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Research question (LLM generated):** Whether positive social feedback ('likes') acts as a reward that reinforces trial-by-trial positive social sharing with peers, and whether feedback received during sharing generalizes to trust and subjective closeness toward those peers.

**Study focus (LLM generated):** Social approval / social feedback learning during positive social sharing on simulated social media, and its downstream transfer to trust and subjective interpersonal closeness. Participants learn which of three anonymous peers is likely to reward their shared photos with 'likes', and this feedback learning is tested for generalization to a trust game and to closeness ratings, with individual differences in trait interpersonal emotion regulation entering the winning model.

**Task description:** Participants uploaded their own positively-valenced Instagram photos and, the following session, made trial-by-trial choices about whether to share each photo (or an unfamiliar neutral photo) with one of three anonymous same-sex peers, who returned a thumbs-up ('like') or thumbs-down ('dislike'); unbeknownst to participants the peers were fictional and feedback rates were manipulated (one mostly positive ~83%, one mostly negative ~83%, one roughly mixed ~41% positive). Afterwards participants played a 12-trial trust game as investor with the same three peers and rated interpersonal closeness to each peer before and after the task.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | other; three peers' positive vs negative evaluative feedback ('likes'/'dislikes') on the participant's own shared photos |
| Target (learns about) | other; each peer's likelihood of returning positive feedback (expected probability of a 'like'), i.e. peer favorability toward the participant |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | alpha_pos (learning rate for likes), alpha_neg (learning rate for dislikes), β (softmax exploration parameter), Phi (scales the IERQ score into the initial expected probability) |
| Y, fit to | choice behavior (trial-by-trial share vs no-share decisions). The winning model additionally takes each participant's IERQ self-report score as a fixed per-subject input scaling the initial expectation; the questionnaire itself was not fitted. |

## Computational level

**Players:** Single agent (participant, role of 'sharer'), multi-target (3 anonymous same-sex peers, one per feedback condition). Peers were fictional and their feedback was experimentally generated.

**Agent constellation:** Dyadic-interactive

**Topic (LLM generated):** Affective, moral and prosocial learning; Mentalizing and social inference; Social approval as reinforcement; Social affiliation and relational value; Trust and trustworthiness

**Agent goal:**

- Prediction: Predicting the probability that each of three peers will return a 'like' on a shared photo, updated by Rescorla-Wagner prediction errors with separate learning rates for positive (alpha_pos = 0.83) and negative (alpha_neg = 0.06) feedback, initial expectation scaled by IERQ score in the winning model.
- Evaluation: Evaluating the expected value of sharing with each peer (probability of a like times the fixed value of positive feedback), and rating how close (Inclusion of Other in Self) the participant feels to each peer before and after the task.
- Action / policy: Selecting whether to share each positive or neutral photo with the peer shown (softmax over expected value), and later whether to keep or invest an endowment with each peer in a 12-trial trust game.

**Partner type:** artificial (Participants were told they interacted in real time with three same-sex peers in separate rooms; the peers were fictional and all like/dislike feedback was experimentally generated (about 83% positive, 83% negative, or 41% positive per peer). Three participants who disbelieved the cover story were excluded.)

**Setting:** lab

**Stimuli:** Participants' own Instagram photographs with self-written captions (24 per participant, selected as most-liked and highest-rated) plus 12 unfamiliar neutral photos from public Instagram accounts; peers represented by a randomly assigned emoji plus a name; feedback shown as thumbs-up / thumbs-down icons; monetary endowments (\$1.00-\$4.00) in the trust game; Inclusion of Other in Self closeness scale.

### Main results and effect sizes

- Participants shared their own positive photos more often than neutral control photos (71.7% vs 55.7% of trials; t(84) = 2.62, 95% CI [-0.28, -0.04]); no effect size beyond the t statistic and CI is reported for this comparison
- Main effect of feedback condition on proportion of share choices for positive photos (eta-squared = 0.02), driven by more sharing in the Pos than the Neg condition; marginal main effect of run (eta-squared = 0.01) and no condition x run interaction (eta-squared = 0.001)
- In a hierarchical logistic regression on trial-level share choices (positive and neutral trials), picture valence rating predicted sharing (standardized beta = .20, SE = .02) and Pos feedback condition predicted sharing over and above valence (beta = .22, SE = .08); Neg condition was not significant (beta = -.12, SE = .08)
- Positive-trials-only regression controlling for photo characteristics: Pos condition beta = .36 (SE = .12), Neg condition beta = -.21 (SE = .10), number of likes beta = .001 (SE = .001), number of people in photo beta = -.09 (SE = .03) (Supplemental Table S1)
- Model comparison: L-G + IERQ model had the lowest AIC (144.53, SE 2.44) and fit better than L-G (AIC 145.02; Wilcoxon z = -2.77), Standard RL (AIC 165.42; z = -5.12) and EV (AIC 165.47; z = -5.25)
- Winning-model learning rates weighted positive feedback (alpha_pos = 0.83, SE 0.06) far more heavily than negative feedback (alpha_neg = 0.06, SE 0.03)
- Trust game: main effect of feedback condition on proportion of invest decisions (eta-squared = 0.17), with more trust in the Pos than the Neg and Neu conditions; effect held with investment magnitude as covariate (eta-squared = 0.09)
- Individual sharing bias (Pos minus Neg) correlated with trust bias, r(41) = .51; trust bias correlated with IERQ total score, r(41) = .30
- Closeness: condition x time interaction (eta-squared = 0.10), main effect of condition (eta-squared = 0.09) and of time (eta-squared = 0.06); closeness increased over the session only for the Pos peer, with no pre-task differences between peers (F(2) = 0.04)
- Trust bias correlated with post-task closeness bias, r(41) = .50; sharing bias correlated only marginally with post-task closeness, r(41) = .28; closeness was unrelated to IERQ total, r(41) = .06
- Mediation: indirect effect of sharing on post-task closeness through trust (beta = 2.38, 95% CI [0.64, 5.83]); sharing to trust beta = .98, trust to closeness beta = 2.44, direct effect after including trust beta = 0.12, total effect beta = 2.49 (marginal)
- Aggregate-level correlations between sharing bias (Pos minus Neg) and IERQ total and subscale scores were null (rs < .10)

**Effect sizes:**

- eta-squared = 0.02 (condition on sharing); eta-squared = 0.01 (run); eta-squared = 0.001 (condition x run); eta-squared = 0.17 (condition on trust), 0.09 (with magnitude covariate); eta-squared = 0.09 (condition on closeness), 0.06 (time), 0.10 (condition x time); logistic betas: valence .20, Pos .22, Neg -.12 (all trials); Pos .36, Neg -.21, likes .001, people -.09 (positive trials only); r(41) = .51 (sharing-trust), .50 (trust-closeness), .28 (sharing-closeness, marginal), .30 (trust-IERQ), .06 (closeness-IERQ); mediation betas: indirect 2.38 (95% CI [0.64, 5.83]), a-path .98, b-path 2.44, direct 0.12, total 2.49. The positive-vs-neutral photo comparison and the model comparisons are reported only as test statistics (t(84) = 2.62 with 95% CI [-0.28, -0.04]; Wilcoxon z = -2.77, -5.12, -5.25) with no standardized effect size.

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (three anonymous same-sex peers) [social] |
| Source content | outcome (peer-delivered evaluative feedback: thumbs-up 'like' vs thumbs-down 'dislike' on the shared photo) [social] |
| Target type | other (each individual peer, tracked separately) [social] |
| Target content | outcome (the expected probability that the peer will return positive feedback; the model's tracked quantity is p_i(t), the expected probability of a 'like' from peer i). The paper interprets this learned expectation as an impression of the peer, and its downstream measures (trust, closeness) index a state/trait attribution, but the modelled learning target is the expected feedback outcome. [social] |

## Algorithmic level

**Winning model:** Loss-Gain + IERQ model: valence-specific Rescorla-Wagner updating of the expected probability of positive peer feedback, with the initial expectation scaled by the participant's trait interpersonal emotion regulation score (alpha_pos = 0.83, alpha_neg = 0.06, beta = 0.65, Phi = 2.32; 4 free parameters)

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Rescorla-Wagner (valence-asymmetric / loss-gain variant, per Frank et al. 2007 and Fareri et al. 2012) with softmax choice rule

**Class:** prediction error learning with valence-asymmetric updating and value-based choice; expected value of the social outcome drives the share/no-share decision

**MB / MF / Bayesian:** MF

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- alpha_pos [S] = 0.83 (SE 0.06), learning rate for positive peer feedback (a 'like'); alpha_neg [S] = 0.06 (SE 0.03), learning rate for negative peer feedback (a 'dislike'); beta = 0.65 (SE 0.06), softmax inverse-temperature/exploration parameter; Phi [S] = 2.32 (SE 0.11), free parameter scaling the participant's IERQ score to set the initial expected probability p_i(0). For comparison models: EV model beta = 0.95 (SE 0.03); Standard RL alpha = 0.09 (SE 0.04), beta = 0.96 (SE 0.02); L-G alpha_pos = 0.90 (SE 0.04), alpha_neg = 0.06 (SE 0.03), beta = 0.91 (SE 0.03). Parameter-to-column assignment in Table 2 was inferred from column alignment because the Greek symbols in the table header did not survive PDF text extraction; the alpha_pos and alpha_neg columns are explicitly sub-labelled 'Positive Feedback' and 'Negative Feedback', and alpha_pos = 0.83 and alpha_neg = 0.06 are confirmed in the main text.

**Update rule (LLM generated):**

$$
p_i(t) = p_i(t-1) + \alpha _{pos}  max( - p_i(t-1), 0) + \alpha _{neg}  min( - p_i(t-1), 0)
$$

**Social term (LLM generated):**

```text
α_pos ∗ max(Υ − p_i(t−1), 0) + α_neg ∗ min(Υ − p_i(t−1), 0): Υ is the peer i's like/dislike feedback and p_i(t) the expected probability that peer i responds positively (Supplemental Eq. 1-2); p_i(0) = Φ ∗ ι sets the prior expectation from the participant's interpersonal emotion regulation score (Supplemental Eq. 7)
```

**Social parameter(s):** alpha_pos and alpha_neg [S]: separate learning rates governing how strongly a peer's 'like' versus 'dislike' updates the participant's expected probability that that peer will respond positively; the strong asymmetry (0.83 vs 0.06) is the paper's central computational claim that positive social feedback is weighted far more heavily than negative. Phi [S]: free parameter that scales each participant's Interpersonal Emotion Regulation Questionnaire score into the initial expected probability of positive feedback, linking real-life interpersonal emotion regulation tendencies to prior expectations about peers.

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| Expected Value (EV) model | expected-value / softmax, no trial-by-trial updating | 1 | AIC = 165.47 (SE 4.35) |
| Standard RL model | Rescorla-Wagner, single learning rate | 2 | AIC = 165.42 (SE 4.49) |
| Loss-Gain (L-G) model | Rescorla-Wagner, separate positive and negative learning rates | 3 | AIC = 145.02 (SE 2.57) |
| Loss-Gain + IERQ (L-G + IERQ) model - WINNER | Rescorla-Wagner, separate positive and negative learning rates, initial expectation scaled by IERQ score | 4 | AIC = 144.53 (SE 2.44) |

**Comparison metric:** AIC, compared across participants with Wilcoxon signed-rank tests (L-G + IERQ vs each alternative)

**Fitting method:** individual-level-fit; maximum likelihood via MATLAB fmincon maximizing the trial-by-trial log likelihood of each participant's share/no-share choices, with 100 random start locations (RMsearch) to reduce local minima; implemented with the Cosanlab Toolbox

**Fitted data:** choice behavior (trial-by-trial share vs no-share decisions). The winning model additionally takes each participant's IERQ self-report score as a fixed per-subject input scaling the initial expectation; the questionnaire itself was not fitted.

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
| 8. Validate the winning model | No |
| 9. Analyze the winning model | Partial |
| 10. Report results transparently | Yes |

## Implementation level

**fMRI model type:** none (no neuroimaging in this study)

**Analysis type:** N/A

**Contrasts:**

- N/A (no neuroimaging)

**Key regions:** N/A (no neuroimaging)

### Peak coordinates (MNI)

N/A (no neuroimaging)

## Study methodology, limitations and future directions

**Field of study:** Psychology

**Method:** behavioural (in-lab, PsychoPy2). Skin conductance was preregistered and recorded but the recordings failed quality criteria for 35 participants and were neither analyzed nor reported. No neuroimaging.

**Population:** Healthy young adults (university undergraduates, psychology subject pool, all active Instagram users) (18-32 years (M = 20.89, SD = 2.76))

**Sample size:** N = 43 in the main behavioural analyses (28 female; ages 18-32, M = 20.89, SD = 2.76); N = 42 in the computational models (one further participant excluded for sharing on <10% of trials). Data were collected from 66 participants; 18 were excluded before analysis (5 ineligible for Day 2, 4 lost to follow-up, 4 withdrew, 3 disbelieved the cover story, 1 misunderstood instructions, 1 experimenter error) and 4 more during analysis for non-response on at least half of trials in a condition. Rutgers University-Newark undergraduates recruited through the psychology subject pool; all had an active Instagram account with at least 40 posted photos. A priori power analysis targeted >80% power with N = 40 based on pilot effect sizes.

**Publication type:** peer-reviewed journal (accepted-manuscript version; volume, issue and page numbers are not present in the file read, so the citation uses the APA advance-online-publication form)

**Preregistered:** Yes (partial). The primary behavioural hypotheses were preregistered on OSF, but the authors state that preregistration occurred after data collection began, though before any data were analyzed. The computational modelling was exploratory and not preregistered, and the main sharing analysis deviates from the preregistered plan by including run 2.

**Code / repository:** not reported

**Limitations (from the paper):**

- We recognize that our choice of stimuli and study design may limit the extent to which we can generalize our findings to other forms of sharing and feedback, including in-person sharing and comments versus likes
- unlike past research, which has primarily studied social sharing in the context of close relationships, our study focuses on feedback from unfamiliar peers
- not all instances of social sharing and peer feedback, particularly on social media, has positive outcomes, and further work is needed to disentangle in what contexts and populations positive social sharing might be most beneficial
- while we offer preliminary insights into variations in who may be more likely to share and be more sensitive to social feedback, our findings are limited by sample size and demographics (young adults, primarily women) and would benefit from replications with larger, more representative samples
- while our paradigm was designed to balance naturalistic sharing with experimental control, future work is needed to confirm whether our findings generalize outside of the laboratory
- the computational model is described throughout as exploratory
- (supplement) given the exploratory nature of this analysis, we did not correct for multiple comparisons, and the findings should be interpreted cautiously as the sample size was underpowered for correlational analyses
- (supplement) the quality of the skin conductance recordings was poor and we therefore chose not to analyze the data or report this analysis in the main text
- (supplement) our original pre-registration proposed to only analyze sharing during the first and third runs, however we later realized that this analysis was underpowered.

**Future directions (from the paper):**

None recorded.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: social; context: social |
| Algorithmic | parametric; source+target |
| Neural | no imaging |

## Fields flagged low or medium confidence

- model_params - MEDIUM: the Greek symbols in the Table 2 header did not survive text extraction from the PDF, so the mapping of the four numeric columns to alpha_pos, alpha_neg, beta and Phi was inferred from column alignment against the sub-header ('Positive Feedback', 'Negative Feedback') and against the single-parameter EV row. alpha_pos = 0.83 and alpha_neg = 0.06 are independently confirmed in the main text; beta = 0.65 and Phi = 2.32 for the winning model are HIGH on the numbers but MEDIUM on which label attaches to which. Also, Phi = 2.32 is inconsistent with the constraint printed in the supplement.
- model_mb_mf - MEDIUM: the authors never use the model-based/model-free vocabulary; MF is inferred from the fact that the model updates a cached expected probability by prediction error with no transition or structure model.
- learning_about target content - MEDIUM: the modelled quantity is the expected probability of a positive outcome from a given peer, which I coded as 'outcome'; the paper's own framing ('forming impressions about a social partner') would support a state/trait coding, and the downstream trust and closeness measures are trait-like.
- publication_type / citation - MEDIUM: the file is the accepted-manuscript version and carries no volume, issue or page numbers, so the citation uses the advance-online-publication form and the year 2022 taken from the APA copyright line.
- wc_rule9 - MEDIUM: fitted learning rates are reported and interpreted substantively (positive weighted over negative), but alpha_pos and alpha_neg are never compared statistically and the winning model's parameters are not related to behaviour or to individual differences in any inferential test, hence Partial rather than Yes.
- wc_rule1 - MEDIUM: scored Yes because the task does isolate feedback-driven sharing with a within-subject manipulation and a neutral-picture control, but the condition effect on sharing is small (eta-squared = 0.02) and marginal under the preregistered analysis.
- effect_size - HIGH for the values listed, but note that several key comparisons (positive vs neutral sharing, all model comparisons) are reported only as test statistics with no standardized effect size.
- sample_size - HIGH for N = 43/42, MEDIUM on the exact sex breakdown of the modelling subsample, which is not reported.

---

Study ID `b8ffe06d669e0bf1d_s1` · [Open this study on the review website](../index.html#paper/brudner2022a)
