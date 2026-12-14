# Barnby et al. (2022), Study 1 of 2

**The computational relationship between reinforcement learning, social inference, and paranoia**

Barnby, J. M., Mehta, M. A., & Moutoussis, M. (2022). The computational relationship between reinforcement learning, social inference, and paranoia. *PLoS Computational Biology*, *18*(7), e1010326. https://doi.org/10.1371/journal.pcbi.1010326

2022 · peer-reviewed journal · [DOI: 10.1371/journal.pcbi.1010326](https://doi.org/10.1371/journal.pcbi.1010326)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 2

Studies in this paper: Study 1 · [Study 2](barnby2022b.md)

Tags: Wilson–Collins validated (simulation, parameter and model recovery, posterior predictive checks), preregistered, online, Healthy adults, Psychology

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** More paranoid participants began with stronger expectations that the partner intended to harm them, held those attributions rigidly when the partner's behavior reversed, and were more willing to revise attributions of self-interest instead. Paranoia resembles a prior about intent that resists disconfirmation rather than a general failure to learn from social evidence.

**Research question (LLM generated):** Whether paranoia is associated with how people form and revise attributions about a partner's intentions when the partner's behavior changes.

**Study focus (LLM generated):** Social inference under reversal: learning and revising attributions of a partner's harmful intent and self-interest, and its relation to paranoia

**Task description:** On each of 20 trials the participant's partner (an avatar, ex-post matched to a real other player) received 10 points and chose either to split them equally with the participant or to keep them. After every partner decision the participant moved two 0-100 sliders, initialized at 50, rating how much they believed the partner intended to reduce their bonus (harmful intent) and how much the partner intended to maximize their own earnings (self-interest); the partner's fair/unfair policy (80/20) reversed after trial 10.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Non-social task: world; reward outcome on chosen card. Social task: other (partner); partner's sharing/allocation decisions. |
| Target (learns about) | Non-social task: world; card reward contingencies. Social task: other (partner); partner's harmful intent and self-interest attributions (mental states/traits). |
| f, model | Bayesian belief updating (generic) |
| θ, parameters | pHI0, uHI0, pSI0, uSI0, uπ, w0, wHI, wSI, ηdg |
| θ, social parameter | pHI₀ |
| Y, fit to | choice behavior (non-social task); self-report ratings (harmful intent and self-interest attribution ratings on 0–100 scales; social task) |

## Computational level

**Players:** Single agent (participant), single target (computer-programmed partner in Dictator Game; no social agent in reversal learning task). N=693.

**Agent constellation:** Dyadic-interactive [medium confidence] (Study combines a non-social probabilistic reversal learning task (Individual; no agent involved) with a modified repeated-reversal Dictator Game in which participants infer a computer-programmed partner's harmful intent/self-interest from that partner's fixed allocation decisions; the partner does not respond to the participant's behavior, so the social component is one-directional (passive) observation/inference rather than live interactive exchange. Coded per the social component since it is the study's primary social-learning task; flagged because the single study_id spans two task types with different topologies.)

**Topic (LLM generated):** Mentalizing and social inference; Modulators and contexts of learning; Uncertainty and change; Intention and goal inference; Uncertainty and change

**Agent goal:**

- Inference: Inferring the partner's harmful intent (intention to reduce the participant's bonus) and self-interest (intention to maximize own earnings) from the sequence of split/keep allocations, and revising those attributions after the partner's policy reverses.

