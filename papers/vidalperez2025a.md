# Vidal-Perez et al. (2025), Study 1 of 2

**Disinformation elicits learning biases**

Vidal-Perez, J., Dolan, R. J., & Moran, R. (2025). Disinformation elicits learning biases. *eLife*, *3*(v3). https://doi.org/10.7554/eLife.106073.3

2025 · reviewed preprint (elife) · [DOI: 10.7554/eLife.106073.3](https://doi.org/10.7554/eLife.106073.3) · [code/repository](https://osf.io/preprints/psyarxiv/4zkxw/)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 4

Studies in this paper: Study 1 · [Study 2](vidalperez2025b.md)

Tags: Wilson–Collins validated (simulation, parameter and model recovery, posterior predictive checks), preprint, code available, online, Healthy adults, Psychiatry / Computational psychiatry

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** People graded how much they learned from a report according to its stated credibility, but imperfectly: they undervalued sources of intermediate reliability, and their tendency to weight good news more heavily than bad grew as credibility fell. Explicitly labeling a source as unreliable does not neutralize it, and it leaves room for self-favoring distortion.

**Research question (LLM generated):** How people learn from outcome reports when they have been told in advance how likely each source is to be telling the truth.

**Study focus (LLM generated):** Learning from feedback agents of instructed credibility (disinformation): first-pass version with four agents (50%, 70%, 85%, 100% credibility), one bandit pair per block, and blocks in which the two bandits were secretly equally rewarding

**Task description:** Participants chose between slot machines whose true outcomes were hidden, and were told each outcome by a computerized feedback agent whose truth-telling probability was explicitly instructed and quizzed beforehand via a star rating. A performance bonus was paid on the true outcomes, which could differ from the reported feedback. 15 blocks of 16 trials with a single bandit pair each (4 trials per agent); 5 blocks had bandits at 25%/75% reward probability and 10 had two equally rewarding bandits. Participants also completed a veridical-feedback bandit task before and after.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Other (feedback agents of varying credibility); reward/non-reward outcome feedback |
| Target (learns about) | World; bandit reward probabilities (which option is more rewarding) |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | CA+_1star, CA-_1star, CA+_2star, CA-_2star, CA+_3star, CA-_3star, CA+_4star, CA-_4star, f_Q, PERS, f_p |
| θ, social parameter | [S] Credibility-dependent CA parameters |
| Y, fit to | choice behavior |

## Computational level

**Players:** Single agent (participant), multi-target (3 computerized feedback agents of varying credibility in main study; 4 agents in discovery study)

**Agent constellation:** Group [medium confidence] (Participants received outcome feedback from 3 (main study) or 4 (discovery study) computerized 'feedback agents' of varying credibility, one per trial in randomly interleaved order across the experiment. Multiple simultaneous information sources without an explicit network/graph or fixed sequential-cascade order, so coded as Group; note the agents are automated/computerized rather than genuine human social partners, which is a separate eligibility consideration.)

**Topic (LLM generated):** Advice, instruction and communicated information; Source credibility and expertise; Evaluative feedback from an agent

**Agent goal:**

- Prediction: Predicting which bandit in a pair truly rewards more often, given only reports of the latent outcome.
- Inference: Inferring whether a given feedback report is truthful or a lie, given the agent's instructed credibility (50%, 70%, 85% or 100%); the paper analyses credit assignment separately for feedback inferred to be true.
- Action / policy: Choosing which of the two slot machines to play on each trial.

**Partner type:** artificial (Computerized feedback agents, explicitly described to participants as programmed sources with a stated truth-telling probability indicated by a star rating and quizzed before the task.)

**Setting:** online

**Stimuli:** Identicons (bandits), star-rated feedback agents, binary reward/non-reward feedback (dollar sign / sad emoji)

### Main results and effect sizes

- Main Results:
- Feedback valence increased choice repetition (b = 1.02, F(1,2462) = 617.38) and interacted with agent credibility (F(3,2462) = 196.61)
- Credit-assignment parameters increased with credibility (F(3,412) = 98.77)
- Credibility-CA model beat the instructed-credibility Bayesian model for 80.8% of participants (z = 6.17)
- DIVERGENCE FROM THE MAIN STUDY: no feedback effect on choice repetition (b = -0.09, t(2462) = -1.21) and no positive credit assignment (b = -0.13, t(412) = -1.07) for the 50%-credibility agent
- Participants underestimated intermediate credibilities (2-star median = -0.06, z = 4.90; 3-star median = -0.27, z = -4.49)
- Overall positivity bias in credit assignment (b = 0.94, F(1,824) = 42.60)
- Relative valence bias positive for all low-credibility agents but not the fully credible agent (b = 0.03)

**Effect sizes:**

- Feedback valence increased choice repetition (b = 1.02, F(1,2462) = 617.38) and interacted with agent credibility (F(3,2462) = 196.61)
- Credit-assignment parameters increased with credibility (F(3,412) = 98.77)
- Credibility-CA model beat the instructed-credibility Bayesian model for 80.8% of participants (z = 6.17)
- DIVERGENCE FROM THE MAIN STUDY: no feedback effect on choice repetition (b = -0.09, t(2462) = -1.21) and no positive credit assignment (b = -0.13, t(412) = -1.07) for the 50%-credibility agent
- Participants underestimated intermediate credibilities (2-star median = -0.06, z = 4.90; 3-star median = -0.27, z = -4.49)
- Overall positivity bias in credit assignment (b = 0.94, F(1,824) = 42.60)
- Relative valence bias positive for all low-credibility agents but not the fully credible agent (b = 0.03)

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (computerized feedback agents representing social agents) [social] |
| Source content | outcome (reward/non-reward feedback about bandit choice) [non-social] |
| Target type | world (bandit reward probabilities) [non-social] |
| Target content | outcome (which bandit is more rewarding) [non-social] |

## Algorithmic level

**Winning model:** Credibility-Valence-CA model (6 CA params: CA+/CA- per agent; plus forgetting f_Q, perseveration PERS, f_p). Also important: Truth-CA model used as measurement tool.

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Rescorla-Wagner

**Class:** Prediction error learning / credit assignment

**MB / MF / Bayesian:** MF

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- CA (credit assignment per agent) — magnitude of Q-value update after feedback. In credibility-CA: CA_1star, CA_2star, CA_3star. In credibility-valence-CA: CA+_1star, CA-_1star, CA+_2star, CA-_2star, CA+_3star, CA-_3star
- f_Q (forgetting rate for Q-values, [0,1])
- PERS (perseveration magnitude)
- f_p (forgetting rate for perseveration, [0,1])
- TB (truth bonus, in Truth-CA model; mean=0.21)
- [S] CA parameters are implicitly social as they are modulated by social agent credibility
- For Bayesian models: β (inverse temperature), C_1star, C_2star (free credibility params)
- Mean fitted values not systematically reported for all parameters (individual-level ML fitting; see SI 3.3 tables for distributions)

**Update rule (LLM generated):**

```text
Q(chosen) ← (1 − f_Q) * Q(chosen) + CA(agent, valence) * F (Eq. 1); Q(non − chosen) ← (1 − f_Q) * Q(non − chosen) (Eq. 2) (Materials and Methods, 'Computational models: RL Models', eLife 14:RP106073 v3, p. 21)
```

**Social term (LLM generated):**

```text
CA(agent, valence): a separate credit-assignment parameter per feedback agent credibility and feedback valence, CA_0.5+, CA_0.75+, CA_1+, CA_0.5−, CA_0.75−, CA_1− (Credibility-Valence-CA model, Table 1, Methods p. 21); 'The Credibility-Valence-CA model included distinct CA parameters for rewarding (CA+) and nonrewarding feedback (CA−) for each agent' (p. 22)
```

**Social parameter(s):** [S] Credibility-dependent CA parameters — credit assignment magnitude modulated by social agent credibility (star rating). The credibility parameters in the free-credibility Bayesian model (C_1star, C_2star) represent distorted credibility attributed to social agents.

**Social parameter, fitted value:** [S] Credibility-dependent CA parameters

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| Null-CA | Credit Assignment RL | 4 | BGLRT |
| Credibility-CA | Credit Assignment RL | 6 | BGLRT/PBCM |
| Credibility-Valence-CA | Credit Assignment RL | 9 | BGLRT |
| Constant-Feedback-Valence-Bias CA | Credit Assignment RL | 7 | BGLRT |
| Truth-CA | Credit Assignment RL | 7 | used as measurement tool |
| Instructed-Credibility Bayesian | Bayesian belief updating | 1 | PBCM |
| Free-Credibility Bayesian | Bayesian belief updating | 3 | PBCM |
| Instructed-Credibility Bayesian + perseveration | Bayesian belief updating | 3 | PBCM |
| Free-Credibility Bayesian + perseveration | Bayesian belief updating | 5 | PBCM |

**Comparison metric:** Parametric Bootstrap Cross-fitting Method (PBCM) for Bayesian vs CA models; Bootstrap Generalized Likelihood Ratio Test (BGLRT) for nested CA models

**Fitting method:** individual-level-fit (ML estimation, 10 random initializations per participant)

**Fitted data:** choice behavior

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | Yes |
| 3. Simulate, simulate, simulate | Yes |
| 4. Fit the parameters | Yes |
| 5. Check parameter recovery | Yes |
| 6. Check model recovery | Yes |
| 7. Fit real data and compare models | Yes |
| 8. Validate the winning model | Yes |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | Partial |

## Implementation level

**fMRI model type:** none

**Analysis type:** N/A

### Peak coordinates (MNI)

N/A — no neuroimaging

## Study methodology, limitations and future directions

**Study design:** experiment (source credibility of feedback agents (3-star/2-star/1-star truth-telling probability) and feedback valence in a disinformation two-armed bandit task)

**Field of study:** Psychiatry / Computational psychiatry

**Method:** Behavioral / online (Prolific + Gorilla platform)

**Population:** healthy adults (M=39.33)

**Sample size:** N = 104 analyzed of 111 recruited on Prolific (M_age 36.23 +/- 11.26, 50 female; 7 excluded for repeating or alternating key presses on >70% of trials). A subset (n = 79) completed eight psychiatric self-report questionnaires. Ethics UCL 6649/004.

**Publication type:** reviewed preprint (elife)

**Preregistered:** Not reported

**Role of modeling:** outcome / biomarker (Fitted credit-assignment parameters increased as a function of the manipulated agent-credibility condition and revealed condition-dependent biases (relative positivity bias amplified for low-credibility agents; positive CA even for the fully non-credible 1-star agent), with parameters compared across the credibility conditions.)

**Code / repository:** [https://osf.io/preprints/psyarxiv/4zkxw/](https://osf.io/preprints/psyarxiv/4zkxw/)

**Limitations (from the paper):**

- Several factors may limit the external validity of the task, including that participants were explicitly instructed about the credibility of information sources
- in many real-life scenarios, individuals need to learn the credibility of information sources based on their own experience
- in the task, the experimenter fully controlled the credibility of the information source, whereas in real life people can exercise a degree of control over information credibility
- feedback agents served as rudimentary representations of social agents who lied randomly and arbitrarily rather than strategically
- further studies are required to determine whether positivity bias in the task is indeed a form of confirmation bias
- future studies could benefit from designs that better dissociate learning asymmetries from gradual perseveration.

**Future directions (from the paper):**

- Future studies should explore if and under what assumptions, about the task's generative structure and/or learner's priors and objectives, more complex Bayesian models (e.g., active inference) might account for our empirical findings.
- Future studies should explore more systematically how the ability to filter random feedback depends on cognitive load.
- Future studies could also benefit from using designs that are better suited for dissociating learning asymmetries from gradual perseveration.
- This raises an important open question: how do individuals form beliefs about feedback truthfulness... Future research should address this by eliciting trial-by-trial beliefs about feedback truthfulness.
- Future studies could address this question by directly comparing learning from statistically equivalent sources framed as either lying or noisy.
- Future studies could bridge this by incorporating deceptive social partners into observational learning, offering a chance to develop unified models of how individuals integrate social information when credibility is paramount.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: partly; target: none; context: social |
| Algorithmic | parametric; source+target |
| Neural | no imaging |

## Fields flagged low or medium confidence

- effect_size: MEDIUM — only regression coefficients (b) and F-statistics reported; no standardized effect sizes
- social_param: MEDIUM — CA parameters are modulated by social agent credibility but the parameters themselves are not exclusively social
- eligibility_flag: MEDIUM — borderline social context (automated social agents; non-social learning target)
- model_params fitted values: LOW — mean fitted values for all parameters not systematically reported in text (shown in SI figure distributions)

---

Study ID `aacdf803808aa7093_s1` · [Open this study on the review website](../index.html#paper/vidalperez2025a)
