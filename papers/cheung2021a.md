# Cheung et al. (2021)

**Caregivers use gesture contingently to support word learning**

Cheung, R. W., Hartley, C., & Monaghan, P. (2021). Caregivers use gesture contingently to support word learning. *Developmental Science*, *24*(4), e13098. https://doi.org/10.1111/desc.13098

2021 · peer-reviewed journal · [DOI: 10.1111/desc.13098](https://doi.org/10.1111/desc.13098) · [code/repository](http://osf.io/6frcw/)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: none

Tags: code available, behavioral, Healthy adults, Psychology

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Teaching behavior was calibrated to the learner's problem, with more pointing when more objects competed for reference, but gesture did not predict how well children learned once the condition was accounted for, and moderate ambiguity supported learning in both the simulation and the children. Contingent teaching signals are produced without necessarily being the cause of the learning benefit.

**Research question (LLM generated):** Whether caregivers scale their pointing to the amount of referential ambiguity a child faces, and whether doing so helps the child learn new words.

**Study focus (LLM generated):** Word learning under referential uncertainty: a connectionist simulation of cross-situational word-referent mapping with a variable gestural cue, plus a behavioral study of whether caregivers scale deictic gesture to the number of potential referents

**Task description:** Caregiver-child dyads (children aged 18-24 months) participated in a word-learning task where caregivers taught three novel word-object pairs under conditions of varying referential uncertainty (1, 2, or 6 objects present). Children were then tested on their learning of the word-object mappings in a 3-alternative forced choice test.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Other (caregiver); gestural cues and verbal labels during training |
| Target (learns about) | World; novel word-object mappings |
| f, model | connectionist or network learning |
| θ, social parameter | MEDIUM confidence |
| Y, fit to | The computational model was not fit to behavioral data; it was used to generate predictions that were then tested behaviorally. Behavioral data: choice behavior (3AFC accuracy) and caregiver gesture counts. |

## Computational level

**Players:** Multi-agent (caregiver-child dyad), asymmetric (caregiver teaches, child learns)

**Agent constellation:** Dyadic-interactive (Live caregiver-child teaching interaction (real-time 30s trials in which caregivers used speech and gesture contingently on referential uncertainty); both members of the dyad are live, present, and mutually engaged, unlike a passive one-way observation.)

**Topic (LLM generated):** Advice, instruction and communicated information; Language and communication; Instruction and teaching; Social cue integration

**Agent goal:**

- Inference: The child inferring which of one, two or six objects on the tray is the intended referent of a novel label, using the caregiver's deictic gesture.
- Action / policy: The caregiver selecting how much deictic gesture to deploy on a given training trial, contingent on the number of potential referents present.
- Rule acquisition: Acquiring three novel word-object mappings from repeated exposures under cross-situational ambiguity, modeled as a connectionist multimodal integration model.

**Partner type:** human (Real caregiver-child dyads (children aged 18-24 months); the caregiver is the teacher and the child the learner.)

**Setting:** lab

**Stimuli:** Novel objects (9 differently shaped/colored items), novel words (darg, noop, terb), visual displays with 1/2/6 objects

**Keywords:** child language acquisition, computational modelling, gestures, variability, word learning

### Main results and effect sizes

- Computational model: Gesture cue had stronger facilitative effect on learning under referential uncertainty (2- and 6-object conditions) vs. no uncertainty (1-object); interaction of objects x gesture on training time (chi-squared(2) = 14.23, p < .001)
- Computational model: Two-object condition yielded highest test accuracy, suggesting some referential ambiguity benefits learning (one vs. two objects: z = 16.20, p < .001)
- Behavioral: Caregivers used more deictic gestures in 2-object (t(90.24) = 2.32, p = .023) and 6-object (t(91.79) = 3.08, p = .003) conditions vs. 1-object condition
- Behavioral: Children performed more accurately in 2-object than 1-object condition (Wald = 4.36, p = .037)
- Caregiver deictic gesture did not predict child test accuracy after controlling for condition (Wald = 0.10, p = .749)

**Effect sizes:**

- LOW confidence — No standardized effect sizes (d, eta-squared, r) reported; only unstandardized estimates and test statistics available

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (caregiver) [social] |
| Source content | action/policy (gestural cues, verbal labels) [social] |
| Target type | world (novel objects) [non-social] |
| Target content | stimulus (word-object mappings) [non-social] |

## Algorithmic level

**Winning model:** Multimodal Integration Model (MIM) — neural network with backpropagation through time; 80-unit auditory input, 80-unit visual input, 100-unit integrative layer (self-connected), 100-unit semantic output; learning rate = 0.01; gesture implemented as doubling activation of target object location.

**Family:** connectionist or network learning

**Family, as the paper names it (from the paper):** HIGH confidence — explicitly described as neural network with backpropagation through time

**Class:** Associative learning / cross-situational word learning

**MB / MF / Bayesian:** N/A

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- Learning rate: 0.01
- Initial weights: randomized in range [-0.1, 0.1]
- Gesture cue: doubling of target object location activation (varied at 0%, 33%, 67%, 100% availability)
- Number of objects: 1, 2, or 6
- Training: 100,000 trials maximum; 100 word-object mappings
- 5 time steps per trial
- Architecture: 80 auditory input units, 80 visual input units, 100 integrative units (self-connected), 100 semantic output units

**Social parameter(s):** MEDIUM confidence — gesture cue availability is the social parameter but it is implemented as a simple attentional modulation, not a social inference parameter

**Social parameter, fitted value:** MEDIUM confidence

### Model comparison

Only one computational model tested (the MIM). Statistical models (LME, GEE) were used for analysis but are not competing computational models of learning. No formal model comparison between alternative learning architectures was performed.

**Comparison metric:** No model comparison between alternative computational models. Log-likelihood ratio tests used for nested LME model building (statistical, not computational model comparison).

**Fitting method:** simulate-and-compare (model simulations compared qualitatively to behavioral results; no parameter fitting to individual participants)

**Fitted data:** The computational model was not fit to behavioral data; it was used to generate predictions that were then tested behaviorally. Behavioral data: choice behavior (3AFC accuracy) and caregiver gesture counts.

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | No |
| 3. Simulate, simulate, simulate | Partial |
| 4. Fit the parameters | No |
| 5. Check parameter recovery | No |
| 6. Check model recovery | No |
| 7. Fit real data and compare models | No |
| 8. Validate the winning model | Partial |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | Yes |

## Study methodology, limitations and future directions

**Field of study:** Psychology

**Method:** Behavioral + computational modeling

**Population:** healthy adults (18–24)

**Sample size:** N = 47 caregiver-child dyads completed training (M age = 20.5 months, SD = 1.7; 27 male); N = 27 dyads completed testing (M age = 20.8 months, SD = 1.6; 13 male). Computational model: 120 simulation runs (10 pattern versions x 4 gesture conditions x 3 object conditions).

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Code / repository:** [http://osf.io/6frcw/](http://osf.io/6frcw/)

**Limitations (from the paper):**

- Caution should be exercised when generalising our conclusions across different SES backgrounds"
- findings may not extend to populations with developmental delay
- objects were out of reach, potentially reducing gesture
- children may have been at a stage where verbal input is weighted more heavily than gesture input
- high dropout from training to testing reduced power for GEE analysis
- child fussiness may have been caused by objects being out of reach
- did not test incremental increases in referential uncertainty
- no eye-tracking to measure attention precisely.

**Future directions (from the paper):**

None recorded.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: none; context: social |
| Algorithmic | general; source |
| Neural | no imaging |

---

Study ID `aecdcd0c0e912c532_s1` · [Open this study on the review website](../index.html#paper/cheung2021a)
