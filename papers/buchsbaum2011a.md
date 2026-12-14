# Buchsbaum et al. (2011), Study 1 of 2

**Children's imitation of causal action sequences is influenced by statistical and pedagogical evidence**

Buchsbaum, D., Gopnik, A., Griffiths, T. L., & Shafto, P. (2011). Children's imitation of causal action sequences is influenced by statistical and pedagogical evidence. Cognition, 120(3), 331-340. https://doi.org/10.1016/j.cognition.2010.12.001

2011 · peer-reviewed journal · [DOI: 10.1016/j.cognition.2010.12.001](https://doi.org/10.1016/j.cognition.2010.12.001)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 1

Studies in this paper: Study 1 · [Study 2](buchsbaum2011b.md)

Tags: behavioral, Children, Developmental psychology

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Research question (LLM generated):** Whether preschoolers use statistical evidence from repeated demonstrations by a naive adult to selectively imitate the causally effective subsequence of a longer action sequence, as predicted by a Bayesian model of causal inference from action sequences.

**Study focus (LLM generated):** Emulation/imitation learning: whether preschoolers use statistical evidence accumulated across repeated demonstrations by a naive adult to decide which portion of a three-action sequence to imitate in order to reproduce a causal outcome (selective imitation vs. overimitation)

**Task description:** Preschoolers watched an adult who declared she did not know how the toy worked perform five different three-action sequences on a novel toy, each either followed or not followed by music, with the pattern of action-outcome contingencies varying across three between-subjects conditions ('ABC', 'BC', 'C'). The child was then handed the toy and invited to make it play music, and the first sequence of actions they produced was coded as a triplet, double, single, or other.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | other; naive adult demonstrator's repeated three-action sequences paired with toy outcome (music / no music) |
| Target (learns about) | world; which action sequence or subsequence causes the toy to play music |
| f, model | Bayesian belief updating (generic) |
| θ, parameters | p (prior probability that a candidate sequence is causal), β (weight on sequence length in the prior) |
| Y, fit to | choice behavior (aggregate proportion of children producing each sequence type - triplet / double / single / other - in each condition; one response per child) |

## Computational level

**Players:** Single agent (child), dyadic (one adult experimenter-demonstrator, described as naive about the toy)

**Agent constellation:** Dyadic-observation

**Topic (LLM generated):** Learning strategies, modalities and selection; Advice, instruction and communicated information; Imitation; Emulation; Observational learning; Instruction and teaching

**Agent goal:**

- Inference: Inferring which action sequences or terminal subsequences (e.g. ABC, BC or C alone) cause the toy to play music from five demonstrated sequence-outcome pairs, formalized as Bayesian inference over deterministic-OR causal hypotheses with prior parameters p and b.
- Action / policy: Choosing which sequence of actions to produce on the toy (triplet, double, single or other), modeled as probability matching over the posterior, p(a|d).
- Rule acquisition: Acquiring the causal rule of the novel toy (which action sequence is necessary and sufficient for the effect) from contingency patterns that differed across the ABC, BC and C conditions.

**Partner type:** human (A live adult experimenter who demonstrated action sequences on the toy while stating she did not know how it worked; the toy's music was in fact triggered by remote activation.)

**Setting:** lab

**Stimuli:** Two novel toys (a blue ball with rubbery protuberances; a stuffed toy with rings and tabs), six possible manual actions per toy (e.g. knock, stretch, roll, squish, pull, shake, flip), musical outcome covertly triggered by remote control

### Main results and effect sizes

- Sequence types produced differed across the three conditions (two-sided Fisher's exact test, p < 0.001); counts were 'ABC' condition 20 triplets / 1 double / 2 singles / 4 other, 'BC' condition 10 / 7 / 0 / 10, 'C' condition 8 / 0 / 8 / 11 (n = 27 per condition)
- Number of children producing triplets vs. doubles varied by condition (p < 0.01) and differed between the 'ABC' and 'BC' conditions specifically (p < 0.05): children imitated the full triplet more in 'ABC' and the BC subsequence more in 'BC', even though BC had never been demonstrated in isolation
- 'BC' and 'C' conditions differed in overall sequence types (p < 0.001) and in the number of doubles vs. singles (p < 0.001), with C alone produced only in the 'C' condition (8 children)
- Trend toward more 'Other' (exploratory/novel) sequences in the 'BC' and 'C' conditions than the 'ABC' condition (p = 0.10), becoming significant (p < 0.05) when the two children who imitated unsuccessful triplets were excluded
- No difference in sequence types between the two toys (p = 0.40, n.s.) and no difference by median age split at 56 months (n.s.)
- Bayesian ideal observer model fit the aggregate condition-by-response-type data with best-fitting prior parameters p = 0.1 and beta = 1.4 (SSE = 0.115; chi-square distance = 0.068; Pearson r = 0.93)

**Effect sizes:**

- Model fit to aggregate behavioral data: Pearson r = 0.93; SSE = 0.115; chi-square distance = 0.068. Fitted parameters p = 0.1, beta = 1.4. NOTE: the paper reports no effect sizes for any of the behavioral comparisons - all group contrasts are reported as two-sided Fisher's exact test p-values with raw cell counts only.

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (naive adult demonstrator) [social] |
| Source content | action/policy (social; the adult's demonstrated three-action sequences) AND outcome (non-social; whether the toy played music) - marked **joint** because the evidence is the pairing of the demonstrator's actions with a world outcome [**joint**] |
| Target type | world (the causal structure of the novel toy) [non-social] |
| Target content | action/policy (which action sequence or subsequence is causally sufficient to make the toy play music) [non-social] |

## Algorithmic level

**Winning model:** Bayesian ideal observer over causal-sequence hypotheses: p(h|d) proportional to p(d|h)p(h), deterministic-OR likelihood (p(d|h) = 1 if the observation is consistent with h, else 0); structured prior p(h) proportional to product over a in h of p_a times product over a' not in h of (1 - p_a), with p_a = 1 / (1 + ((1-p)/p) exp(-beta(|a| - 2))); action choice by posterior probability matching p(a|d) = sum over h of p(a|h)p(h|d), with p(a|h) = 1/|h|. Fitted values p = 0.1, beta = 1.4.

**Family:** Bayesian belief updating (generic)

**Family, as the paper names it (from the paper):** Bayesian belief updating (deterministic-OR causal graphical model with a parameterized structured prior over hypothesis sets)

**Class:** causal structure inference from observed action-outcome contingencies, with probability matching over the posterior to select actions

**MB / MF / Bayesian:** Bayesian

**Learning algorithm class (LLM generated):** Bayesian or probabilistic inference

**Parameters** ([S] marks a social parameter):

- p = 0.1 (prior probability that any given candidate sequence is causal; indexes the learner's expectation about how many ways there are to generate the effect, i.e. a simplicity/Ockham's razor bias); beta = 1.4 [S] (weight on sequence length |a| in the prior; the degree to which the learner believes the adult demonstrator, as a rational actor, does not perform extraneous actions, so that longer subsequences of the demonstration are more likely to be causal). Both values are group-level best-fitting point estimates from a grid search; no individual-level parameter estimates, uncertainty intervals, or standard errors are reported.

**Update rule (LLM generated):**

$$
p(h|d) \propto  p(d|h)p(h)
$$

**Social term (LLM generated):**

$$
p_a = 1 / (1 + ((1-p)/p) exp(-\beta (|a| - 2)))
$$

**Social parameter(s):** beta [S] - the prior weight on sequence length, interpreted by the authors as the child's belief that adults are rational actors who do not perform extraneous actions; it is the only parameter that encodes an assumption about the demonstrator rather than about causal structure per se. Fitted beta = 1.4, i.e. a relatively strong assumption that the demonstrator's longer sequences are causally relevant.

### Model comparison

- [{"name": "Bayesian ideal observer with parameterized prior (p, beta), naive/random-sampling likelihood", "family": "Bayesian belief updating (deterministic-OR)", "n_params": 2, "metric": "grid search minimizing SSE and chi-square distance over p in [0,1] and beta in [0,2]
- fit reported as Pearson r"}] NOTE: only this one model form was fit to the data. A uniform-prior version (p = 0.5, beta = 0) is presented in Section 2.2 as an illustrative worked example (Table 2) rather than as a competing model fit to and compared against the children's data, so this is a single-model paper for scoring purposes.

**Comparison metric:** No formal model comparison metric (no BIC/AIC/LOOIC/BMS). Parameter fit assessed by grid search minimizing sum of squared error (SSE = 0.115) and chi-square distance (0.068); correspondence between model predictions and data summarized as Pearson r = 0.93.

**Fitting method:** group-level-fit (grid search over p in [0,1] and beta in [0,2] against aggregate proportions of sequence types per condition; solving analytically for best-fitting parameters was described as intractable)

**Fitted data:** choice behavior (aggregate proportion of children producing each sequence type - triplet / double / single / other - in each condition; one response per child)

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | No |
| 3. Simulate, simulate, simulate | Yes |
| 4. Fit the parameters | Partial |
| 5. Check parameter recovery | No |
| 6. Check model recovery | No |
| 7. Fit real data and compare models | No |
| 8. Validate the winning model | Partial |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | No |

## Implementation level

**fMRI model type:** none

**Analysis type:** N/A

**Contrasts:**

- N/A (no neuroimaging
- behavioral study only)

**Key regions:** N/A (no neuroimaging; behavioral study only)

### Peak coordinates (MNI)

N/A (no neuroimaging)

## Study methodology, limitations and future directions

**Field of study:** Developmental psychology

**Method:** behavioural

**Population:** typically developing preschool children (community sample from preschools and a science museum) (41-70 months (M = 54 months); 46% female)

**Sample size:** N = 81 children (M = 54 months, range 41-70 months, 46% female), 27 per condition across three between-subjects conditions ('ABC', 'BC', 'C'); recruited from local preschools and a science museum. An additional 18 children were excluded (demonstration error 4, equipment failure 3, lack of English 1, unavailable birthdate 1, did not try toy 6, extreme distraction 2, never performed trial termination action 1).

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Code / repository:** not reported

**Limitations (from the paper):**

- "we had only one response per child in this study so that we do not know for sure whether this probability matching behavior applies to individual children or only to children as a group"
- the authors note that a related possibility, that seeing a repeated sequence of actions with no obvious physical causal outcome may lead children to suspect the actions are intended to have a social or psychological rather than physical effect, "we have not yet investigated empirically"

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

- citation - journal issue number (120(3)) not printed in the extracted text, inferred from the volume/page range; MEDIUM. model_mb_mf - coded 'Bayesian' because the model is not an RL model and no MB/MF distinction applies; HIGH that no RL formulation exists, MEDIUM on the label choice. how_model_fit - the paper says grid search minimizing SSE and chi-square distance on aggregate data but does not use the phrase 'group-level fit'; MEDIUM. social_param - the identification of beta as the social parameter is our interpretation of the authors' 'rational actor' gloss, not a label the paper itself applies; MEDIUM. wc_rule3 - scored Yes because the model was simulated to generate condition-wise predictions (Tables 2-3, Fig. 1) and used to design the evidence patterns before data collection, but no synthetic-dataset simulation in the Wilson & Collins sense is reported; MEDIUM. wc_rule4 - Partial because parameters were fitted by grid search minimizing SSE/chi-square distance rather than by MLE or Bayesian estimation; MEDIUM. wc_rule8 - Partial because the reported r = 0.93 is the fit to the same data the parameters were fitted to, though the authors state the fit was robust across a range of parameters; MEDIUM. eligibility_flag - borderline learning-vs-inference judgment; MEDIUM. n_players - counted as 2 (child plus demonstrator); the paper does not state whether a parent or experimenter was otherwise present; MEDIUM.

---

Study ID `402ca8256aad23506_s1` · [Open this study on the review website](../index.html#paper/buchsbaum2011a)
