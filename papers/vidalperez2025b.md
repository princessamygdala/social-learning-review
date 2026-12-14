# Vidal-Perez et al. (2025), Study 2 of 2

**Disinformation elicits learning biases**

Vidal-Perez, J., Dolan, R. J., & Moran, R. (2025). Disinformation elicits learning biases. *eLife*, *3*(v3). https://doi.org/10.7554/eLife.106073.3

2025 · reviewed preprint (elife) · [DOI: 10.7554/eLife.106073.3](https://doi.org/10.7554/eLife.106073.3) · [code/repository](https://osf.io/preprints/psyarxiv/4zkxw/)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 4

Studies in this paper: [Study 1](vidalperez2025a.md) · Study 2

Tags: Wilson–Collins validated (simulation, parameter and model recovery, posterior predictive checks), preprint, code available, online, Healthy adults, Psychiatry / Computational psychiatry

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Credit assignment scaled with instructed credibility, but people also learned from feedback they had been told was entirely uninformative, and how much a credible source moved them depended on the credibility of the preceding trial, neither of which any of the candidate models anticipated. Known unreliability is applied only approximately and in a context-dependent way, so instructed disinformation is discounted incompletely.

**Research question (LLM generated):** Whether people discount feedback in proportion to how credible the source has been declared to be.

**Study focus (LLM generated):** Confirmatory redesign with three feedback agents (50%, 75%, 100% credibility) and three interleaved bandit pairs per block, enabling a test of a credibility-context (contrast) effect

**Task description:** Participants chose between slot machines whose true outcomes were hidden, and were told each outcome by a computerized feedback agent whose truth-telling probability was explicitly instructed and quizzed beforehand via a star rating. A performance bonus was paid on the true outcomes, which could differ from the reported feedback. Each block contained 3 bandit pairs presented over 15 trials each in randomly interleaved order, with each agent giving feedback on 5 trials per pair; within each pair one bandit truly rewarded on 75% of trials and the other on 25%.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Other (feedback agents of varying credibility); reward/non-reward outcome feedback |
| Target (learns about) | World; bandit reward probabilities (which option is more rewarding) |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | CA+_1star, CA-_1star, CA+_2star, CA-_2star, CA+_3star, CA-_3star, f_Q, PERS, f_p |
| θ, social parameter | [S] Credibility-dependent CA parameters |
| Y, fit to | choice behavior |

## Computational level

**Players:** Single agent (participant), multi-target (3 computerized feedback agents of varying credibility in main study; 4 agents in discovery study)

**Agent constellation:** Group

**Topic (LLM generated):** Advice, instruction and communicated information; Source credibility and expertise; Evaluative feedback from an agent

**Agent goal:**

- Prediction: Predicting which bandit of each of the three interleaved pairs is truly rewarding (75% vs 25%) from reports that may be lies.
- Inference: Inferring the veracity of each report from the reporting agent's instructed credibility, the basis of the credibility-modulated credit-assignment parameters and of the free-credibility Bayesian model that estimated subjectively distorted credibilities.
- Action / policy: Choosing one of the two bandits on each trial, with choice repetition after positive feedback as the behavioral index of learning.

**Partner type:** artificial (Three computerized feedback agents with explicitly instructed truth-telling probabilities shown as a star rating.)

**Setting:** online

**Stimuli:** Identicons (bandits), star-rated feedback agents, binary reward/non-reward feedback (dollar sign / sad emoji)

### Main results and effect sizes

- Main Results:
- Choice accuracy above chance (0.62, t(203) = 19.94), improving with experience (t(203) = 19.95)
- Feedback valence increased choice repetition (b = 0.72, F(1,2436) = 1369.6) and interacted with credibility (F(2,2436) = 307.11)
- Credit-assignment parameters increased with credibility (F(2,609) = 212.65)
- DIVERGENCE FROM THE DISCOVERY STUDY: participants DID learn from statistically uninformative 50%-credibility feedback (choice repetition b = 0.25, t(2436) = 8.05; credit assignment b = 0.23, t(609) = 4.54)
- Contrast effect unique to this study: the fully-credible feedback effect decreased with the credibility of the preceding trial (valence x context F(2,2086) = 11.47), predicted by no model
- Positivity bias overall (b = 0.64, F(1,1218) = 37.39), but NO valence x credibility interaction in absolute terms (F(2,1218) = 0.12)
- Truth-CA model truth-bonus significantly positive (mean = 0.21, t(203) = 3.12)

**Effect sizes:**

- Choice accuracy above chance (0.62, t(203) = 19.94), improving with experience (t(203) = 19.95)
- Feedback valence increased choice repetition (b = 0.72, F(1,2436) = 1369.6) and interacted with credibility (F(2,2436) = 307.11)
- Credit-assignment parameters increased with credibility (F(2,609) = 212.65)
- DIVERGENCE FROM THE DISCOVERY STUDY: participants DID learn from statistically uninformative 50%-credibility feedback (choice repetition b = 0.25, t(2436) = 8.05; credit assignment b = 0.23, t(609) = 4.54)
- Contrast effect unique to this study: the fully-credible feedback effect decreased with the credibility of the preceding trial (valence x context F(2,2086) = 11.47), predicted by no model
- Positivity bias overall (b = 0.64, F(1,1218) = 37.39), but NO valence x credibility interaction in absolute terms (F(2,1218) = 0.12)
- Truth-CA model truth-bonus significantly positive (mean = 0.21, t(203) = 3.12)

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
Q(chosen) ← (1 − f_Q) * Q(chosen) + CA(agent, valence) * F (Eq. 1); Q(non − chosen) ← (1 − f_Q) * Q(non − chosen) (Eq. 2) (Materials and Methods, 'Computational models: RL Models', eLife 14:RP106073 v3, p. 21; the discovery study reported in the SI uses the same model family)
```

**Social term (LLM generated):**

```text
CA(agent, valence): a separate credit-assignment parameter per feedback agent credibility and feedback valence, CA_0.5+, CA_0.75+, CA_1+, CA_0.5−, CA_0.75−, CA_1− (Credibility-Valence-CA model, Table 1, Methods p. 21)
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

**Field of study:** Psychiatry / Computational psychiatry

**Method:** online / behavioral

**Population:** healthy adults (M=39.33)

**Sample size:** N = 204 analyzed of 246 recruited on Prolific (M_age 39.33 +/- 12.65, 112 female; 42 excluded for repeating or alternating key presses on >70% of trials). Ethics UCL 6649/004.

**Publication type:** reviewed preprint (elife)

**Preregistered:** Not reported

**Code / repository:** [https://osf.io/preprints/psyarxiv/4zkxw/](https://osf.io/preprints/psyarxiv/4zkxw/)

**Limitations (from the paper):**

- Several factors may limit the external validity of the task, including that participants were explicitly instructed about the credibility of information sources
- in many real-life scenarios, individuals need to learn the credibility of information sources based on their own experience
- in the task, the experimenter fully controlled the credibility of the information source, whereas in real life people can exercise a degree of control over information credibility
- feedback agents served as rudimentary representations of social agents who lied randomly and arbitrarily rather than strategically
- further studies are required to determine whether positivity bias in the task is indeed a form of confirmation bias
- future studies could benefit from designs that better dissociate learning asymmetries from gradual perseveration.

**Future directions (from the paper):**

None recorded.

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

Study ID `aacdf803808aa7093_s2` · [Open this study on the review website](../index.html#paper/vidalperez2025b)
