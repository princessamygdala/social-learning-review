# Benistant et al., Study 1 of 2

**Computational learning mechanisms of information propagating in social networks**

Benistant, J., Soltani, A., Moisan, F., & Dreher, J.-C. (2025). *Computational learning mechanisms of information propagating in social networks* [Preprint]. SSRN. https://papers.ssrn.com/sol3/papers.cfm?abstract_id=5406106

2025 · preprint

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 1

Studies in this paper: Study 1 · [Study 2](benistant2025b.md)

Tags: Wilson–Collins validated (simulation, parameter and model recovery, posterior predictive checks), preprint, fMRI · neural, Healthy adults, Behavioral economics / Economics, Neuroscience

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** In a network where neighbors' opinions were presented in a set order, most participants behaved as though they took a weighted average of their own and their neighbors' current positions, giving more weight to better-connected neighbors, though a substantial minority were better described by incremental error-driven updating. Belief propagation through a network is not one uniform algorithm, and which description fits depends both on the individual and on the structure of the network.

**Research question (LLM generated):** Whether people revising their beliefs from their neighbors' opinions in a network average those opinions or update from errors trial by trial.

**Study focus (LLM generated):** Social learning in networks: whether belief revision from neighbors' opinions follows one-shot DeGroot averaging or sequential error-driven reinforcement learning (experimenter-ordered, short-horizon networks)

**Task description:** Seven participants occupied nodes of a network and had to guess which of two bags of colored marbles had been selected, each first receiving a private signal (one randomly drawn marble) and making an initial guess. Over the following three stages each participant was shown each direct neighbor's previous prediction sequentially in clockwise order from a randomly chosen starting neighbor and could revise their own guess, with network positions reassigned after every four-stage round.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Others (network neighbors); neighbors' binary predictions about the state of the world. |
| Target (learns about) | World; the true state of the world (which bag of marbles was selected). |
| f, model | weighted averaging or opinion pooling |
| θ, parameters | β (inverse temperature) |
| θ, social parameter | - W-DG |
| Y, fit to | Choice behavior (binary predictions about bag identity). |

## Computational level

**Players:** - Dataset 1 (Jiang): Multi-agent (7-person networks), dynamic interaction
- Dataset 2 (Choi): Multi-agent (40-person networks), dynamic interaction across 4 network topologies (ER, RF, RGG, SB)

**Agent constellation:** Network (Both datasets analyzed (Jiang et al. 7-person networks; Choi et al. 40-person networks across 4 topologies: ER, RF, RGG, SB) explicitly model a graph/connectivity structure -- who is connected to whom determines whose prior guesses each participant observes and how beliefs propagate -- a defining Network paradigm.)

**Topic (LLM generated):** Advice, instruction and communicated information; Norms, conformity and collective influence; Groups, identity and social structure; Social cue integration; Social transmission and cascades; Collective decision-making; Social networks

**Agent goal:**

- Inference: Inferring which of two bags of colored marbles was selected, by integrating one's own private signal with the previous-stage guesses of network neighbors.

**Partner type:** human (Six other human participants occupying neighboring nodes of the same seven-person network, interacting in real time.)

**Setting:** lab

**Stimuli:** Colored marbles (blue/yellow or green/red), binary predictions, network topology visualizations.

### Main results and effect sizes

- The first dataset reanalysed here is Jiang et al. (2023): 209 participants in seven-node networks (one scanned, six outside), each playing 40 games in which they received a private signal about which of two marble bags had been selected and then revised their guess over three stages while seeing all neighbors' previous guesses in a randomized clockwise order
- Five models were fitted per participant: naive and weighted DeGroot averaging, naive and weighted reinforcement learning, and a private-signal control; the weighted variants scale each neighbor's contribution by relative degree centrality, and the key structural difference is that reinforcement learning updates sequentially and is therefore sensitive to the order in which neighbors are observed while DeGroot averaging is not
- The weighted DeGroot model provided the best overall fit, so belief revision in this task is better described by one-shot averaging of neighbors' opinions weighted by how well connected they are than by sequential error-driven updating
- Individual participants were heterogeneous, with roughly 40% best explained by the weighted reinforcement-learning model; a model recovery analysis generating data from each model and refitting all of them confirmed the models were clearly distinguishable, so this heterogeneity reflects genuine differences in strategy rather than an identifiability problem
- Simulations across the 43 networks in the dataset (100 per network per model, 17,200 in total) with parameters drawn from the fitted distributions showed the weighted DeGroot and naive reinforcement-learning models significantly outperformed weighted reinforcement learning on choice accuracy, and weighted DeGroot significantly outperformed every model except weighted reinforcement learning on consensus
- Because presentation order was experimentally randomized here, this dataset cannot speak to how participants would sample their neighbors if left free to choose, which is what the second dataset provides

