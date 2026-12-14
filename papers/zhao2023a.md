# Zhao et al. (2023)

**Neurocomputational mechanisms of young children's observational learning of delayed gratification**

Zhao, H., Zhang, T., Cheng, T., Chen, C., Zhai, Y., Liang, X., Cheng, N., Long, Y., Li, Y., Wang, Z., & Lu, C. (2023). Neurocomputational mechanisms of young children's observational learning of delayed gratification. *Cerebral Cortex*, *33*(10), 6063–6076. https://doi.org/10.1093/cercor/bhac484

2023 · peer-reviewed journal · [DOI: 10.1093/cercor/bhac484](https://doi.org/10.1093/cercor/bhac484) · [code/repository](https://figshare.com/authors/Hui_Zhao/12504598)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 4

Tags: Wilson–Collins validated (simulation, parameter and model recovery, posterior predictive checks), code available, hyperscanning · neural, Children, Neuroscience

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Children's choices after watching an adult were better explained by inferring the value the model placed on waiting than by imitation, and learning was accompanied by synchronized prefrontal activity between model and child. Even very young children appear to extract goals rather than actions from observation, although who the model is, mother or stranger, shapes how much is taken up.

**Research question (LLM generated):** Whether preschool children learn to wait for a larger reward by inferring what the adult model values or by simply copying the model's action.

**Study focus (LLM generated):** Observational learning of delayed gratification; children learn to delay gratification by observing adult models' choices, testing goal-inference vs. simple imitation strategies.

**Task description:** Children (age ~3) and an adult model (mother or stranger) take turns choosing between a smaller-sooner reward (1 sticker now) and a larger-later reward (2 or 6 stickers after the experiment); the adult model's choices are pre-scripted to create inconsistent trials (large prediction errors), and children's subsequent copying behavior is measured.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Other (adult model — mother or stranger); model's action choices (SSR vs. LLR) |
| Target (learns about) | World; subjective reward value of delayed gratification (LLR) |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | α (learning rate), β (temperature), γ (value decay) |
| θ, social parameter | γ |
| Y, fit to | choice behavior |

## Computational level

**Players:** Single agent (child participant), dyadic (adult model: mother or stranger)

**Agent constellation:** Dyadic-observation (Child and adult model are co-present and hyperscanned while taking turns, but the adult model's choices are pre-scripted and do not respond to the child's behavior, so this remains one-directional observational learning rather than a live reciprocal (Dyadic-interactive) exchange.)

**Topic (LLM generated):** Learning strategies, modalities and selection; Mentalizing and social inference; Observational learning; Imitation; Emulation; Intention and goal inference

**Agent goal:**

- Prediction: Predicting whether the adult model will take the smaller-sooner (1 sticker now) or larger-later (2 or 6 stickers later) option on the next turn; the model's actual choice generates the prediction error term.
- Inference: Inferring the adult model's goal, i.e. that the model values the larger-later reward, rather than simply copying the observed motor action.
- Evaluation: Estimating the child's own subjective (discounted) value of the larger-later sticker reward, combining the expected choice probability of the model with the actual sticker payoff.
- Action / policy: Deciding on each following trial whether to copy the model's choice (delay) or not, which is the behavioral index of observational learning.

**Partner type:** human (A real co-present adult model, either the child's own mother or an unfamiliar female stranger, whose choices were covertly pre-scripted by the experimenter to be inconsistent and hard to predict (large prediction errors); both brains were recorded with fNIRS hyperscanning.)

**Setting:** lab

**Stimuli:** Stickers (varying quantities: 1 vs. 2 or 1 vs. 6), transparent plastic bags/buckets

**Keywords:** delayed gratification, observational learning, computational modeling, hyperscanning, fNIRS

### Main results and effect sizes

- Observing mother's action significantly enhanced children's LLR choices in the low reward condition (F(1,45) = 4.900, η² = 0.094)
- In the high reward condition, children made more LLR choices on no-learning trials than learning trials with both mother (F(1,45) = 5.080, η² = 0.098) and stranger (F(1,45) = 13.891, η² = 0.228)
- Model 1 (goal-inference) had better BIC fit than Model 2 (imitation) for both mother-child pairs (BIC_sum = 502.790 vs. 546.050) and stranger-child pairs (BIC_sum = 449.465 vs. 556.179)
- Model 1 prediction accuracy: 73.056% (mother-child, P < 0.001) and 77.778% (stranger-child, P < 0.001); Model 2 prediction accuracy not significant
- Enhanced INS between model's right dlPFC (CH25) and child's left dlPFC (CH5) during inference phase for learning vs. no-learning of LLR choices (F(1,26) = 32.278, η² = 0.527)
- Value decay parameter γ positively correlated with dlPFC INS (R² change = 0.099, F change(1,22) = 5.379, P = 0.030)

**Effect sizes:**

- η² = 0.094 (learning effect, mother, low reward); η² = 0.098 (learning effect, mother, high reward); η² = 0.228 (learning effect, stranger, high reward); η² = 0.527 (learning × choice interaction in dlPFC INS); R² change = 0.099 (γ → INS regression)

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (adult model — mother or stranger) [social] |
| Source content | action/policy (model's choice between SSR and LLR) [social] |
| Target type | world (reward value of delayed vs. immediate options) [non-social] |
| Target content | outcome (subjective value of delayed reward) [non-social] |

## Algorithmic level

**Winning model:** Fictitious play model (goal-inference; 3 params: α learning rate, β temperature, γ value decay)

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Rescorla-Wagner

**Class:** Prediction error learning with goal inference

**MB / MF / Bayesian:** MF

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- α (learning rate): updates predicted choice probability of adult model based on PE. Mother-child: M = 0.181, SD = 0.161; Stranger-child: M = 0.235, SD = 0.254
- β (temperature/inverse temperature): softmax parameter governing choice stochasticity. Mother-child: M = 3.503, SD = 2.478; Stranger-child: M = 4.550, SD = 2.723
- γ (value decay parameter) [S]: discounts subjective value of LLR choice as function of delay — higher γ means more discounting. Mother-child: M = 39.419, SD = 29.848; Stranger-child: M = 27.216, SD = 28.964

**Update rule (LLM generated):**

$$
P_l^{model}(t+1) = P_l^{model}(t) + \alpha  \delta _l(t)
$$

**Social term (LLM generated):**

```text
δ_l(t) = choice_l^model(t) − P_l^model(t) (Eq. 3): prediction error between the adult model's actual LLR/SSR choice and the child's predicted probability of that choice; the predicted adult choice probability then scales the child's subjective value (Eq. 6-7)
```

**Social parameter(s):** γ (value decay parameter) — indexes how much the child discounts the value of the delayed reward after inferring the adult model's goal; positively correlated with interpersonal neural synchronization in dlPFC.

**Social parameter, fitted value:** γ = 39.419 (SD = 29.848)

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| Model 1 (Goal-inference / Fictitious play) | Fictitious play | 3 | BIC |
| Model 2 (Imitation) | Rescorla-Wagner (imitation) | 2 | BIC |

**Comparison metric:** BIC (summed across participant pairs within each adult model condition)

**Fitting method:** individual-level-fit (MAP estimation per participant pair using fmincon in MATLAB, with 10 random initial values)

**Fitted data:** choice behavior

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
| 8. Validate the winning model | Yes |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | Partial |

## Implementation level

**fMRI model type:** hyperscanning (fNIRS dual-brain wavelet transform coherence)

**Analysis type:** whole-brain (all 44 channels × all CH combinations examined with cluster-based permutation and FDR correction)

**Contrasts:**

- Learning × choice interaction in INS (Type 2: model's action execution × child's inference phase) — significant in right dlPFC (model, CH25) × left dlPFC (child, CH5) at 0.2–0.3 Hz (F(1,26) = 32.278, η² = 0.527)
- Learning vs. no-learning for LLR choices: higher INS in learning trials (F(1,26) = 12.598, η² = 0.303)
- Learning vs. no-learning for SSR choices: higher INS in no-learning trials (F(1,26) = 13.887, η² = 0.324)
- Single-brain: learning × choice interaction in children's left dlPFC (CH5) during response phase at 0.05–0.06 Hz (F(1,26) = 27.814, η² = 0.490)

**Key regions:** dlPFC, AI

**Regions, atlas parcels of the reported peaks (LLM generated):** vmPFC, dlPFC

### Peak coordinates (MNI)

| Region | x | y | z |
|---|---:|---:|---:|
| CH5 (child left dlPFC) | -55 | 6 | 45 |
| CH25 (model right dlPFC) | 53 | 27 | 38 |

## Study methodology, limitations and future directions

**Study design:** experiment (adult model identity (mother vs stranger) x reward level (low/high) x learning (copy vs no-copy of model's induced inconsistent choices) in a delay-choice task)

**Field of study:** Neuroscience

**Method:** fNIRS hyperscanning

**Population:** children

**Sample size:** N = 30 mother-child pairs and 30 stranger-child pairs with valid data (from original 62 recruited; 29 dropped due to headset refusal, probe pulling, or incomplete experiment; 3 dropped for data storage errors). Children: mean age = 3.4 years (SD = 0.38), 20 male. 12 stranger women also recruited.

**Publication type:** peer-reviewed journal

**Preregistered:** No (explicitly stated: "There is not a preregistration for this study.")

**Role of modeling:** mediator / correlate (Models were fit separately within mother-child and stranger-child pairs (goal-inference model fit best in both), and the future-reward value-decay parameter γ positively correlated with interpersonal neural synchronization.)

**Code / repository:** [https://figshare.com/authors/Hui_Zhao/12504598](https://figshare.com/authors/Hui_Zhao/12504598)

**Limitations (from the paper):**

- Only tested in high-uncertainty/large PE context with randomly varying adult model choices, which is not consistent with real life where adult preferences are consistent — future research should confirm in ecologically more valid context with small PEs
- dlPFC INS was enhanced both when children chose LLR by learning and when they chose SSR themselves, possibly reflecting shared value representation rather than shared choice representation — needs further examination
- large number of children dropped from original sample due to difficulty keeping young children still and quiet during fNIRS scanning, resulting in sample slightly smaller than target and study slightly underpowered — results are preliminary and need replication in larger sample.

**Future directions (from the paper):**

- We only tested the learning process in a high-uncertainty or large PE context
- this manipulation is not likely consistent with real life because the preference of an adult should be consistent, therefore future research should examine consistent / low-uncertainty contexts.
- Our results are preliminary and need replication in a larger sample.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: none; context: social |
| Algorithmic | parametric; source+target |
| Neural | shared |

## Fields flagged low or medium confidence

- model_mb_mf: MEDIUM confidence — Model 1 is described as a fictitious play model with PE-based updating (model-free), but the goal-inference component adds a model-based-like flavor; classified as MF because the learning rule is PE-driven without an explicit world model.
- coordinates_peak: MEDIUM confidence — these are fNIRS channel positions (optode placements), not conventional fMRI peak activation coordinates. Derived from MRI scans of 2 adult participants only.
- analysis_type: MEDIUM confidence — classified as whole-brain because all CH combinations were tested with cluster-based permutation + FDR, but fNIRS coverage is limited to frontal, temporal, and parietal cortex (not truly whole-brain).
- model_params (supplement Table S3): MEDIUM confidence — the supplement .txt extraction of the parameter table had some formatting issues, but values cross-referenced with main text are consistent.

## Task figure

![Task figure](../task_figures/a10a4b2c7e36e888a.jpg)

Automatically extracted from the paper PDF: the largest image on the page carrying the Figure 1 caption. Occasionally this is the wrong panel.

---

Study ID `a10a4b2c7e36e888a_s1` · [Open this study on the review website](../index.html#paper/zhao2023a)