**Partner type:** human (Avatar partner in a Dictator game; the fair/unfair 80/20 policy was set by the experimenters, but participants themselves later acted as dictators and decisions were ex-post matched to real players so that participants could truthfully be told their partner's decisions were real.)

**Setting:** online

**Stimuli:** Abstract card symbols with probabilistic reward/loss outcomes (+10 or -5 points); avatars representing Dictator partner, monetary allocation decisions (split vs. keep 10 points), 0–100 rating scales for harmful intent and self-interest attributions.

### Main results and effect sizes

- The modified repeated reversal Dictator game (N = 693 non-clinical UK participants) had partners either split 10 points or keep them over 20 trials, with the partner's policy reversing after trial 10, and participants rating after each decision how much they believed the partner intended to reduce their bonus (harmful intent) and how much to maximize their own earnings (self-interest)
- Attributions tracked partner behavior: initially unfair partners drew higher harmful-intent and self-interest attributions (adjusted b = 0.43, 95% CI [0.31, 0.55] and b = 0.82, [0.72, 0.91]), and both attributions changed less when an initially unfair dictator became fair than when an initially fair one became unfair (HI b = -0.93, [-0.98, -0.89]; SI b = -1.20, [-1.25, -1.15])
- Paranoia was associated with higher harmful-intent attributions across the board (b = 0.10, [0.04, 0.16]) but not self-interest (b = -0.01, [-0.07, 0.03]), and with smaller change in harmful intent after the reversal (b = -0.05, [-0.08, -0.03]), with no equivalent interaction for self-interest
- Model comparison across original belief-based, extended belief-based and associative social attribution models selected an extended belief-based model in which participants weight harmful-intent and self-interest explanations of a partner's behavioral change through independent free parameters, rather than fixing them as in prior work; parameter recovery and posterior predictive simulation were both satisfactory
- Adjusting for age, sex, cognitive ability and initial partner behavior, paranoia was associated with stronger priors over harmful intent (b = 0.16, [0.09, 0.24]) and greater uncertainty over the partner's policy (b = 0.17, [0.10, 0.25]), and, contrary to the preregistered prediction, not with the reset-at-reversal parameter that would indicate general attributional fixity
- Instead paranoia was associated with greater sensitivity to explain behavioral change through self-interest (b = 0.15, [0.08, 0.22]) and not harmful intent, which the authors interpret as a hypersensitivity to counterfactual explanations that spares the harmful-intent belief rather than a general inflexibility
- Prior parameter relationships replicated by bootstrapped network analysis, including a positive association between the strength and uncertainty of harmful-intent priors (b = 0.19, [0.11, 0.26]) and a negative one for self-interest priors (b = -0.11, [-0.20, -0.03])

**Effect sizes:**

- adjusted b = 0.43, 95% CI [0.31, 0.55] and b = 0.82, [0.72, 0.91]; HI b = -0.93, [-0.98, -0.89]; SI b = -1.20, [-1.25, -1.15]; b = 0.10, [0.04, 0.16]; b = -0.01, [-0.07, 0.03]; b = -0.05, [-0.08, -0.03]; b = 0.16, [0.09, 0.24]; b = 0.17, [0.10, 0.25]; b = 0.15, [0.08, 0.22]; b = 0.19, [0.11, 0.26]; b = -0.11, [-0.20, -0.03]

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (partner/dictator) [social] |
| Source content | action/policy (sharing decisions) [social] |
| Target type | other (partner/dictator) [social] |
| Target content | state (mental state; harmful intent and self-interest attributions) [social] |

## Algorithmic level

**Winning model:** Extended Bayesian belief-based social attribution model, in which participants separately weight adjustments to harmful-intent and self-interest attributions following a change in partner behavior (parameters: w_HI, w_SI, general attributional rigidity eta_dg, uncertainty over partner policy u_pi, and priors pHI_0 and pSI_0). Fitted by MAP estimation with weak priors and compared by AICc against 7 associative and 5 other Bayesian-belief variants; winner additionally assessed with Concurrent Bayesian Modeling; parameter recovery and posterior predictive checks reported.

**Family:** Bayesian belief updating (generic)

**Family, as the paper names it (from the paper):** Q-learning

**Class:** - Non-social: Prediction error learning (reinforcement learning)
- Social: Belief updating (Bayesian social inference)

**MB / MF / Bayesian:** unclear

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- Non-social winning model:
- τ (decision temperature; inverse temperature in Softmax) — higher = noisier choices
- λ (learning rate) — single learning rate across task
- S (salience; Pearce-Hall weighting of absolute prediction error)
- φ (memory decay; decay of unchosen option values toward mean)
- ηpr (reset-at-reversal; degree Q-values reset toward mean at reversal point)
- Social winning model:
- pHI₀ [S] (strength of prior over harmful intent)
- uHI₀ [S] (uncertainty of prior over harmful intent)
- pSI₀ [S] (strength of prior over self-interest)
- uSI₀ [S] (uncertainty of prior over self-interest)
- uπ [S] (uncertainty over partner's policy; how consistently partner actions map to true intentions)
- w₀ [S] (policy-map intercept)
- wHI [S] (sensitivity to update harmful intent attributions from partner behavior)
- wSI [S] (sensitivity to update self-interest attributions from partner behavior)
- ηdg [S] (reset-at-reversal; degree beliefs reset toward prior after contingency change)

**Update rule (LLM generated):**

$$
p(HI, SI)^t = p(r; HI, SI) p(HI, SI)^{t-1} / \Sigma _{HI\prime , SI\prime } p(r; HI\prime , SI\prime ) p(HI\prime , SI\prime )^{t-1}
$$

**Social term (LLM generated):**

$$
p(HI)^{t=0} = Bin(HI; pHI0, uHI0, Nb), p(SI)^{t=0} = Bin(SI; pSI0, uSI0, Nb), p(HI, SI)^{t=0} = p(HI)^{t=0} p(SI)^{t=0}; \pi _{gen}(r = 0; HI, SI) = \sigma (w0 + [wHI \cdot  (HI - (Nb+1)/2)] + [wSI \cdot  (SI - (Nb+1)/2)]), \pi _{gen}(r = 0.5; HI, SI) = 1 - \pi _{gen}(r = 0; HI, SI)
$$

**Social parameter(s):** - pHI₀: Strength of prior belief about partner's harmful intent — higher values mean stronger initial expectations of harm - uπ: Uncertainty over partner's behavioral policy — captures how consistently partner's actions reflect their true intentions - wSI: Sensitivity to explain behavioral changes through self-interest attributions — higher values mean more likely to attribute partner behavior change to self-interest rather than harmful intent - wHI: Sensitivity to update harmful intent attributions following partner's behavioral changes

**Social parameter, fitted value:** pHI₀

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| Q-learning (core 3-param) | Q-learning | 3 | BIC/AIC |
| Q-learning + Pearce-Hall salience | Q-learning + Pearce-Hall | 3 | BIC/AIC |
| Q-learning + memory decay | Q-learning | 4 | BIC/AIC |
| Q-learning + lapse rate | Q-learning | 4 | BIC/AIC |
| Modified Pearce-Hall + reset-at-reversal (WINNING) | Q-learning + Pearce-Hall | 5 | BIC/AIC |
| Q-learning + dual learning rate | Q-learning | 4 | BIC/AIC |
| Win-Stay Lose-Switch | WSLS | 2 | BIC/AIC |
| Pure Pearce-Hall | Pearce-Hall | 3 | BIC/AIC |
| No-η Bayes-Belief | Bayesian belief updating | 7 | BIC/AIC/CBM exceedance probability |
| 1-η Bayes-Belief (WINNING) | Bayesian belief updating | 9 | BIC/AIC/CBM exceedance probability |
| 2-η Bayes-Belief | Bayesian belief updating | 10 | BIC/AIC/CBM exceedance probability |
| Associative social models (multiple variants) | Rescorla-Wagner / associative | varies | BIC/AIC |

**Comparison metric:** BIC, AIC (non-social task: MAP estimation with model comparison); Concurrent Bayesian Modeling (CBM; Piray et al., 2019) with exceedance probabilities and protected exceedance probabilities (social task). AICc with multi-model averaging for regression analyses.

**Fitting method:** individual-level-fit (MAP estimation with weak regularizing priors; simulated annealing followed by gradient descent for non-social; CBM hierarchical Bayesian for social)

**Fitted data:** choice behavior (non-social task); self-report ratings (harmful intent and self-interest attribution ratings on 0–100 scales; social task)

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
| 10. Report results transparently | Yes |

## Implementation level

**fMRI model type:** none

**Analysis type:** N/A

**Contrasts:**

- N/A (behavioral study only)

**Key regions:** N/A (no neuroimaging)

### Peak coordinates (MNI)

N/A (no neuroimaging)

## Study methodology, limitations and future directions

**Study design:** experiment (contingency reversal in a probabilistic reversal-learning task and a modified repeated-reversal Dictator game, with partner initially fair vs unfair)

**Field of study:** Psychology

**Method:** behavioral / online

**Population:** healthy adults (18–65)

**Sample size:** N=693 analyzed (66% female; ages 18-65; non-clinical online sample recruited via Prolific Academic, September 2020; 750 recruited at baseline, 54 lost at follow-up). SHARES PARTICIPANTS with the non-social reversal-learning row (_s2); 689 completed both and entered the joint analysis.

**Publication type:** peer-reviewed journal

**Preregistered:** Yes (https://aspredicted.org/57p5e.pdf for non-social task; https://aspredicted.org/ds9bf.pdf for social task; deviations noted)

**Role of modeling:** mediator / correlate (Pre-existing paranoia (measured, not manipulated) correlated with higher decision temperature, greater uncertainty over partner policy, stronger harmful-intent priors, and greater self-interest update sensitivity; non-social decision temperature also correlated with the social harmful-intent prior.)

**Code / repository:** not reported

**Limitations (from the paper):**

- While the similarity of constructs across different, ecologically valid tasks is a strength of our study, it also means we cannot directly compare behaviour in one task to another as they require different models/task content"
- "we use a non-clinical population, and it is unclear whether the parameter estimates derived from our models in those with higher pre-existing paranoia would exist in clinical populations"
- "we did not use varying volatility in our non-social task, keeping the same probabilistic environment with a single reversal. It may be that our single reversal meant participants had less time to build up expectations of contingency changes, despite not being told when the reversal might occur

**Future directions (from the paper):**

- Evidence to date is consistent with dopaminergic signaling being causally implicated in the basic computational processes underlying decision making and should also be tested to assess whether changes to dopamine signaling also underlies uncertainty about a social partner, and whether this added uncertainty mediates increases in harmful intent attributions.
- We predict dopamine potentiation will increase uncertainty over partner policies and the strength of priors over harmful intent, but not the strength of priors over self-interest.
- A way to remedy this would be to control for first- and second-order agency attributions, i.e., whether a partner was perceived to be 'real', or the inference that experimenters were intentionally trying to mislead the participant.
- We use a non-clinical population, and it is unclear whether the parameter estimates derived from our models in those with higher pre-existing paranoia would exist in clinical populations.
- We did not use varying volatility in our non-social task, keeping the same probabilistic environment with a single reversal
- it may be that our single reversal meant participants had less time to build up expectations of contingency changes.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: partly; target: partly; context: partly |
| Algorithmic | parametric; source+target |
| Neural | no imaging |

## Fields flagged low or medium confidence

- all_models_tested: MEDIUM — exact parameter counts for some social associative model variants not fully enumerated in main text (details in S1 Text supplement which was not separately accessible as a standalone file)
- model_params fitted values: MEDIUM — mean fitted parameter values not reported as a table for individual parameters; only regression estimates of associations with paranoia are provided. Some simulation parameter values reported in S11 Fig caption (e.g., for low paranoia: w₀ = -0.935, wHI = 0.102, wSI = 0.129; for high paranoia: w₀ = -1.174, wHI = 0.121, wSI = 0.158)

## Task figure

![Task figure](../task_figures/afd606b4dc8edcad1.jpg)

Automatically extracted from the paper PDF: the largest image on the page carrying the Figure 1 caption. Occasionally this is the wrong panel.

---

Study ID `afd606b4dc8edcad1_s1` · [Open this study on the review website](../index.html#paper/barnby2022a)
