# Aboody et al. (2023)

**When Naive Pedagogy Breaks Down: Adults Rationally Decide How to Teach, but Misrepresent Learners' Beliefs**

Aboody, R., Velez-Ginorio, J., Santos, L. R., & Jara-Ettinger, J. (2023). When naive pedagogy breaks down: Adults rationally decide how to teach, but misrepresent learners' beliefs. Cognitive Science, 47(3), e13257. https://doi.org/10.1111/cogs.13257

2023 · peer-reviewed journal · [DOI: 10.1111/cogs.13257](https://doi.org/10.1111/cogs.13257)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 1

Tags: online, Healthy adults, Cognitive science

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Research question (LLM generated):** What causes untrained adults to fail in informal pedagogy: whether they fail to select informative examples in a rational way or teach effectively only relative to an inaccurate representation of what naive learners believe is plausible.

**Study focus (LLM generated):** Informal pedagogy / teaching: how knowledgeable adults select examples to teach a naive learner a novel causal rule, and how well naive learners recover that rule from the teacher-selected examples. Experiment 1 tests whether teaching failures arise from poor data selection or from misrepresenting the learner's hypothesis space, using a Bayesian model of rational pedagogical sampling applied to teachers' example sequences.

**Task description:** Knowledgeable participants were shown a novel light-up machine and five lettered blocks (A-E) and told that blocks B and E together activate it, then chose between 3 and 20 unique examples (block placements, each labeled machine-on or machine-off) to teach a naive learner how the machine worked. Ten naive learners per teacher then viewed that teacher's example sequence as images and were tested on their understanding by explaining the rule in writing and judging, for all 31 possible block combinations, whether the machine would activate.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | other (a human teacher); a deliberately selected, ordered sequence of demonstration examples with on/off outcomes |
| Target (learns about) | world; the causal activation rule of a novel machine (blocks B and E jointly required) |
| f, model | Bayesian belief updating (generic) |
| θ, parameters | none free (uniform prior over hypotheses; analysis settings: operator type and hypothesis-space depth 2-6) |
| Y, fit to | Not fitted. The model's INPUT was individual teachers' selected example sequences (choice behavior, n = 20 teachers, duplicates removed). Its OUTPUT (posterior over hypotheses) was compared informally to learners' aggregate quantitative accuracy and explanation categories; no learner-level or teacher-level behavioral data were used as a fitting target. |

## Computational level

**Players:** Single agent per session, asymmetric pedagogical pairing (20 teachers, each paired with 10 naive learners; 200 learners total). No real-time interaction: teachers never met or received feedback from learners, and learners saw only static images of the teacher's examples.

**Agent constellation:** Dyadic-observation

**Topic (LLM generated):** Advice, instruction and communicated information; Mentalizing and social inference; Instruction and teaching; Belief and knowledge inference

**Agent goal:**

- Inference: Learners inferring which activation hypothesis (out of 31 possible block combinations) explains the teacher's labeled examples; teachers inferring what a naive learner will consider plausible (hypothesis space), which the model shows they underestimate.
- Simulation / planning: Teachers selecting and ordering examples by anticipating how a naive learner would update from them, formalized as recursive pedagogical sampling p_T(D|H) proportional to p_L(H|D).
- Rule acquisition: Learners acquiring the causal rule that blocks B and E together activate the machine, tested by written explanation and on/off judgments for all 31 block combinations.

**Partner type:** human (Twenty real MTurk teachers each generated 3-20 examples that were then shown as static images to ten real naive MTurk learners per teacher (200 learners); no live interaction or feedback between them.)

**Setting:** online

**Stimuli:** Images of a novel 'light-up' machine (blicket detector) with a triangle indicator that turns yellow when active, and five lettered blocks (A-E); accompanying text stated whether each shown combination activated the machine. In the pre-registered in-lab replication, a physical cardboard machine (music-playing) and five real painted, lettered blocks were used, with teachers' demonstrations photographed for online learners.

### Main results and effect sizes

- Teachers provided more examples than the minimum required: M = 7.5 examples (SD = 4.39, range 3-20); only 2 of 20 gave the minimum of three
- Teachers were highly confident their examples would teach a naive learner: M = 6.05 (SD = 0.76, range 5-7) on a 7-point scale; 70% believed they had given more examples than necessary (M = 2.8 'extra' examples, SD = 2.8)
- Despite this, only 50% of learners (n = 100) were at or near ceiling on the 31-item quantitative test (n = 88 perfect); the other 50% still answered 70.6% of items correctly, above chance (t(99) = 17.58; no standardized effect size reported)
- Learners' performance was significantly predicted by which teacher they were assigned to (permutation-test p = .03; no effect size reported)
- Qualitative explanations: 52% (n = 104) correct, 21% (n = 42) 'right kind' but wrong rule, 22.5% (n = 45) 'wrong kind' of hypothesis, 4.5% (n = 9) uninformative; inter-rater agreement Cohen's kappa = 0.85
- Model-based analysis of teachers' examples: in the simplest single-operator hypothesis space (depth 2, 25 hypotheses) the model recovered the true B&E rule with >95% posterior mass for 75% of teachers (n = 15), and for the same 75% across all single-operator spaces up to depth 5
- Model performance collapsed as the learner hypothesis space grew: dual-operator depth 3 (95 hypotheses) 55% of teachers (n = 11); depth 4 (300 hypotheses) 25% (n = 5); depths 5 and 6 (852 and 2222 hypotheses) 0%
- Teachers' examples were uniquely informative in simple spaces: the model converged on the true hypothesis fastest given teachers' original ordering, more slowly given the same examples shuffled, and most slowly given 10,000 randomly generated 20-example sequences; in richer hypothesis spaces teachers' data became less informative than randomly generated data
- Direct replication (Supporting Information; 20 teachers, 200 learners): 43% of learners at/near ceiling; model recovered the rule for 65% of teachers at simple spaces, 30% at dual-operator depth 3, 10% at depth 4, 0% at depths 5-6; learner performance predicted by teacher (p = .003)
- Pre-registered in-lab teaching replication (Supporting Information; 20 in-lab teachers, 200 online learners): teachers gave M = 7.45 examples (SD = 3.71); only 26.5% of learners at/near ceiling; model recovered the rule for 60% of teachers at simple spaces, 45% at dual-operator depth 3, 15% at depth 4, 0% at depths 5-6; learner performance predicted by teacher (p = .0096)

**Effect sizes:**

- Cohen's kappa = 0.85 (inter-rater reliability of explanation coding, Experiment 1); Cohen's kappa = 0.79 and 0.788 (direct and in-lab replications). No standardized effect sizes (d, r, eta-squared, R-squared, BF, OR) are reported for the substantive comparisons in Experiment 1: the paper reports raw proportions, means with SDs, one t-statistic (t(99) = 17.58) and permutation-test p-values only (regression p = .03 for the teacher effect on learner performance, without a beta or effect size).

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (a human teacher, another participant who selected the examples) [social] |
| Source content | action/policy (the teacher's deliberately chosen sequence of block placements) paired with non-social outcome (whether the machine activated on each example) [social] |
| Target type | world (the light-up machine / blicket detector) [non-social] |
| Target content | state (world state: the underlying causal activation rule, AND(B, E)) [non-social] |

## Algorithmic level

**Winning model:** Bayesian pedagogical sampling model (recursive teacher-learner): p_teacher(D|H) proportional to p_learner(H|D) and p_learner(H|D) proportional to p_teacher(D|H); uniform prior over hypotheses; no free parameters. Analysis settings varied: operator type (single-operator AND/OR vs dual-operator compositional) and hypothesis-space depth (2-6). Best account of the data: teachers' examples are near-optimal under a shallow single-operator hypothesis space (75% of teachers recovered) but under-informative under compositional dual-operator spaces (0% at depth 5-6).

**Family:** Bayesian belief updating (generic)

**Family, as the paper names it (from the paper):** Bayesian belief updating (recursive pedagogical sampling model, after Shafto & Goodman 2008 and Shafto, Goodman & Griffiths 2014); hypothesis spaces defined as logical expressions over primitives combined by AND/OR, with expression length as a complexity proxy

**Class:** rational data selection and inverse inference about the data-generating agent (the learner infers the hypothesis by reasoning about why a cooperative teacher chose these examples); used here as a normative benchmark for the informativeness of human-generated teaching data

**MB / MF / Bayesian:** Bayesian

**Learning algorithm class (LLM generated):** Bayesian or probabilistic inference

**Parameters** ([S] marks a social parameter):

- No free parameters were estimated. The model uses a uniform prior over all hypotheses in a given space (footnote 3 states a simplicity prior was deliberately not used). The two quantities varied are analysis settings chosen by the experimenters, not fitted parameters: operator type (single-operator vs dual-operator/compositional) and depth (maximum number of primitives combinable in one hypothesis; 2 to 6). No softmax, temperature, rationality/alpha exponent, or learning-rate parameter is reported anywhere in the main text or the Supporting Information. Duplicate teacher examples were removed before the data were passed to the model (footnote 4).

**Update rule (LLM generated):**

```text
p_teacher(D|H) ∝ p_learner(H|D) (1); p_learner(H|D) ∝ p_teacher(D|H) (2) (Section 2, 'Computational framework', pp. 4-5); uniform prior over hypotheses
```

**Social term (LLM generated):**

```text
p_learner(H|D) ∝ p_teacher(D|H) (Eq. 2): the learner's posterior over hypotheses given the teacher's data is computed under the assumption that the data were selected pedagogically by a knowledgeable teacher (Eq. 1)
```

**Social parameter(s):** None in the fitted sense. The closest analogue to a social parameter is the assumed learner hypothesis space (operator type and depth), which stands in for the teacher's representation of what a naive learner finds plausible; it was manipulated systematically across the analysis rather than estimated from any participant's data. The pedagogical sampling assumption itself (Eqs 1-2) is the model's social component: the learner's posterior is computed under the assumption that data were chosen helpfully by a knowledgeable agent.

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| Pedagogical sampling model, single-operator hypothesis space, depth 2 (25 hypotheses) | Bayesian belief updating (pedagogical sampling) | 0 | proportion of teachers for whom the model placed >95% (and, as a robustness check, >50%) posterior mass on the true hypothesis; no BIC/AIC/LOOIC/BMS reported |
| Pedagogical sampling model, single-operator hypothesis spaces, depths 3-5 | Bayesian belief updating (pedagogical sampling) | 0 | same posterior-mass criterion |
| Pedagogical sampling model, dual-operator (compositional) hypothesis spaces, depths 3, 4, 5, 6 (95, 300, 852, 2222 hypotheses) | Bayesian belief updating (pedagogical sampling) | 0 | same posterior-mass criterion |
| Baseline: teachers' own examples in shuffled order (all permutations if <=7 examples, else 10,000 sampled permutations) | same model, permuted input | 0 | speed of posterior convergence on the true hypothesis |
| Baseline: 10,000 randomly generated 20-example sequences | same model, random input | 0 | speed of posterior convergence on the true hypothesis |

**Comparison metric:** No formal model comparison metric (no BIC, AIC, LOOIC, BMS exceedance probability, cross-validation or LRT). Model variants were compared by the descriptive criterion of the proportion of teachers for whom the model placed more than 95% posterior probability mass on the true hypothesis (robustness-checked at a 50% threshold), and by how quickly posterior mass on the true hypothesis accumulated relative to shuffled and randomly generated example sequences.

**Fitting method:** params-calculated-independently / no fitting. The model was run forward (simulate-and-compare) on each individual teacher's example sequence with no free parameters and a uniform prior; its output was compared descriptively to learners' aggregate accuracy. Nothing was fitted to any participant's behavior at either the group or the individual level, so no MLE or Bayesian parameter estimation was performed.

**Fitted data:** Not fitted. The model's INPUT was individual teachers' selected example sequences (choice behavior, n = 20 teachers, duplicates removed). Its OUTPUT (posterior over hypotheses) was compared informally to learners' aggregate quantitative accuracy and explanation categories; no learner-level or teacher-level behavioral data were used as a fitting target.

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | Partial |
| 3. Simulate, simulate, simulate | Yes |
| 4. Fit the parameters | No |
| 5. Check parameter recovery | No |
| 6. Check model recovery | No |
| 7. Fit real data and compare models | No |
| 8. Validate the winning model | Partial |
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

**Field of study:** Cognitive science

**Method:** behavioural (online, Amazon Mechanical Turk); pre-registered in-lab replication of the teaching condition used in-person testing with a physical apparatus

**Population:** Healthy adults, general population (Amazon Mechanical Turk workers; in-lab replication recruited from the university campus community). Explicitly not trained teachers or educators. (Teachers mean 35.4, range 21-70; learners mean 34.4, range 19-68 (replications: 21-68 and 19-73; in-lab teacher ages not recorded))

**Sample size:** N=220 (20 teachers, mean age 35.4, range 21-70; 200 learners, mean age 34.4, range 19-68; 10 learners per teacher), recruited from Amazon Mechanical Turk; 5 additional participants recruited but excluded (teacher n=3, learner n=2). Two replications reported in the Supporting Information: direct replication N=220 (20 teachers, mean age 32, range 21-52; 200 learners, mean age 34.9, range 21-68; 21 additional excluded) and a pre-registered in-lab teaching replication N=220 (20 in-lab teachers, ages not recorded, 9 additional excluded; 200 online learners, mean age 35.4, range 19-73).

**Publication type:** peer-reviewed journal

**Preregistered:** Partial - the in-lab teaching replication of Experiment 1 was pre-registered (OSF: https://osf.io/pg9zy). Experiment 1 itself and its direct replication are not reported as pre-registered.

**Code / repository:** not reported

**Limitations (from the paper):**

- The study explored informal pedagogy using blicket detectors, which isolate causal reasoning by making the underlying mechanism unknown, so the authors do not know how the findings would change when people teach about a system with a non-opaque mechanism, and learners may have had a surprisingly broad hypothesis space because they lacked mechanistic information to constrain it
- the task focused on a single learning rule relying on the logical operator AND, so the authors do not know to what extent pedagogical success might change under different activation rules
- the work required formalizing the relative complexity of different hypothesis spaces using expression length as a proxy for complexity, but complexity depends on the system's compositional primitives (the authors note that including an 'any' operator would reverse some complexity orderings), which they describe as a fundamental problem in cognitive science
- the work did not study how the processes behind people's failures to teach might appear in other domains, and it is unclear to what extent shared computations underlie discovering a rule firsthand versus communicating a rule to others
- the computational model was designed to capture pedagogical interactions at a computational level of analysis and so used static, pre-determined hypothesis spaces, whereas learners are likely to actively generate hypotheses in response to the data they receive, and how learners actively build their hypothesis spaces is beyond the scope of this work
- hypothesis space complexity was manipulated by increasing the number and kind of hypotheses rather than the degree of plausibility placed upon them, and future work should implement models where the prior distribution over hypotheses is manipulated
- the authors also note it was difficult to instead align teachers' beliefs to learners' because each teacher's data had to be evaluated against multiple learners and learners likely did not enter the task with a pre-specified hypothesis space
- the paper is not aimed at assessing the capacities of trained teachers and educators.

**Future directions (from the paper):**

None recorded.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: none; context: social |
| Algorithmic | structural; source |
| Neural | no imaging |

## Fields flagged low or medium confidence

- model_params: MEDIUM - the paper gives Eqs 1-2 only as proportionalities and never states the explicit likelihood function, the normalization, or how sequential examples are combined; the absence of any softmax or rationality exponent is inferred from the fact that none is mentioned anywhere in main text or Supporting Information (code is on OSF, which was not consulted). how_model_fit: HIGH that no fitting occurred, MEDIUM on the exact label, since 'simulate-and-compare' and 'params-calculated-independently' both partly apply and neither is exact. wc_rule3: MEDIUM - extensive simulation is reported (10,000 random sequences, permutation baselines) but no fitting ever follows, so the rule's premise does not apply cleanly. wc_rule8: MEDIUM - Experiment 3 is a successful empirical test of the model's prediction rather than a posterior predictive check on Experiment 1 data. effect_size: HIGH that no standardized effect sizes are reported for the main comparisons; only Cohen's kappa for coding reliability. eligibility_flag: MEDIUM - whether sequential example-by-example belief updating with a single post-test counts as 'learning over time' is a judgment call, stated openly rather than resolved. players / n_players: HIGH.

---

Study ID `62dea763b3eaf1e66_s1` · [Open this study on the review website](../index.html#paper/aboody2023a)
