# Buchsbaum et al. (2011), Study 2 of 2

**Children's imitation of causal action sequences is influenced by statistical and pedagogical evidence**

Buchsbaum, D., Gopnik, A., Griffiths, T. L., & Shafto, P. (2011). Children's imitation of causal action sequences is influenced by statistical and pedagogical evidence. Cognition, 120(3), 331-340. https://doi.org/10.1016/j.cognition.2010.12.001

2011 · peer-reviewed journal · [DOI: 10.1016/j.cognition.2010.12.001](https://doi.org/10.1016/j.cognition.2010.12.001)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 1

Studies in this paper: [Study 1](buchsbaum2011a.md) · Study 2

Tags: behavioral, Children, Developmental psychology

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Research question (LLM generated):** Whether preschoolers draw different causal inferences and imitate more of the demonstrated sequence ('overimitate') when identical statistical evidence is demonstrated by a knowledgeable teacher rather than a naive demonstrator, as predicted by the pedagogical extension of the Bayesian model.

**Study focus (LLM generated):** Pedagogical inference in imitation: whether preschoolers draw different causal conclusions from identical statistical evidence when it is demonstrated by a knowledgeable teacher who says she is showing them how the toy works, rather than by a naive demonstrator, and whether this produces more 'overimitation' of the full action sequence

**Task description:** Preschoolers watched an adult who stated that the toy was hers, that she knew it played music, and that she would show them how it works, perform the same five three-action sequences and outcomes used in the 'BC' condition of Experiment 1, marking each outcome as expected ('See? It played music' / 'See? No music'). The child was then handed the toy and invited to make it play music, and the first sequence produced was coded as triplet, double, single, or other and compared with the naive 'BC' condition of Experiment 1.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | other; knowledgeable teacher's deliberately sampled three-action sequences, her stated knowledge/pedagogical intent, and the toy outcome |
| Target (learns about) | world; which action sequence or subsequence causes the toy to play music |
| f, model | Bayesian belief updating (generic) |
| θ, parameters | none fitted (p = 0.1 and β = 1.4 carried over from Experiment 1) |
| Y, fit to | choice behavior (aggregate proportion of children producing each sequence type in the pedagogical condition; one response per child) |

## Computational level

**Players:** Single agent (child), dyadic (one adult experimenter-demonstrator, framed as a knowledgeable teacher)

**Agent constellation:** Dyadic-observation

**Topic (LLM generated):** Advice, instruction and communicated information; Learning strategies, modalities and selection; Mentalizing and social inference; Instruction and teaching; Imitation; Belief and knowledge inference

**Agent goal:**

- Inference: Inferring which action sequences cause the toy to play music while also inferring that a knowledgeable teacher chose the demonstrated three-action sequences purposefully to be informative (pedagogical sampling, p(a|h)).
- Action / policy: Choosing which sequence of actions to produce on the toy (triplet, double, single or other) after the pedagogical demonstration.
- Rule acquisition: Acquiring the causal rule of the toy from the BC pattern of evidence (three effective sequences sharing subsequence BC, two ineffective), now under a pedagogical stance.

**Partner type:** human (A live adult experimenter framed as a knowledgeable teacher ('This is my toy, and it plays music. I'm going to show you how it works'), marking each outcome as expected; the toy's music was triggered by remote activation.)

**Setting:** lab

**Stimuli:** The same two novel toys and six actions per toy as Experiment 1 (blue ball with rubbery protuberances; stuffed toy with rings and tabs), musical outcome covertly triggered by remote control, plus explicit pedagogical framing in the experimenter's speech

### Main results and effect sizes

- Children in the pedagogical 'BC' condition and the naive 'BC' condition of Experiment 1 differed in the types of sequences they produced (two-sided Fisher's exact test, p < 0.05); counts were naive 'BC' 10 triplets / 7 doubles / 0 singles / 10 other (n = 27) vs. pedagogical 'BC' 14 / 0 / 0 / 13 (n = 27)
- The number of doubles vs. triplets differed significantly between the two conditions (p < 0.01): no child in the pedagogical condition produced the BC double, whereas 7 did in the naive condition, i.e. pedagogy shifted children toward reproducing the full three-action sequence ('overimitation')
- No difference in sequence types between the two toys (p = 0.70, n.s.) and no difference by median age split at 52 months (p = 0.45, n.s.)
- The pedagogical-sampling extension of the model matched the data with Pearson r = 0.99, using the same parameter values (p = 0.1, beta = 1.4) fitted to Experiment 1, which the authors treat as a generalization test and as evidence that the model is not overfitting

**Effect sizes:**

- Model fit to aggregate behavioral data: Pearson r = 0.99, achieved with the parameters fitted in Experiment 1 (p = 0.1, beta = 1.4) rather than newly fitted values. NOTE: the paper reports no effect sizes for the behavioral comparisons - the pedagogical vs. naive contrasts are reported as two-sided Fisher's exact test p-values with raw cell counts only.

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (knowledgeable adult teacher) [social] |
| Source content | action/policy (social; the teacher's demonstrated three-action sequences, treated as informatively sampled rather than random) AND state (social; the demonstrator's mental state, i.e. her knowledge of the toy and her pedagogical intent) AND outcome (non-social; whether the toy played music) - marked **joint** because the inference requires combining the demonstrator's sampling intent with the action-outcome contingencies [**joint**] |
| Target type | world (the causal structure of the novel toy) [non-social] |
| Target content | action/policy (which action sequence or subsequence is causally sufficient to make the toy play music) [non-social] |

## Algorithmic level

**Winning model:** Pedagogical-sampling Bayesian model: p(h|a, e) proportional to p(e|h, a) p_t(a|h) p(h), where the teacher's action-choice term p_t(a|h) is proportional to the learner's posterior p_l(h|a, e) (recursive teacher-learner formulation after Shafto & Goodman, 2008), with the same deterministic-OR likelihood and the same length/simplicity prior as Experiment 1 (p = 0.1, beta = 1.4, carried over rather than refit).

**Family:** Bayesian belief updating (generic)

**Family, as the paper names it (from the paper):** Bayesian belief updating with pedagogical (informative) sampling; recursive teacher-learner formulation over the deterministic-OR causal model

**Class:** causal structure inference combined with inference over the informant's sampling intent (inverse inference about why these data were chosen), with probability matching over the posterior to select actions

**MB / MF / Bayesian:** Bayesian

**Learning algorithm class (LLM generated):** Bayesian or probabilistic inference

**Parameters** ([S] marks a social parameter):

- p = 0.1 (prior probability that a candidate sequence is causal; simplicity bias over the number of ways to generate the effect); beta = 1.4 [S] (prior weight on sequence length, interpreted as the belief that a rational adult does not perform extraneous actions). Both were fixed at the values fitted in Experiment 1 and were not refit here. The pedagogical sampling term p_t(a|h) proportional to p_l(h|a, e) adds no free parameter; it is a structural change to the likelihood. No individual-level estimates or uncertainty are reported.

**Update rule (LLM generated):**

$$
p(h|a,e) \propto  p(e|h,a) p(a|h) p(h)
$$

**Social term (LLM generated):**

$$
p_t(a|h) \propto  p_l(h|a,e)
$$

**Social parameter(s):** The pedagogical sampling term p_t(a|h) proportional to p_l(h|a, e) [S] is the key social component: it encodes the assumption that a knowledgeable teacher selects demonstrations to make the learner infer the correct hypothesis, and is what shifts the model's prediction from doubles toward triplets. It is a structural term with no free parameter. beta = 1.4 [S] remains the free parameter carrying the 'rational actor' assumption about the demonstrator.

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| Pedagogical-sampling model (teacher chooses actions to make the learner infer the correct hypothesis) | Bayesian belief updating with recursive pedagogical sampling | 2 | Pearson r = 0.99; parameters p = 0.1 and beta = 1.4 fixed from Experiment 1, not refit |
| Naive / random-sampling model (Experiment 1 model applied to the same evidence) | Bayesian belief updating (deterministic-OR) | 2 | predictions plotted alongside the pedagogical model in Fig. 3; no fit statistic reported for this model against the Experiment 2 data |

**Comparison metric:** No formal model comparison metric (no BIC/AIC/LOOIC/BMS and no fit statistic for the naive-sampling variant on these data). Correspondence between the pedagogical model's predictions and the data is summarized as Pearson r = 0.99; the naive vs. pedagogical predictions are contrasted only visually in Fig. 3.

**Fitting method:** params-calculated-independently (p = 0.1 and beta = 1.4 were carried over unchanged from the Experiment 1 grid-search fit, so Experiment 2 is a generalization test rather than a new fit)

**Fitted data:** choice behavior (aggregate proportion of children producing each sequence type in the pedagogical condition; one response per child)

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | Partial |
| 3. Simulate, simulate, simulate | Yes |
| 4. Fit the parameters | Partial |
| 5. Check parameter recovery | No |
| 6. Check model recovery | No |
| 7. Fit real data and compare models | Partial |
| 8. Validate the winning model | Yes |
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

**Population:** typically developing preschool children (community sample from preschools and a science museum) (44-62 months (M = 52 months); 37% female)

**Sample size:** N = 27 children (M = 52 months, range 44-62 months, 37% female), recruited from preschools and a science museum, all in the single pedagogical 'BC' condition; compared against the 27 children in the naive 'BC' condition of Experiment 1. An additional 11 children were excluded (experimenter error 4, equipment failure 1, parental interference 1, extreme distraction 1, never performed trial termination action 1, failure to complete experiment 3).

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Code / repository:** not reported

**Limitations (from the paper):**

- "we had only one response per child in this study so that we do not know for sure whether this probability matching behavior applies to individual children or only to children as a group"
- the authors note that earlier imitation studies "did not provide the child with either clearly pedagogical or non-pedagogical demonstrators" and generally gave only a single demonstration with systems "where children's prior expectations were unknown", which they offer as an explanation for variance across studies
- they state that the possibility that a repeated action sequence with no obvious physical causal outcome leads children to suspect a social or psychological rather than physical effect is one "we have not yet investigated empirically"

**Future directions (from the paper):**

None recorded.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: partly; target: none; context: social |
| Algorithmic | structural; source |
| Neural | no imaging |

## Fields flagged low or medium confidence

- citation - journal issue number (120(3)) not printed in the extracted text, inferred from volume/page range; MEDIUM. model_mb_mf - coded 'Bayesian' because no RL formulation applies; MEDIUM on label choice. how_model_fit - 'params-calculated-independently' chosen because the parameters were imported unchanged from Experiment 1; the paper calls this a generalization test; HIGH on the fact, MEDIUM on the category label. social_param - the identification of p_t(a|h) as the key social term is our reading of the model's structure; the paper describes it as the pedagogical sampling assumption but does not use the phrase 'social parameter'; MEDIUM. wc_rule2 - Partial because two model variants (random vs. pedagogical sampling) are represented and their predictions plotted, but only one is fit to these data; MEDIUM. wc_rule4 - Partial because no fitting occurred in this experiment; the parameters were inherited from a non-MLE grid search; MEDIUM. wc_rule7 - Partial because the naive and pedagogical variants are compared only by visual inspection of predicted vs. observed patterns, with no metric computed for the naive variant on these data; LOW to MEDIUM, a reviewer could defensibly score this No. wc_rule8 - Yes because the model predicted new data with parameters fixed from a prior experiment (r = 0.99), which is a genuine out-of-sample generalization check even though it is not a formal posterior predictive check; MEDIUM. eligibility_flag - borderline learning-vs-inference judgment plus the between-experiment comparison; MEDIUM.

---

Study ID `402ca8256aad23506_s2` · [Open this study on the review website](../index.html#paper/buchsbaum2011b)