**Effect sizes:**

- No effect sizes reported; model selection is by Bayesian model selection exceedance probability, with the weighted DeGroot model best overall and roughly 40% of participants best explained by weighted reinforcement learning

### Source and target

| Role | Coded value |
|---|---|
| Source type | others (network neighbors) [social] |
| Source content | action/policy (neighbors' binary predictions about bag identity) [social] |
| Target type | world (true state — which bag was selected) [non-social] |
| Target content | state (world state — bag identity) [non-social] |

## Algorithmic level

**Winning model:** Weighted DeGroot (W-DG): estimate updated as a degree-centrality-weighted average of the participant's own previous prediction and neighbors' previous predictions, with a softmax inverse temperature (mean beta = 5.482). Best overall of five models (Private Signal, N-DG, W-DG, N-RL, W-RL); ~40% of individual participants were nonetheless best fit by the weighted RL model. Model recovery confirmed identifiability.

**Family:** weighted averaging or opinion pooling

**Family, as the paper names it (from the paper):** DeGroot (weighted averaging / naive averaging).

**Class:** Belief updating (opinion averaging / social information aggregation).

**MB / MF / Bayesian:** N/A

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- N-DG: β (inverse temperature)
- W-DG: β (inverse temperature)
- N-RL: α (learning rate) [S — modulated by social prediction error], β (inverse temperature), γ (initial belief strength)
- W-RL: α (learning rate for stage 1) [S], θ (learning rate for later stages, weighted by RD_j) [S], β (inverse temperature), γ (initial belief strength)
- Priv. Sig.: β (inverse temperature), γ (initial belief strength)

**Update rule (LLM generated):**

```text
E^i_s = C^i_{s−1} · RD_i + Σ_{j∈i neighbors} RD_j · C^j_{s−1}, in which RD_j = Degree of j / Sum of Degrees of all j and i (Methods, 'Weighted DeGroot model (W-DG)', Eq. 8; prediction P^i_s(C^i_s = 1) = 1 / (1 + exp(−β E^i_s)), Eq. 5)
```

**Social term (LLM generated):**

```text
Σ_{j∈i neighbors} RD_j · C^j_{s−1} in Eq. 8 (neighbors' previous-stage predictions C^j_{s−1} weighted by their relative degree centrality RD_j)
```

**Social parameter(s):** - W-DG: RD_j (relative degree centrality weight — not a free parameter but a structural social weighting) [S] - W-RL: θ (learning rate weighted by relative degree centrality of neighbor) [S]; α (learning rate from social prediction error) [S]  Fitted parameter values reported in Table 1 (means and SDs across participants for each dataset — see lines 692-716 above).

**Social parameter, fitted value:** - W-DG

**Comparison metric:** Bayesian Model Selection (BMS) using VBA toolbox — random-effects analysis based on free energy as lower bound for model evidence; exceedance probability (EP) used to identify best-fitting model.

**Fitting method:** Individual-level fit (each model fitted to individual participant choice behavior).

**Fitted data:** Choice behavior (binary predictions about bag identity).

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Partial |
| 2. Design good models | Yes |
| 3. Simulate, simulate, simulate | Yes |
| 4. Fit the parameters | Yes |
| 5. Check parameter recovery | No |
| 6. Check model recovery | Yes |
| 7. Fit real data and compare models | Yes |
| 8. Validate the winning model | Partial |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | Partial |

## Implementation level

**fMRI model type:** none

**Analysis type:** N/A (no neuroimaging analysis in this paper).

### Peak coordinates (MNI)

None recorded.

## Study methodology, limitations and future directions

**Field of study:** Behavioral economics / Economics, Neuroscience

**Method:** Behavioral (computational modeling of two existing behavioral datasets; no new data collection). One dataset (Jiang et al.) included fMRI but the current paper does not analyze neural data.

**Population:** healthy adults

**Sample size:** N=209 participants (re-analysis of Jiang et al., 2023), 40 games each, seven-person networks, 43 distinct networks in the dataset; one participant per network was scanned with fMRI in the original study, though the present paper models choice data only.

**Publication type:** preprint

**Preregistered:** Not reported.

**Code / repository:** not reported

**Limitations (from the paper):**

- The authors note: the paradigms used binary readouts (blue vs. yellow) which may make DG and RL indistinguishable at moderate learning rates
- real-world networks involve asynchronous updating not fully captured
- the order in which Choi et al. participants sampled neighbors was not recorded, requiring post-hoc assumptions
- working memory demands of DeGroot averaging may be unrealistic in large networks
- the study only considers two families of models.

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

- effect_size (MEDIUM — no standard ES reported; results presented as EP and regression contrasts in figures).

---

Study ID `a6775e847c8afacd3_s1` · [Open this study on the review website](../index.html#paper/benistant2025a)
