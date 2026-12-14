# Bang et al. (2022)

**Neurocomputational mechanisms of confidence in self and others**

Bang, D., Moran, R., Daw, N. D., & Fleming, S. M. (2022). Neurocomputational mechanisms of confidence in self and others. *Nature Communications*, *13*, 4238. https://doi.org/10.1038/s41467-022-31674-w

2022 · peer-reviewed journal · [DOI: 10.1038/s41467-022-31674-w](https://doi.org/10.1038/s41467-022-31674-w)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 3

Tags: Wilson–Collins validated (simulation, parameter and model recovery, posterior predictive checks), fMRI · neural, Healthy adults, Neuroscience

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Confidence in someone else's judgment is computed rather than borrowed: people learn how reliable each individual is and combine that with the difficulty of the particular decision, which amounts to modeling the other's mind rather than assuming the other resembles oneself. Regions carrying sensory evidence coupled more strongly with mentalizing regions when the decision belonged to another person, and mentalizing regions carried both the estimated confidence and the errors used to update the other's ability, placing vicarious confidence at the meeting point of perceptual and social computation.

**Research question (LLM generated):** Whether people judge how much to trust another person's perceptual decision by simulating that person's evidence given a learned estimate of their ability, rather than by projecting their own confidence onto them.

**Study focus (LLM generated):** Confidence learning; learning others' ability to compute confidence in others' perceptual decisions (mentalizing learning / trait inference)

**Task description:** Participants viewed random dot motion stimuli and placed post-decision wagers (bets) on perceptual decisions made by either themselves or one of three other players of varying ability (low, medium, high), choosing between a safe guaranteed reward and a risky option contingent on decision accuracy.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | other's choice accuracy feedback (social); sensory stimulus difficulty (non-social) |
| Target (learns about) | other's ability / sensory noise (social; latent trait of each of three other players) |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | β0_self, β0_other, β1_self, β1_other, p (stimulus-space rescaling factor), α (learning rate for other's sensory noise σ_j) |
| θ, social parameter | σ_j |
| Y, fit to | choice behavior (post-decision wager selections: risky vs. safe) |

## Computational level

**Players:** Single agent (participant), multi-target (3 other players of varying ability: low ~0.55, medium ~0.75, high ~0.95 accuracy)

