# Benistant et al. (2025), Study 2 of 2

**Computational learning mechanisms of information propagating in social networks**

Benistant, J., Soltani, A., Moisan, F., & Dreher, J.-C. (2025). *Computational learning mechanisms of information propagating in social networks* [Preprint]. SSRN. https://papers.ssrn.com/sol3/papers.cfm?abstract_id=5406106

2025 · preprint

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 1

Studies in this paper: [Study 1](benistant2025a.md) · Study 2

Tags: Wilson–Collins validated (simulation, parameter and model recovery, posterior predictive checks), preprint, fMRI · neural, Healthy adults, Behavioral economics / Economics, Neuroscience

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** With free choice of whom to inspect and across several network topologies, an averaging rule again fit best, but the simple version that weighs all neighbors equally beat the connectivity-weighted version that won under fixed presentation order. Which social aggregation rule people appear to use is not a fixed property of the person but shifts with the structure of the network and with how information is encountered, and simulations indicated that averaging rules also outperform error-driven updating in reaching accurate consensus.

**Research question (LLM generated):** Whether the same averaging account of network belief updating holds when people choose for themselves which neighbors to consult and when network structure varies.

**Study focus (LLM generated):** Social learning in networks: DeGroot averaging versus sequential error-driven learning under self-directed neighbor sampling and varying network topology

**Task description:** Forty participants occupied positions in a social network and had to guess which of two bags of colored marbles had been selected after receiving a private signal and making an initial guess; each group was assigned to one of four network structures (Erdos-Renyi, Royal Family, Random Geometric Graph, Stochastic Block) differing in homophily and centralization. Across eleven subsequent stages they could freely choose the order in which to inspect their neighbors' previous predictions and revise their own guess, playing six rounds with network positions reshuffled between rounds.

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

**Agent constellation:** Network

**Topic (LLM generated):** Advice, instruction and communicated information; Norms, conformity and collective influence; Groups, identity and social structure; Learning strategies, modalities and selection; Social cue integration; Social transmission and cascades; Collective decision-making; Social networks; Active versus passive learning

**Agent goal:**

- Inference: Inferring which of two bags of colored marbles was selected, by combining a private signal with freely sampled neighbors' previous guesses over eleven revision stages.
- Action / policy: Choosing which neighbor's prediction to inspect next and in what order, a sampling policy that the authors model with random, degree-descending and degree-ascending RL variants because the true order was not recorded.

**Partner type:** human (Thirty-nine other human participants occupying positions in the same 40-person network, with positions reshuffled between rounds.)

**Setting:** lab

**Stimuli:** Colored marbles (blue/yellow or green/red), binary predictions, network topology visualizations.

### Main results and effect sizes

- The second dataset is Choi et al. (2023): 40 participants per network across four topologies chosen to vary in homophily and centralization (Erdos-Renyi, Royal Family, Random Geometric Graph and Stochastic Block), playing six rounds of a twelve-stage version of the same marble-bag task with positions reshuffled each round, and crucially free to sample their neighbors' guesses in whatever order they chose
- Because sampling order was not recorded, three reinforcement-learning variants were fitted for each family, assuming random order, descending order by degree centrality or ascending order, giving nine models in total
- The naive DeGroot model fit best overall, with a substantial fraction of participants better explained by weighted DeGroot or by weighted reinforcement-learning variants, and model recovery again confirmed identifiability
- Network topology shaped which model applied: naive DeGroot fit best in every structure except the Royal Family network, where weighted DeGroot won, which the authors attribute to that network's few highly connected hubs making it optimal to overweight central nodes
- Topology also shaped how participants sampled: the descending variant of the reinforcement-learning model fit more participants in the Royal Family and Stochastic Block networks while the ascending variant fit more in the Erdos-Renyi and Random Geometric Graph networks, so in networks with hubs or distinct communities people start from more connected neighbors and otherwise start from less connected ones
- Simulations (1,036,800 observations) showed the naive reinforcement-learning model was outperformed on both accuracy and consensus by the DeGroot models and by weighted reinforcement learning, though naive DeGroot beat only the ascending weighted RL variant on consensus, confirming that sampling order materially affects performance under a reinforcement-learning strategy; in Royal Family networks specifically, naive DeGroot produced the lowest accuracy but the highest consensus
- Varying network size (10 to 50 nodes) raised accuracy and lowered consensus, and raising edge density (mean degree 3 to 8) improved both, but neither effect differed significantly across the eight social-learning models, so size and density act independently of the learning rule while topology does not
- A theoretical analysis reconciles the two model families: there is a minimum-difference learning rate at which reinforcement-learning weights approximate DeGroot averaging, it decreases with the number of neighbors as a power law, and outside it low learning rates (alpha < 0.1) produce a primacy effect and high ones (alpha > 0.4) a recency effect; consistent with this, plotting the difference in model-fit frequency against the fitted learning rate produced an inverted U, with DeGroot fitting best exactly for participants with intermediate learning rates
- The authors note this means current binary-readout paradigms may be unable to distinguish the two accounts for a wide range of learning rates, and that DeGroot-like integration should be encouraged if consensus is the goal

**Effect sizes:**

- alpha < 0.1; alpha > 0.4

### Source and target

| Role | Coded value |
|---|---|
| Source type | others (network neighbors) [social] |
| Source content | action/policy (neighbors' binary predictions about bag identity) [social] |
| Target type | world (true state — which bag was selected) [non-social] |
| Target content | state (world state — bag identity) [non-social] |

## Algorithmic level

**Winning model:** Naive DeGroot (N-DG): equal-weight average of the participant's own and all neighbors' previous predictions. Best overall among NINE models (Private Signal plus N-DG, W-DG and six RL variants crossing naive/weighted with three assumed neighbor-visit orders: random, descending and ascending degree centrality). Per-topology: N-DG wins in ER, RGG and SB networks; W-DG wins in the Royal Family network. Descending-order RL variants fit more individuals in RF and SB, ascending-order variants in ER and RGG. Model recovery confirmed identifiability.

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

$$
E^i_s = (C^i_{s-1} + \Sigma _{j\in i neighbors} C^j_{s-1}) / (N_i + 1)
$$

**Social term (LLM generated):**

```text
Σ_{j∈i neighbors} C^j_{s−1} in Eq. 4 (unweighted sum of neighbors' predictions at the end of stage s−1)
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

**Method:** fMRI / behavioral

**Population:** healthy adults

**Sample size:** N=40 participants per network across four network structures - Erdos-Renyi, Royal Family, Random Geometric Graph and Stochastic Block (re-analysis of Choi et al., 2023; approximately 160 participants in total, but the manuscript never states an explicit combined N - flag in cannot_find). Six rounds of a twelve-stage game each.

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
| Algorithmic | N/A; source+target |
| Neural | no imaging |

## Fields flagged low or medium confidence

- effect_size (MEDIUM — no standard ES reported; results presented as EP and regression contrasts in figures).

---

Study ID `a6775e847c8afacd3_s2` · [Open this study on the review website](../index.html#paper/benistant2025b)
