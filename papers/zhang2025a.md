# Zhang et al. (2025), Study 1 of 2

**Advantageous and disadvantageous inequality aversion can be taught through learning of others' preferences**

Zhang, S., FeldmanHall, O., Hétu, S., & Otto, A. R. (2025). Advantageous and disadvantageous inequality aversion can be taught through learning of others' preferences. *eLife*, *14*, e102800. https://doi.org/10.7554/eLife.102800

2025 · peer-reviewed journal · [DOI: 10.7554/eLife.102800](https://doi.org/10.7554/eLife.102800) · [code/repository](https://osf.io/6xn5b)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: none

Studies in this paper: Study 1 · [Study 2](zhang2025b.md)

Tags: Wilson–Collins validated (simulation, parameter and model recovery, posterior predictive checks), code available, online, Healthy adults, Neuroscience

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Preferences usually treated as stable dispositions can be shifted by working out what someone else considers fair, and the shift carries over into the learner's own later judgments. Fairness norms may therefore spread through ordinary inference about other people rather than requiring explicit instruction or enforcement.

**Research question (LLM generated):** Whether one person's fairness preferences can be transmitted to another simply by learning what that person prefers.

**Study focus (LLM generated):** Learning another's fairness/inequity preferences from trial-by-trial teacher feedback (norm contagion; advantageous and disadvantageous inequity aversion)

**Task description:** Participants played a modified Ultimatum Game across three phases. In the Baseline and Transfer phases, they acted as Receiver responding to offers ranging from extreme disadvantageous to extreme advantageous inequity. In the Learning phase, they acted as a third-party agent deciding on behalf of a Teacher (Receiver), receiving trial-by-trial feedback about the Teacher's preferred response.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Other (Teacher); Teacher's preferred accept/reject feedback on Ultimatum Game offers |
| Target (learns about) | Other (Teacher); Teacher's latent inequality aversion preferences (envy for Dis-I, guilt for Adv-I) |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | alpha_0 (initial envy), beta_0 (initial guilt), η (learning rate), τ (inverse temperature) |
| θ, social parameter | β |
| Y, fit to | choice behavior (accept/reject decisions in Learning phase) |

## Computational level

**Players:** Single agent (participant), dyadic (Teacher as observed partner; fictitious Proposers). Between-subjects: Adv-Dis-I-Averse condition (N=100) vs. Dis-I-Averse condition (N=100).

**Agent constellation:** Dyadic-observation (Participant passively receives trial-by-trial feedback revealing one Teacher's (fixed, predetermined) punishment preferences with no live back-and-forth; the rotating fictitious Proposers are incidental one-shot roles, not the social-learning target.)

**Topic (LLM generated):** Social exchange; Mentalizing and social inference; Affective, moral and prosocial learning; Fairness and inequity; Punishment and sanctioning; Preference learning; Moral learning

**Agent goal:**

- Prediction: Predicting whether the Teacher would have preferred to accept or reject each Ultimatum Game offer (90:10, 70:30, 50:50, 30:70, 10:90) before the Teacher's preferred response is revealed.
- Inference: Inferring the Teacher's latent inequity-aversion preferences, formalized in the winning Preference Inference model as a Fehr-Schmidt 'envy' parameter (aversion to disadvantageous inequity) and a 'guilt' parameter (aversion to advantageous inequity), updated trial by trial from the Teacher's feedback.
- Evaluation: Rating how fair each offer split is on a 1-7 scale, and revaluing advantageous-inequity offers (30:70, 10:90) as more unfair after exposure to an Adv-I-averse Teacher.
- Action / policy: Choosing to accept or reject each proposed split, on the Teacher's behalf during the Learning phase and on one's own behalf during the Baseline and Transfer phases.
- Rule acquisition: Acquiring the Teacher's general fairness norm (punish any unequal split, including splits that favor oneself) as a latent preference structure rather than a set of offer-specific accept/reject associations; the Preference Inference model beat three naive RL models and a Similarity RL model on AIC.

**Partner type:** artificial (The Teacher and all Proposers were scripted: offers were pre-determined by the experimenters and the Teacher's accept/reject feedback and fairness ratings followed a fixed condition-specific schedule. Participants were told the Proposers were concurrently participating in real time and that there was a single unvarying Teacher; the authors report replicating results after excluding participants who expressed disbelief.)

**Setting:** online

**Stimuli:** Monetary offer splits in Ultimatum Game (90:10, 70:30, 50:50, 30:70, 10:90 with jitter), text-based feedback (Teacher's preferred accept/reject), fairness ratings (1-7 scale)

### Main results and effect sizes

- Main Results:
- Participants exposed to Adv-Dis-I-Averse Teacher increased rejection of 30:70 Adv-I offers relative to Dis-I-Averse condition (β = 0.10, SE = 0.04)
- Participants exposed to Adv-Dis-I-Averse Teacher increased rejection of 10:90 Adv-I offers relative to Dis-I-Averse condition (β = 0.15, SE = 0.04)
- Fairness ratings for 30:70 offers changed more in Adv-Dis-I-Averse condition (β = −0.86, SE = 0.17)
- Fairness ratings for 10:90 offers changed more in Adv-Dis-I-Averse condition (β = −1.04, SE = 0.17)
- Learning phase: larger increase in rejection rates for Adv-I 30:70 offers in Adv-Dis-I-Averse condition (β = 0.77, SE = 0.24)
- Learning phase: larger increase in rejection rates for Adv-I 10:90 offers in Adv-Dis-I-Averse condition (β = 1.10, SE = 0.33)
- Preference Inference model best fit (lowest AIC across 7 models)

**Effect sizes:**

- Standardized regression coefficients (β) from mixed-effects logistic/linear models reported above. No Cohen's d, r, or η² reported.

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (Teacher) [social] |
| Source content | action/policy (Teacher's preferred accept/reject responses to offers) [social] |
| Target type | other (Teacher) [social] |
| Target content | state (mental state; latent fairness preferences — envy and guilt parameters) [social] |

## Algorithmic level

**Winning model:** Preference Inference model (Fehr-Schmidt utility with trial-by-trial updating of α [envy] and β [guilt]; 4 params: α₀, β₀, η, τ)

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Rescorla-Wagner

**Class:** Preference inference / belief updating (about another's latent fairness preferences)

**MB / MF / Bayesian:** MB

**Learning algorithm class (LLM generated):** model-based RL

**Parameters** ([S] marks a social parameter):

- α₀: initial envy parameter (Dis-I aversion), range [0, 10]
- β₀: initial guilt parameter [S] (Adv-I aversion), range [0, 10]
- η: learning rate for updating α and β, range [0, 5]
- τ: inverse temperature (softmax), governs decision noise  Mean fitted values: Not reported in main text. Noted in Supplementary file 1H (supplement not accessible).

**Update rule (LLM generated):**

```text
α_{t+1} = α_t, if α_t > α_lb; α_t + η·(α_lb − α_t), otherwise (Eq. 8, Materials and methods, Model 6 'preference inference'); with α_lb = offer/(50 − offer) from U(accept offer) = offer − α·(50 − offer) < 0 (Eqs. 6–7); after acceptance, α_{t+1} = α_t + η·(α_ub − α_t) when α_t ≥ α_ub (Eq. 11); the identical procedure updates the guilt parameter β on Adv-I offers
```

**Social term (LLM generated):**

```text
U(accept offer) = offer − α·max(50 − offer, 0) − β·max(offer − 50, 0); U(reject offer) = 0 (Eqs. 2–3; α = Teacher's envy / Dis-I aversion, β = Teacher's guilt / Adv-I aversion, inferred from the Teacher's feedback); P(reject offer) = exp(τ·U_reject) / (exp(τ·U_reject) + exp(τ·U_accept)) (Eq. 4)
```

**Social parameter(s):** β (guilt) — captures the Teacher's aversion to advantageous inequity; α (envy) — captures aversion to disadvantageous inequity. Both are social parameters [S] as they represent inferred preferences of another agent (the Teacher).

**Social parameter, fitted value:** β (range 0–10)

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| Random Choosing | Null/baseline | 5 | AIC |
| Static Preference (Fehr-Schmidt) | Utility function (Fehr-Schmidt) | 3 | AIC |
| Basic RL | Rescorla-Wagner | 2 | AIC |
| Offer-Sensitive RL | Rescorla-Wagner (separate LRs per offer) | 6 | AIC |
| Offer-Sensitive RL with Separate Initial Values | Rescorla-Wagner (separate LRs + initial values) | 7 | AIC |
| Preference Inference | Fehr-Schmidt + delta updating | 4 | AIC |
| Similarity RL | Rescorla-Wagner with Gaussian generalization | 4 | AIC |

**Comparison metric:** AIC (Akaike Information Criterion)

**Fitting method:** individual-level-fit (MLE with 100 random start points per participant)

**Fitted data:** choice behavior (accept/reject decisions in Learning phase)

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

**Study design:** experiment (Teacher's inequity-aversion preferences (Adv-Dis-I-Averse vs Dis-I-Averse), between-subjects, in a third-party Ultimatum Game learning phase)

**Field of study:** Neuroscience

**Method:** behavioral / online (Amazon Mechanical Turk)

**Population:** healthy adults

**Sample size:** N = 200 (100 per condition: Adv-Dis-I-Averse and Dis-I-Averse); M age = 37.53 (SD = 10.88); 75 females. US-based, recruited via Amazon Mechanical Turk.

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Role of modeling:** mediator / correlate (The model-inferred guilt parameter increased trial-by-trial only in the Adv-Dis-I-Averse condition (not the Dis-I-Averse condition), capturing the condition-driven acquisition of advantageous-inequity aversion.)

**Code / repository:** [https://osf.io/6xn5b](https://osf.io/6xn5b)

**Limitations (from the paper):**

- Conclusions are based on comparison between two conditions that both expose participants to inequity-averse Teachers, so Dis-I-Averse condition may not provide a "pure" assessment of default tendency
- previous work with random-preference teacher found little spontaneous change, but stricter controls needed
- only one Teacher with no meaningful identity or social attributes
- future work should examine teacher identity and number of teachers
- social contagion effects may require repeated interactions with the same individual.

**Future directions (from the paper):**

- Work examining transmission of advantageous inequity aversion would benefit from stricter control conditions, either with no feedback or an indifferent teacher, to further clarify whether the rejection rates difference between these two conditions is driven by the Dis-I aversion or the Adv-Dis-I aversion condition.
- Future work should aim to examine the influence of the teacher's identity, and its concordance with the learner's identity, on the strength of contagion effects.
- Future work should seek to understand how the relative balance of repeated experience with identical teachers versus the number of distinct teachers modulates the strength of contagion effects in Adv-I/Dis-I punishment preferences.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: social; context: social |
| Algorithmic | structural; source+target |
| Neural | no imaging |

## Task figure

![Task figure](../task_figures/a00e7bc280f881edb.jpg)

Automatically extracted from the paper PDF: the largest image on the page carrying the Figure 1 caption. Occasionally this is the wrong panel.

---

Study ID `a00e7bc280f881edb_s1` · [Open this study on the review website](../index.html#paper/zhang2025a)