**Agent constellation:** Dyadic-observation [medium confidence] (Participant places post-decision wagers on perceptual decisions made by themselves or by one of three other players of varying ability, learning and tracking each player's ability separately. Although only one player's trials are shown at a time (blocked, not simultaneous), the task involves tracking multiple (three) distinct others without any network/graph structure or sequential-chain ordering, which is closest to the Group category's 'multi-partner rounds' description; there is no live exchange back from any of the other players (their choices are pre-recorded/simulated).)

**Topic (LLM generated):** Mentalizing and social inference; Affective, moral and prosocial learning; Learning strategies, modalities and selection; Competence and reliability as attributes; Self-other distinction; Confidence and information weighting

**Agent goal:**

- Prediction: Predicting whether a given other player's motion-direction choice on this trial was correct, given the coherence of the stimulus.
- Inference: Inferring each other player's latent ability (sensory noise), updated after each trial by a Rescorla-Wagner rule on the accuracy of that player's choice.
- Evaluation: Computing the expected value difference between the risky and safe wager from confidence and the offered reward magnitudes.
- Action / policy: Choosing the risky versus the safe betting option on each self- and other-trial via a softmax over the expected value difference.
- Simulation / planning: Combining one's own belief state over the motion stimulus space with a representation of the other player's psychometric function to derive confidence in that player's decision.

**Partner type:** human (Three 'other players' constructed from a pilot dataset of real participants who had performed the random dot motion task (low ~0.55-0.60, medium ~0.75, high ~0.95 accuracy); participants were told the players were not currently present.)

**Setting:** lab

**Stimuli:** Random dot kinematograms (varying coherence), monetary gamble options (safe vs. risky reward values)

### Main results and effect sizes

- Participants tracked other players' ability and combined it with decision difficulty to guide post-decision wagers (ability on other-trials: t(20) = 4.52, p < .001; ability x type interaction: t(20) = -4.60, p < .001)
- ToM-model (integrating belief state with learned other's sensory noise) outperformed S-model (self-projection) and Q-model (simple value tracking) based on PSIS-LOO and WAIC
- LIP tracked motion coherence on both self- and other-trials but with opposite sign (interaction: t(20) = 3.07, p = .006)
- TPJ encoded model-based confidence estimates selectively on other-trials (confidence on other-trials: t(20) = -2.17, p = .043; confidence on self-trials: t(20) = -0.60, p = .555)
- dmPFC encoded confidence on both trial types in inverse manner (confidence on other-trials: t(20) = -2.67, p = .015; confidence on self-trials: t(20) = 1.79, p = .089)
- Functional connectivity between LIP and TPJ/dmPFC increased on other- vs. self-trials (PPI: TPJ t(20) = 2.50, p = .021; dmPFC t(20) = 2.56, p = .019)
- TPJ and dmPFC tracked social prediction errors (TPJ: t(20) = -3.18, p = .005; dmPFC: t(20) = -3.12, p = .005)

**Effect sizes:**

- Effect sizes reported as t-statistics only (N = 21); no Cohen's d, r, or standardized betas reported for main behavioral or neural effects.

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (three other players of varying ability) [social] |
| Source content | outcome (choice accuracy feedback on other's decisions) [social] |
| Target type | other (each of three other players) [social] |
| Target content | state (mental state; sensory noise / ability — latent trait governing perceptual performance) [social] |

## Algorithmic level

**Winning model:** ToM-model (Bayesian belief state over stimulus space + RW-updated estimate of other's sensory noise σ_j; Weber-Fechner rescaling; separate softmax bias β₀ and temperature β₁ for self and other) — variant "ToM-B2T2P1

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Rescorla-Wagner

**Class:** Theory of mind / metacognitive confidence computation (belief updating about latent trait of other agent, combined with Bayesian inference over stimulus space)

**MB / MF / Bayesian:** MB

**Learning algorithm class (LLM generated):** model-based RL

**Parameters** ([S] marks a social parameter):

- σ_s: participant's sensory noise (fitted from prescan session)- σ_j [S]: estimated sensory noise of other player j, updated trial-by-trial via RW rule- α [S]: learning rate for updating σ_j (the other's sensory noise estimate)- β₀_self: softmax bias for self-trials- β₀_other [S]: softmax bias for other-trials- β₁_self: softmax temperature for self-trials- β₁_other [S]: softmax temperature for other-trials- p: stimulus space rescaling factor (Weber-Fechner)Note: Mean fitted parameter values not reported in main text or supplement (only priors/ranges in Supplementary Table 1).

**Update rule (LLM generated):**

$$
\sigma _{j,t+1} = \sigma _{j,t} + \alpha  \delta _t / D(x, \sigma _{j,t})
$$

**Social term (LLM generated):**

```text
P_j(correct|x) = Σ_k Σ_{m∈M} P(m, k|x) P_j(correct|m, k) (Eq. 13), with P_j(correct|m, k) = φ(0; kθ_m, σ_j) if kθ_m < 0, 1 − φ(0; kθ_m, σ_j) if kθ_m > 0 (Eq. 14), i.e. the other player j's estimated sensory noise σ_j (updated by Eq. 16/20) sets the prediction about the other's success (Methods, ToM-model, p. 11)
```

**Social parameter(s):** σ_j — estimated sensory noise of other player j, updated via Rescorla-Wagner learning rule using social prediction error (difference between observed accuracy and predicted accuracy). α — learning rate governing how quickly the estimate of the other's sensory noise is updated.

**Social parameter, fitted value:** σ_j

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| S-B1T1P0 | Bayesian self-projection | 3 | PSIS-LOO / WAIC |
| S-B1T1P1 | Bayesian self-projection | 4 | PSIS-LOO / WAIC |
| S-B2T1P0 | Bayesian self-projection | 4 | PSIS-LOO / WAIC |
| S-B2T1P1 | Bayesian self-projection | 5 | PSIS-LOO / WAIC |
| S-B1T2P0 | Bayesian self-projection | 4 | PSIS-LOO / WAIC |
| S-B1T2P1 | Bayesian self-projection | 5 | PSIS-LOO / WAIC |
| S-B2T2P0 | Bayesian self-projection | 5 | PSIS-LOO / WAIC |
| S-B2T2P1 | Bayesian self-projection | 6 | PSIS-LOO / WAIC |
| Q-B1T1P0 | RW value learning | 4 | PSIS-LOO / WAIC |
| Q-B1T1P1 | RW value learning | 5 | PSIS-LOO / WAIC |
| Q-B2T1P0 | RW value learning | 5 | PSIS-LOO / WAIC |
| Q-B2T1P1 | RW value learning | 6 | PSIS-LOO / WAIC |
| Q-B1T2P0 | RW value learning | 5 | PSIS-LOO / WAIC |
| Q-B1T2P1 | RW value learning | 6 | PSIS-LOO / WAIC |
| Q-B2T2P0 | RW value learning | 6 | PSIS-LOO / WAIC |
| Q-B2T2P1 | RW value learning | 7 | PSIS-LOO / WAIC |
| ToM-B1T1P0 | Bayesian + RW noise learning | 4 | PSIS-LOO / WAIC |
| ToM-B1T1P1 | Bayesian + RW noise learning | 5 | PSIS-LOO / WAIC |
| ToM-B2T1P0 | Bayesian + RW noise learning | 5 | PSIS-LOO / WAIC |
| ToM-B2T1P1 | Bayesian + RW noise learning | 6 | PSIS-LOO / WAIC |
| ToM-B1T2P0 | Bayesian + RW noise learning | 5 | PSIS-LOO / WAIC |
| ToM-B1T2P1 | Bayesian + RW noise learning | 6 | PSIS-LOO / WAIC |
| ToM-B2T2P0 | Bayesian + RW noise learning | 6 | PSIS-LOO / WAIC |
| ToM-B2T2P1 (winning) | Bayesian + RW noise learning | 7 | PSIS-LOO / WAIC |

**Comparison metric:** PSIS-LOO (Pareto-smoothed importance sampling leave-one-out cross-validation) and WAIC (widely applicable information criterion)

**Fitting method:** individual-level-fit (hierarchical Bayesian fitting via variational inference in Stan; group-level parameters constrain individual-level parameters)

**Fitted data:** choice behavior (post-decision wager selections: risky vs. safe)

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | Yes |
| 3. Simulate, simulate, simulate | Yes |
| 4. Fit the parameters | Yes |
| 5. Check parameter recovery | No |
| 6. Check model recovery | Yes |
| 7. Fit real data and compare models | Yes |
| 8. Validate the winning model | Yes |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | Yes |

## Implementation level

**fMRI model type:** model-based fMRI (parametric regressors from ToM-model confidence estimates) / univariate GLM (whole-brain self > other contrasts) / PPI (psychophysiological interaction for connectivity)

**Analysis type:** both (whole-brain GLM + independent ROI analyses using atlas-based masks for LIP, TPJ, dmPFC and functionally-defined MT+)

**Contrasts:**

- Self > other (decision phase): extrastriate, parietal, motor, cingulate, thalamus, IFG, insula, striatum
- Other > self (decision phase): dmPFC, TPJ bilateral, temporal, precuneus, MFG
- Self > other (gamble phase): PCC, vmPFC
- Other > self (gamble phase): MFG, TPJ, temporal, dmPFC, precuneus, OFC, cerebellum
- Model-based confidence x trial type interaction in TPJ and dmPFC
- LIP coherence x trial type interaction
- PPI: LIP-TPJ and LIP-dmPFC connectivity (other > self)
- Social prediction error encoding in TPJ and dmPFC (feedback phase)

**Key regions:** mPFC, dmPFC, TPJ

**Regions, atlas parcels of the reported peaks (LLM generated):** vmPFC, insula, striatum, TPJ, STS, PCC/precuneus, dlPFC, ACC, dmPFC

### Peak coordinates (MNI)

| Region | x | y | z |
|---|---:|---:|---:|
| Extrastriate, parietal, motor, cingulate | -34 | -16 | 68 |
| Thalamus | -22 | -26 | -6 |
| Thalamus | 22 | -26 | 4 |
| Inferior frontal gyrus | -58 | 6 | 26 |
| Insula | 42 | 0 | 8 |
| Striatum | 12 | 18 | -8 |
| Striatum | 18 | -10 | 22 |
| Dorsomedial frontal (dmPFC) | 14 | 30 | 52 |
| Temporoparietal (TPJ) | -48 | -56 | 26 |
| Temporoparietal (TPJ) | 50 | -62 | 36 |
| Temporal | -58 | -38 | 0 |
| Precuneus | 2 | -60 | 38 |
| Middle frontal gyrus | 48 | 24 | 36 |
| Temporal | 66 | -28 | -8 |
| Middle frontal gyrus | -36 | 6 | 46 |
| Temporal | 58 | -8 | -30 |
| Posterior cingulate | -12 | -52 | 10 |
| Ventromedial prefrontal | 2 | 38 | -4 |
| Middle frontal gyrus | -42 | 10 | 48 |
| Temporoparietal (TPJ) | -48 | -58 | 24 |
| Temporal | 64 | -24 | -12 |
| Temporoparietal (TPJ) | 54 | -60 | 30 |
| Dorsomedial frontal (dmPFC) | 0 | 32 | 52 |
| Temporal | -64 | -46 | -2 |
| Precuneus | 6 | -66 | 42 |
| Middle frontal gyrus | 44 | 22 | 38 |
| Temporal | -50 | 12 | -28 |
| Orbitofrontal | 42 | 52 | -12 |
| Orbitofrontal | -34 | 54 | -10 |
| Orbitofrontal | 52 | 22 | -6 |
| Cerebellum | -8 | -80 | -28 |
| Orbitofrontal | -28 | 22 | -8 |
| Precuneus | 6 | -52 | 34 |
| Orbitofrontal | -10 | 48 | -24 |
| Temporal | 58 | -38 | 2 |
| Cerebellum | -30 | -84 | -30 |
| Orbitofrontal | 30 | 18 | -6 |

## Study methodology, limitations and future directions

**Study design:** experiment (self vs other trials; motion coherence (decision difficulty); other-player ability (low/medium/high))

**Field of study:** Neuroscience

**Method:** fMRI

**Population:** healthy adults (M=22.6)

**Sample size:** N = 21 (12 female; mean age = 22.6 +/- 4.4 years; 1 excluded from original 22 for poor performance in prescan)

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Role of modeling:** mediator / correlate (Model-derived confidence combined difficulty (coherence) with learned other-ability and, with social prediction errors, correlated with TPJ/dmPFC and LIP activity differentiating self vs other trials; softmax params were allowed to differ between self and other trials.)

**Code / repository:** not reported

**Limitations (from the paper):**

- Our study only addresses one of the two sides of a social confidence computation" — the paper examines predicting others' accuracy but not inferring how confident others themselves feel
- the authors note that reciprocal confidence inference awaits further study
- the authors acknowledge that an analogous task with a non-human system might recruit similar mechanisms and that the study was not designed to address social uniqueness
- the authors note that the ToM-model is one specific implementation and that a more model-free heuristic (combining S- and Q-models) could also account for the data, with future psychophysical studies needed to disambiguate these accounts.

**Future directions (from the paper):**

- Future studies are needed to disambiguate these related accounts (e.g., extensive psychophysical mapping of the relationship between motion coherence and confidence in others' choices).
- It remains to be seen whether self-evaluation co-opts putative social brain areas in situations where one's own ability needs to be learned across time or where counterfactual thinking is required.
- Our study only addresses one of the two sides of a social confidence computation
- adaptive control of social behavior requires not only that we can predict the success of others' choices but also other components left unexamined here.
- It is possible that one could devise an analogous task where the other system is not human but artificial (e.g., a motion detection algorithm) and find that this task recruits similar neurocomputational mechanisms.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: social; context: none |
| Algorithmic | structural; source+target |
| Neural | dedicated |

## Fields flagged low or medium confidence

- effect_size: MEDIUM — only t-statistics reported; no standardized effect sizes (Cohen's d, r², etc.)
- model_params (mean fitted values): LOW — mean fitted parameter values not reported in main text or supplement; only priors and ranges given in Supplementary Table 1
- wc_guidelines rule 5 (parameter recovery): MEDIUM — model recovery was performed but parameter recovery specifically was not described

---

Study ID `ad7b44d47520e9e12_s1` · [Open this study on the review website](../index.html#paper/bang2022a)
