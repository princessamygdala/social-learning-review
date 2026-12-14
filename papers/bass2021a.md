# Bass (2021)

**Recursive, rich, and rational: Characterizing learners' inferences in pedagogical learning throughout development**

Bass, I. M. (2021). *Recursive, rich, and rational: Characterizing learners' inferences in pedagogical learning throughout development* [Doctoral dissertation, Rutgers, The State University of New Jersey]. ProQuest Dissertations & Theses Global (28414185).

2021 · thesis

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 4

Tags: online, Healthy adults, Psychology

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** The identical demonstration led to very different conclusions about how much the object could do, depending on whether the teacher was expected to instruct directly or to let learners discover things themselves. Learners reason about a teacher's communicative intent and treat what was not shown as informative, so what is learned depends on the pedagogical frame as much as on the evidence.

**Research question (LLM generated):** Whether expectations about a teacher's style change what a learner infers from one and the same demonstration.

**Study focus (LLM generated):** Pedagogical learning: how expectations about an informant's teaching style shape the AMOUNT inference - how many total functions a novel toy is thought to have

**Task description:** Adults were familiarized with a pop-up toy, then watched three videos of adult teachers instructing child actors in Direct Instruction, Guided Play or Free Play style; the third teacher's style defined the condition. Told this teacher had a new toy and had shown them one thing it could do, participants typed how many functions they thought the new toy had. A separate priors condition saw no videos and simply reported how many functions a typical children's toy has.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Other (teacher/informant); pedagogical demonstrations on a toy |
| Target (learns about) | World (toy/object); number of functions, importance of demonstrated function |
| f, model | Bayesian belief updating (generic) |
| θ, parameters | a_FreePlay, b_FreePlay, a_GuidedPlay, b_GuidedPlay, a_DirectInstruction, b_DirectInstruction (Beta likelihoods), λ (Poisson prior) |
| θ, social parameter | α |
| Y, fit to | choice behavior (number estimates, importance ratings)<br><br>\# |

## Computational level

**Players:** Single agent (participant as learner), single informant (test teacher)

**Agent constellation:** Dyadic-observation (Participant (as learner) watches a video of / receives a demonstration from a single teacher (one teaching style per trial) with no reciprocal exchange back to the teacher.)

**Topic (LLM generated):** Advice, instruction and communicated information; Instruction and teaching; Social cue integration

**Agent goal:**

- Inference: Inferring how many total functions a novel toy has, given a single demonstration and the informant's expected teaching style (Free Play M = 5.72, Guided Play M = 4.2, Direct Instruction M = 1.92).

