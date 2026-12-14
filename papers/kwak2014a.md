# Kwak et al. (2014)

**Differential reward learning for self and others predicts self-reported altruism**

Kwak, Y., Pearson, J., & Huettel, S. A. (2014). Differential reward learning for self and others predicts self-reported altruism. *PLoS ONE*, *9*(9), e107621. https://doi.org/10.1371/journal.pone.0107621

2014 · peer-reviewed journal · [DOI: 10.1371/journal.pone.0107621](https://doi.org/10.1371/journal.pone.0107621)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 3

Tags: behavioral, Healthy adults, Neuroscience

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Participants learned the payoff structure for themselves and for a charity to different degrees, and the balance between the two, expressed as how much weight the fitted model gave each recipient, predicted how altruistic people said they were. Individual differences in generosity are visible in what a person implicitly attends to and learns about, not only in what they choose to give.

**Research question (LLM generated):** Whether people learn as readily about what benefits a charity as about what benefits themselves, and whether that difference tracks self-reported altruism.

**Study focus (LLM generated):** Prosocial reward learning -- how differential reward learning for self versus others (charity) predicts self-reported altruistic tendencies.

**Task description:** Participants chose from four card decks in a Social Gambling Task (modified Iowa Gambling Task) over 100 trials, where each card draw produced separate monetary payoffs for self and for a charity (Make-A-Wish foundation), with decks differing in their self/charity gain/loss structure in a 2x2 orthogonal design.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Self; own reward outcomes for self and charity on chosen deck |
| Target (learns about) | World (deck reward contingencies); other (charity reward contingencies) |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | α (self/charity weight), λ_S, λ_C, β |
| θ, social parameter | alpha |
| Y, fit to | Choice behavior |

## Computational level

**Players:** Single agent (participant), single target (charity foundation)

**Agent constellation:** Individual (Single participant chooses card decks affecting payoffs to self and a charity foundation; the charity is a passive recipient, not a live social agent or target that responds to the participant, so this is pure individual learning with socially-framed content.)

**Topic (LLM generated):** Affective, moral and prosocial learning; Prosocial and altruistic learning; Motivation and social value orientation

**Agent goal:**

- Prediction: Predicting the payoff each of the four decks will yield, learned separately for the self stream and the charity stream with distinct learning rates (lambda_S, lambda_C) driven by separate reward prediction errors.
- Evaluation: Combining the learned self value and charity value of each deck into a single option value via the weighting parameter alpha, which ranges from fully self-interested (alpha = 1) to fully charity-interested (alpha = 0).
- Action / policy: Choosing one of four card decks on each of 100 trials via a softmax over the combined option value.

**Partner type:** none (The beneficiary is a charitable foundation that receives real donations; there is no interacting social counterpart, agent or bot.)

**Setting:** lab

**Stimuli:** Card decks (4), monetary outcomes for self and charity, text-based feedback

### Main results and effect sizes

- Significant learning across blocks: main effect of block on Learning Index (F(6.18, 624.36) = 18.8, p < .001); linear contrast F(1,101) = 50.05, p < .001
- LI difference (charity minus self) correlated with HOQ altruism score (r = 0.33, p = .006) [in learners]
- LI_charity alone correlated with altruism (r = 0.33, p = .008)
- LI_self did not correlate with altruism (r = -0.012, p > .9)
- Model parameter alpha (self/charity weighting) correlated with HOQ altruism (r = -0.29, p = .017)
- Alpha correlated with LI_self (r = 0.38, p = .002) and LI_charity (r = -0.32, p = .01)
- LI_charity correlated with HOQ selfishness (r = -0.31, p = .011)
- Charity goal influence on decision correlated with LI difference (r = 0.387, p < .0001)
- Happiness rating difference correlated with LI difference (r = 0.241, p = .015)
- No relationship between BAS/TEPS and learning indices (all p > .1)
- No significant correlation between LI difference and IRI empathy (not significant)
- Model 1 (full model) was preferred by AIC in 57/102 subjects overall, and 54/66 learners

**Effect sizes:**

- Significant learning across blocks: main effect of block on Learning Index (F(6.18, 624.36) = 18.8, p < .001); linear contrast F(1,101) = 50.05, p < .001
- LI difference (charity minus self) correlated with HOQ altruism score (r = 0.33, p = .006) [in learners]
- LI_charity alone correlated with altruism (r = 0.33, p = .008)
- LI_self did not correlate with altruism (r = -0.012, p > .9)
- Model parameter alpha (self/charity weighting) correlated with HOQ altruism (r = -0.29, p = .017)
- Alpha correlated with LI_self (r = 0.38, p = .002) and LI_charity (r = -0.32, p = .01)
- LI_charity correlated with HOQ selfishness (r = -0.31, p = .011)
- Charity goal influence on decision correlated with LI difference (r = 0.387, p < .0001)
- Happiness rating difference correlated with LI difference (r = 0.241, p = .015)
- No relationship between BAS/TEPS and learning indices (all p > .1)
- No significant correlation between LI difference and IRI empathy (not significant)
- Model 1 (full model) was preferred by AIC in 57/102 subjects overall, and 54/66 learners

### Source and target

| Role | Coded value |
|---|---|
| Source type | self [non-social] |
| Source content | outcomes (monetary rewards for self and charity) [non-social] |
| Target type | world (deck reward contingencies for self) [non-social] |
| Target content | outcomes (deck expected values) [non-social] |

## Algorithmic level

**Winning model:** RW with self/charity weighting (alpha, lambda_S, lambda_C, beta); V_ij = alpha * Q_S + (1-alpha) * Q_C, softmax choice rule. 4 parameters.

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Rescorla-Wagner

**Class:** Prediction error learning

**MB / MF / Bayesian:** MF

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- alpha (self/charity reward sensitivity): alpha = 1 purely selfish, alpha = 0 purely charitable. Mean = 0.54 +/- 0.35 (total sample). [S]
- lambda_S (learning rate for self): Mean = 0.29 +/- 0.35 (total)
- lambda_C (learning rate for charity): Mean = 0.28 +/- 0.37 (total)
- beta (greediness/inverse temperature): Mean = 0.08 +/- 0.03 (total)

**Update rule (LLM generated):**

$$
QS_{ij} = QS_i(j-1) + \lambda _S (RS_j - QS_i(j-1))
$$

**Social term (LLM generated):**

$$
V_{ij} = \alpha QS_{ij} + (1 - \alpha )QC_{ij}
$$

**Social parameter(s):** alpha -- relative weighting of self vs. charity rewards in deck valuation. Lower alpha = greater weighting of charitable outcomes. [S]

**Social parameter, fitted value:** alpha = 0.54

### Model comparison

- 1. Model 1 (full): V = alpha*Q_S + (1-alpha)*Q_C with separate learning rates lambda_S, lambda_C, plus alpha and beta. n_params = 4. Metric: AIC.
- 2. Model 2 (self-only): Q updated by self reward only, with single learning rate and beta. n_params = 2. Metric: AIC.
- 3. Model 3 (charity-only): Q updated by charity reward only, with single learning rate and beta. n_params = 2. Metric: AIC.

**Comparison metric:** AIC (Akaike Information Criterion)

**Fitting method:** Individual-level fit (MLE via MATLAB fmincon constrained optimization for each subject)

**Fitted data:** Choice behavior

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | Partial |
| 3. Simulate, simulate, simulate | No |
| 4. Fit the parameters | Yes |
| 5. Check parameter recovery | No |
| 6. Check model recovery | No |
| 7. Fit real data and compare models | Yes |
| 8. Validate the winning model | Partial |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | Partial |

## Study methodology, limitations and future directions

**Study design:** experiment (card-deck reward contingencies orthogonally structured for self vs charity (2x2 gain/loss decks))

**Field of study:** Neuroscience

**Method:** Behavioral

**Population:** healthy adults (18–36)

**Sample size:** N = 102 (44 men, 59 women; age range 18-36, M = 23, SD = 4); 1 excluded from original 103 for choosing same deck on all trials. Subgroups: Learning All (N=36), Learning Self (N=12), Learning Charity (N=7), Anti-Learning (N=11), Non-Learning (N=36).

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Role of modeling:** mediator / correlate (The relative self-vs-charity weighting parameter alpha and greater charity-relative-to-self learning correlated with self-reported altruism (HOQ), such that more altruistic participants showed relatively better learning for charity rewards.)

**Code / repository:** not reported

**Limitations (from the paper):**

- Results only show association between altruistic tendencies and pro-social reward learning, cannot determine causal direction
- correlation may be driven by mediating factors such as desire to appear altruistic in self-report
- choices on decks may reflect preference rather than learning per se
- some participants may have had accurate knowledge about deck contingencies but chose not to adjust behavior based on that information.

**Future directions (from the paper):**

- The results only show an association between altruistic tendencies and pro-social reward learning
- thus, we cannot determine whether altruistic tendencies drive pro-social learning or the learning results in altruistic tendencies.
- It is worth noting however that the choices on decks may not necessarily reflect learning per se, but perhaps a preference toward the particular deck, a possibility we cannot exclude.
- Implicit measures of reward learning and preference may be more sensitive than explicit measures, both for predicting future choices and for probing psychiatric disorders associated with social dysfunction.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: none; target: partly; context: partly |
| Algorithmic | parametric; source+target |
| Neural | no imaging |

## Fields flagged low or medium confidence

- social_param confidence: HIGH (directly stated)
- learning_mode target_type "social": MEDIUM -- charity is treated as a social other but it is an institution, not a person
- ecological_validity: MEDIUM -- judgment call on how "social" charitable giving is

---

Study ID `a768d7510f53e8a45_s1` · [Open this study on the review website](../index.html#paper/kwak2014a)