**Partner type:** human (Adult actors filmed teaching child actors (aged 4-6) about the toy; the test teacher's demonstration to the participant was imagined, not delivered.)

**Setting:** online

**Stimuli:** Pop-up toy (familiarization), video demonstrations of three teaching styles, novel toy with hidden functions (Exp 2); Likert scale (Exp 1b)

### Main results and effect sizes

- Main Results:
- Expected teaching style affected the inferred number of functions: F(2,147) = 41.3, eta-squared = 0.36
- All three conditions differed (Tukey): Free Play M = 5.72 (SD 3.17) > Guided Play M = 4.20 (SD 1.03) > Direct Instruction M = 1.92 (SD 1.48)
- Significant linear trend across teaching-style conditions
- Beta fits to proportion of functions shown: Free Play alpha = 1.02, beta = 2.31; Guided Play alpha = 2.06, beta = 4.79; Direct Instruction alpha = 1.36, beta = 0.525
- Priors condition: Poisson MLE lambda = 3.2
- Model posteriors correlated with response distributions in all three conditions, all r(18) >= .44

**Effect sizes:**

- Expected teaching style affected the inferred number of functions: F(2,147) = 41.3, eta-squared = 0.36
- All three conditions differed (Tukey): Free Play M = 5.72 (SD 3.17) > Guided Play M = 4.20 (SD 1.03) > Direct Instruction M = 1.92 (SD 1.48)
- Significant linear trend across teaching-style conditions
- Beta fits to proportion of functions shown: Free Play alpha = 1.02, beta = 2.31; Guided Play alpha = 2.06, beta = 4.79; Direct Instruction alpha = 1.36, beta = 0.525
- Priors condition: Poisson MLE lambda = 3.2
- Model posteriors correlated with response distributions in all three conditions, all r(18) >= .44

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (teacher/informant) [social] |
| Source content | action/policy (pedagogical demonstration of toy function) [social] |
| Target type | world (toy/object properties) [non-social] |
| Target content | state (number of functions; importance of demonstrated function) [non-social] |

## Algorithmic level

**Winning model:** Bayesian inference over the number of functions: condition-specific Beta likelihoods on the proportion of functions demonstrated (MLEs - Free Play alpha=1.02, beta=2.31; Guided Play alpha=2.06, beta=4.79; Direct Instruction alpha=1.36, beta=0.525) combined with a Poisson prior over total functions fitted to the priors condition (lambda=3.2); predicted posteriors correlated with observed response frequencies in all three conditions (all r(18) >= .44, p <= .05). Importance operationalized as surprise, the mean squared error between prior and updated likelihood (Free Play .073 > Guided Play .062 > Direct Instruction .053), matching the ordering in Exp 1b.

**Family:** Bayesian belief updating (generic)

**Family, as the paper names it (from the paper):** Bayesian belief updating

**Class:** Belief updating

**MB / MF / Bayesian:** Bayesian

**Learning algorithm class (LLM generated):** Bayesian or probabilistic inference

**Parameters** ([S] marks a social parameter):

- α (Beta distribution): shape parameter for teaching proportion; Direct Instruction: α=1.36; Guided Play: α=2.06; Free Play: α=1.02 [S]
- β (Beta distribution): shape parameter; Direct Instruction: β=0.525; Guided Play: β=4.79; Free Play: β=2.31 [S]
- λ (Poisson prior): prior on number of toy functions = 3.2

**Update rule (LLM generated):**

$$
p(h|d) = p(d|h) p(h) / p(d)
$$

**Social term (LLM generated):**

```text
No equation: the social variable is the informant's teaching style, encoded as the condition-specific Beta(a, b) likelihood over the proportion of functions demonstrated (Free Play a = 1.02, b = 2.31; Guided Play a = 2.06, b = 4.79; Direct Instruction a = 1.36, b = 0.525) (Chapter 3, p. 79)
```

**Social parameter(s):** α, β of Beta distribution — encode expectation about proportion of functions a teacher with a given teaching style will demonstrate [S]

**Social parameter, fitted value:** α = 1.36

### Model comparison

- [{"name": "Beta-Poisson Bayesian model", "family": "Bayesian belief updating", "n_params": 2, "metric": "correlation (r)"}]
- Only one model tested

**Comparison metric:** Pearson correlation (r) between model posteriors and behavioral responses

**Fitting method:** group-level-fit (MLE of Beta distribution parameters from behavioral data; Poisson fitted to prior condition)

**Fitted data:** choice behavior (number estimates, importance ratings)

\#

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
| 8. Validate the winning model | Partial |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | Partial |

## Study methodology, limitations and future directions

**Field of study:** Psychology

**Method:** behavioral / online (Exps 1a, 1b on mTurk); behavioral / in-person (Exp 2)

**Population:** mixed

**Sample size:** N = 200 analyzed (M_age 34.4, SD 10.5, range 19-76; 88 female), Amazon Mechanical Turk: 50 in each of three experimental conditions plus 50 in a shorter priors condition. 77 further participants dropped for failing attention checks (74) or repeat participation (3). NOTE: the ANOVA uses only the 150 experimental participants; the 50 priors participants feed the model only.

**Publication type:** thesis

**Preregistered:** Partial — Experiment 2 pre-registered (AsPredicted); Experiments 1a, 1b not pre-registered

**Code / repository:** not reported

**Limitations (from the paper):**

- Authors' own: Children's exploratory play not predicted by experimental condition
- age and SES were stronger predictors
- high attrition in children's experiment due to memory check failures
- videos may not have been sufficient to solidify teaching style expectations in children
- participants may have attributed differences to learners rather than teaching styles
- adult behavioral data modeled but predictions tested in children
- ongoing replication with child sample

**Future directions (from the paper):**

None recorded.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: none; context: partly |
| Algorithmic | parametric; source |
| Neural | no imaging |

## Fields flagged low or medium confidence

- eligibility_flag: MEDIUM — all three studies are borderline for "learning over time" criterion; these are one-shot pedagogical inference tasks with normative Bayesian models, not iterative learning with process models
- winning_model (Study 3): LOW — model is qualitative only, no formula or fitted parameters
- model_comparison_metric: LOW — no model comparison conducted in any study (only 1 model tested per chapter)
- effect_size (Study 2 children): HIGH confidence that result was null

---

Study ID `affdf48c264a99879_s2` · [Open this study on the review website](../index.html#paper/bass2021a)
