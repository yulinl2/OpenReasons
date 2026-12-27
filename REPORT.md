# OpenReasons — historical pipeline evidence report

> **Auto-generated** from the live pipeline by `report/build_report.py`. Every figure below is computed from the same code paths `make pipeline` runs — do not edit by hand; run `make report` to regenerate. A CI gate fails if this file is stale.

OpenReasons is primarily a claim/document decomposition and source-linked formal encoding instrument (owner scope, 2026-10-16); the separate OpenPriors programme studies novelty, provenance and reconstructability. This report preserves the historical structural-matching pipeline, candidate judgments and numerical controls. CI verifies declared implementation invariants, not scientific novelty, mathematical truth or semantic completeness.

At a glance: **5 literatures**, **12 results**, **40 cross-domain analogies**, **7 judged conjectures**, **0 current research directions**, **4 archived directions**, over a unified graph of **215 nodes / 517 edges**.

## 1. Encoded literatures

| Field | Results | Mean structural residual | Largest structural residual (score) |
|---|---|---|---|
| Conformal prediction | 4 | 0.734 | `importance_weighting` (1.000) |
| Optimization | 2 | 0.700 | `banach_contraction` (1.000) |
| Learning theory | 2 | 0.643 | `vc_generalization` (1.000) |
| Concentration | 2 | 0.643 | `mcdiarmid_concentration` (1.000) |
| Online learning | 2 | 0.643 | `online_gradient_descent` (1.000) |

*Historical score named novelty = 1 − best-prior structural coverage, not a validated scientific novelty measure (a prior must be no larger than the result it covers, so a descendant can't 'explain away' its ancestor).*

## 2. Reasoning lineage

Candidate links between encoded results, computed from grounded structure alone (no citation metadata) — objects are results, the relation is *extends*, attributes are the structural residual; historical descent is not established:

- **Conformal prediction**: `weighted_conformal` → `arxiv-2006.06138-main` (novelty 0.222)
- **Conformal prediction**: `split_conformal` → `weighted_conformal` (novelty 0.714)
- **Optimization**: `banach_contraction` → `gd_strong_convexity` (novelty 0.400)
- **Learning theory**: `vc_generalization` → `margin_generalization` (novelty 0.286)
- **Concentration**: `mcdiarmid_concentration` → `bernstein_concentration` (novelty 0.286)
- **Online learning**: `online_gradient_descent` → `online_strong_convexity` (novelty 0.286)

## 3. Cross-domain analogies

Discovered by the structure-mapping engine with **roles read from CAUSE structure, unsupervised** within the supplied encodings — the chosen CAUSE labels are prior structure. Each edge aligns a structural-property/guarantee pair across two literatures:

| A | B | SME score | correspondences |
|---|---|---|---|
| `margin_generalization` | `bernstein_concentration` | 17.0 | the_bound↔the_bound; the_class↔the_func; the_dim↔the_inputs (+3 more) |
| `margin_generalization` | `online_strong_convexity` | 17.0 | the_bound↔the_bound; the_class↔the_losses; the_dim↔the_horizon (+3 more) |
| `bernstein_concentration` | `online_strong_convexity` | 17.0 | the_bound↔the_bound; the_dev↔the_gap; the_func↔the_losses (+3 more) |
| `gd_strong_convexity` | `margin_generalization` | 12.0 | kappa↔the_dim; the_bound↔the_class; the_map↔the_risk (+2 more) |
| `gd_strong_convexity` | `vc_generalization` | 12.0 | kappa↔the_dim; the_bound↔the_class; the_map↔the_risk (+2 more) |
| `gd_strong_convexity` | `bernstein_concentration` | 12.0 | kappa↔the_inputs; the_bound↔the_func; the_map↔the_seq (+2 more) |
| `gd_strong_convexity` | `mcdiarmid_concentration` | 12.0 | kappa↔the_inputs; the_bound↔the_func; the_map↔the_seq (+2 more) |
| `gd_strong_convexity` | `online_gradient_descent` | 12.0 | kappa↔the_horizon; the_bound↔the_losses; the_map↔the_play (+2 more) |
| `gd_strong_convexity` | `online_strong_convexity` | 12.0 | kappa↔the_horizon; the_bound↔the_losses; the_map↔the_play (+2 more) |
| `margin_generalization` | `mcdiarmid_concentration` | 12.0 | the_bound↔the_bound; the_class↔the_func; the_dim↔the_inputs (+2 more) |
| `vc_generalization` | `bernstein_concentration` | 12.0 | the_bound↔the_bound; the_class↔the_func; the_dim↔the_inputs (+2 more) |
| `vc_generalization` | `mcdiarmid_concentration` | 12.0 | the_bound↔the_bound; the_class↔the_func; the_dim↔the_inputs (+2 more) |

*(showing the 12 highest-scoring of 40 analogies.)*

## 4. Discovered structural roles

The role each functor plays is *discovered* from its position in the `CAUSE` glue (premise vs. conclusion, arity), not declared. The shared **`PC::2`** (structural-property) role is what makes the four fields analogous:

| Functor | Role |
|---|---|
| `BOUNDED_DIFFERENCES` | `ROLE::P::2` |
| `BOUNDED_GRADIENTS` | `ROLE::P::2` |
| `BOUNDED_MARTINGALE` | `ROLE::PC::2` |
| `CONCENTRATION` | `ROLE::C::2` |
| `CONTRACTION` | `ROLE::PC::2` |
| `COVERAGE` | `ROLE::C::2` |
| `CURVATURE_BOUND` | `ROLE::P::2` |
| `EXCHANGEABLE` | `ROLE::P::1` |
| `FINITE_VC` | `ROLE::P::2` |
| `GENERALIZATION` | `ROLE::C::2` |
| `LIKELIHOOD_RATIO` | `ROLE::P::3` |
| `LINEAR_CONVERGENCE` | `ROLE::C::2` |
| `MARGIN_BOUND` | `ROLE::P::2` |
| `NO_REGRET` | `ROLE::PC::2` |
| `STRONG_CONVEXITY_BOUND` | `ROLE::P::2` |
| `SUBLINEAR_REGRET` | `ROLE::C::2` |
| `UNIFORM_CONVERGENCE` | `ROLE::PC::2` |
| `VARIANCE_BOUND` | `ROLE::P::2` |
| `WEIGHTED_EXCHANGEABLE` | `ROLE::PC::2` |

## 5. Conjectures and verdicts

Candidate inferences projected across an analogy (Epic P), then judged by an in-session sub-agent behind a deterministic grounding gate (Epic Q):

- **C1** — _plausible_: The conformal prediction/calibration procedure has a fixed point in the sense of a self-consistent prediction set.
  - reasoning: Full (transductive) conformal prediction is genuinely a self-consistency construction: a candidate label y is included in the set iff augmenting the data with (x,y) and recomputing nonconformity scores leaves y non-extreme, which is exactly a fixed-point/consistency condition on the augmented empirical distribution. The analogy is more an apt re-description than a Banach contraction, however, since conformal's self-consistency is a thresholding condition, not the unique attractor of an iterated kappa-Lipschitz map, and uniqueness/contraction need not hold. So the projected fixed point lands on a real existing structure but the mechanism (contraction with kappa<1) does not transfer.
- **C2** — _uncertain_: An importance/likelihood-ratio reweighting between distributions underlies control of a contraction map's modulus.
  - reasoning: There is a legitimate but narrow correspondence: in Markov-chain and MDP theory the contraction modulus of the transition/Bellman operator is governed by overlap between distributions, and change-of-measure / Radon-Nikodym (likelihood-ratio) bounds appear in concentrability coefficients and Dobrushin/Doeblin coupling conditions that yield geometric contraction. But generic Banach contraction (e.g., gradient descent on a strongly convex smooth function, kappa=1-mu/L) has a modulus set by curvature/conditioning with no reweighting structure at all, so the projection is false as a general claim. It is a real phenomenon in distribution-coupling settings and a non-sequitur elsewhere, hence genuinely interesting only when restricted.
- **C3** — _implausible_: A finite-capacity / complexity-control premise underlies weighted exchangeability and hence conformal coverage.
  - reasoning: This conflates two unrelated mechanisms: conformal coverage follows from the symmetry/exchangeability of the rank statistic and holds in finite samples for ANY (even infinite-capacity or adversarially complex) score function, with no VC or capacity assumption whatsoever — that distribution-free property is conformal's defining selling point. Weighted exchangeability (Tibshirani et al.) is an algebraic property of the joint law under reweighting, not a uniform-convergence condition, so finite VC dimension is neither necessary nor sufficient for it. The structure-mapping put capacity control in the slot of the property that earns the guarantee, but in conformal the guarantee is earned by exchangeability instead, so the projection is largely spurious.
- **C4** — _uncertain_: The ERM / uniform-convergence operator has a fixed point.
  - reasoning: Uniform convergence is a concentration statement (sup over a class of |empirical - true risk|), not an operator with a domain mapped to itself, so fixed point is not even type-correct for it. There is a real but different sense in which the projection lands: many learning algorithms ARE fixed-point iterations — gradient descent/EM/self-consistent estimating equations converge to a stationary point of the empirical risk, and population risk minimizers satisfy first-order fixed-point conditions. So the conjecture is false as literally about the uniform-convergence operator but points at a true adjacent fact about risk-minimization dynamics.
- **C5** — _uncertain_: The no-regret online play has a fixed point - a limit object the play converges to.
  - reasoning: The Banach projection invents a unique attracting fixed point for the iterates of no-regret play, and as a general claim this is false: no-regret guarantees control time-averaged loss, not iterate convergence, and last-iterate behavior of OGD/FTRL in games generically cycles or diverges (zero-sum bilinear games being the canonical counterexample). What actually converges is a different object: the empirical distribution of play converges to the set of coarse correlated equilibria (a set, not a Banach fixed point), and in single-objective OCO the averaged iterate converges to the minimizer via online-to-batch. However, in restricted regimes the projection is literally correct: for strongly monotone games or a fixed strongly convex loss, the OGD update operator is a genuine contraction and its Banach fixed point (the equilibrium/minimizer) attracts the last iterate. So the conjecture is a real phenomenon under curvature/monotonicity assumptions but conflates averaged-play limit sets with contraction fixed points in general.
- **C6** — _plausible_: The weighted conformal calibration procedure is a no-regret play: bounded loss gradients over the reweighted calibration data drive no-regret behavior of the calibration/test procedure.
  - reasoning: This projection lands almost exactly on adaptive conformal inference: Gibbs and Candes recast conformal calibration under distribution shift as an online (sub)gradient descent on the pinball/quantile loss, where the gradient is bounded by max(alpha, 1-alpha), and it is precisely this bounded-gradient structure that yields regret bounds and long-run coverage guarantees without exchangeability. Subsequent work makes the no-regret framing explicit, treating online conformal as an OCO problem with regret and dynamic-regret guarantees. The engine's causal skeleton CAUSE(bounded gradients, no regret) is the correct OGD mechanism transplanted to the correct neighboring literature. The main defect is in the bindings: the target paper (Lei & Candes 2020) is a batch procedure, and the likelihood-ratio weights are fixed density ratios, not learned iterates achieving regret - the true no-regret object is the adaptively updated quantile/coverage level, not the_weights. So the specific instantiation is type-loose, but the claim it points at is established mathematics.
- **C7** — _uncertain_: A curvature (strong-convexity) bound causes the offline gradient-descent map to behave as a no-regret play with modulus kappa.
  - reasoning: The statement is type-incorrect as written: 'no-regret' is a property of a sequential player facing a stream of adversarial losses, not of a fixed offline gradient-descent map, so NO_REGRET(the_map, kappa) does not parse as a theorem. But the causal skeleton points at a true and well-known correspondence: strong convexity (a curvature bound with modulus kappa) simultaneously makes online gradient descent achieve O(log T) regret and makes the offline GD map a kappa-dependent contraction with linear convergence - the same curvature quantity drives both, and online-to-batch conversion turns the log-regret bound into an O(log T / T) batch convergence rate. Read charitably, the conjecture is the regret-to-convergence bridge with the wrong type on the conclusion; read literally, it attributes a regret property to a deterministic operator. The modulus kappa is genuinely the shared parameter, which is why this projection half-lands.

## 6. Research directions: current scope and history

No reviewed active research launch follows from the historical discovery verdicts. Original proposals and numerical controls remain archived; successor questions are unresolved candidates only.

### C2 — archived (old_scalar_identification_refuted)
- **Current scope**: Same d, mu, gamma and chi-square give opposite contraction status; five-chain sweep is restricted. Scalar mismatch alone does not identify the modulus or contraction status. Bounds with additional operator premises are not refuted.
- **Unresolved successor (not dispatch)**: Which operator/projection and density geometry assumptions identify or sharply bound the weighted Bellman contraction modulus beyond a scalar mismatch? Require operator information and independently justified assumptions before a discriminating test.
- **Historical precise statement**: In Markov-chain/MDP settings, the contraction modulus of a Markovian operator is controlled by a likelihood-ratio/change-of-measure quantity: Dobrushin's ergodic coefficient and Doeblin's minorization condition (P(x,.) >= beta*nu(.)) yield geometric contraction with modulus (1-beta) in total variation, and in approximate dynamic programming the L2(mu)-contraction modulus of the projected Bellman operator is governed by concentrability coefficients C = sup ||d(P^pi rho)/d mu||_inf, i.e. a sup of Radon-Nikodym derivatives between the visitation distribution and the sampling distribution mu.
- **Historical open question**: Is there a sharp, non-trivial CHARACTERIZATION (not just an upper bound) of the L2(mu) contraction modulus of the projected Bellman operator Pi_mu T^pi in terms of a likelihood-ratio functional -- i.e. does the modulus equal (or is two-sided-bounded by) gamma times a measure of mismatch between mu and the discounted visitation distribution d^pi, rather than the loose sup-norm concentrability C that can be infinite even when the operator is contractive?
- **Historical next step (not active)**: Attempt to prove a two-sided bound gamma * f(mu, d^pi) <= ||Pi_mu T^pi||_{L2(mu) Lip} <= gamma * g(mu, d^pi), where f,g are explicit divergence-like functionals (e.g. chi-square divergence chi^2(d^pi||mu) or a spectral mismatch ratio lambda_max(Sigma_{d^pi}/Sigma_mu)) of the Radon-Nikodym derivative d(d^pi)/dmu; test tightness numerically on small finite MDPs (random chains, ~20 states) by comparing the empirically estimated operator Lipschitz modulus against the candidate functionals across a sweep of sampling distributions mu.

### C4 — archived (historical_control_not_scientific_progress)
- **Current scope**: Gaussian-mixture EM finite-grid bound is a known-result reproduction, not an independent uniform-convergence theorem.
- **Unresolved successor (not dispatch)**: Identify a genuinely weaker operator-class stability/complexity condition with independent prior-art and perturbation comparison.
- **Historical precise statement**: The 'fixed point' core is type-correct not for the uniform-convergence statement itself but for the empirical-risk MINIMIZER: many M-estimators are defined by an estimating-equation/self-consistency fixed point, T_n(theta) = theta where T_n is the empirical map (e.g. the EM operator, the Newton/gradient map of a smooth empirical objective, or the proximal/contraction map of a regularized problem), and uniform convergence is what transfers properties of the population fixed point theta* (T(theta*)=theta*) to the empirical fixed point theta_n.
- **Historical open question**: Can uniform-convergence rates be packaged as a quantitative perturbation bound on fixed points: given that the empirical operator T_n is uniformly close to the population operator T (sup ||T_n - T|| <= eps_n with high probability) and T is a local contraction with modulus kappa<1 near theta*, does ||theta_n - theta*|| <= eps_n/(1-kappa) hold with the SAME high probability, and what is the weakest uniform-convergence/stability condition on the operator class {T_theta} (as opposed to the loss class) that yields it?
- **Historical next step (not active)**: Prove a 'fixed-point uniform convergence' theorem: define the operator class F = {theta -> grad_theta ell(.,theta)} or the EM map, bound its Rademacher complexity / establish a uniform ||T_n - T||_inf <= eps_n bound, and combine with Banach perturbation (||theta_n-theta*|| <= eps_n/(1-kappa)) to get a finite-sample fixed-point error; instantiate concretely for Gaussian-mixture EM to recover the Balakrishnan-Wainwright-Yu rate purely from an operator-class uniform-convergence argument, then identify whether operator-class complexity can be strictly smaller than loss-class complexity.

### C5 — archived (historical_control_not_scientific_progress)
- **Current scope**: Deterministic recurrence and phase-grid controls do not identify general constrained active-face spectral necessity or sufficiency.
- **Unresolved successor (not dispatch)**: Under explicitly identified active-face/regularity conditions, obtain a necessary/sufficient local convergence criterion or a counterexample not implied by existing recurrence formulas.
- **Historical precise statement**: The type-correct core of C5 is a regime dichotomy for the limit objects of no-regret play. In multi-agent settings, the guaranteed limit object of no-regret dynamics is set-valued and statistical: the empirical distribution of joint play converges to the set of coarse correlated equilibria; there is in general no attracting fixed point of the iterates, and for bilinear zero-sum games the last iterate of vanilla OGD provably cycles or diverges (Poincare recurrence). The skolem fixed point becomes a real object exactly when the game operator F is mu-strongly monotone and L-Lipschitz: then for step size eta < 2*mu/L^2 the OGD update z -> z - eta*F(z) is a Banach contraction with modulus sqrt(1 - 2*eta*mu + eta^2*L^2) < 1, and the unique Nash equilibrium is its fixed point, attracting the last iterate geometrically. Between these poles (merely monotone operators, constrained sets, non-monotone games) the behavior of the vanilla last iterate is governed by the spectrum of the Jacobian I - eta*DF(z*) at equilibrium: eigenvalues inside the unit disk give local contraction, eigenvalues on the unit circle give rotation/recurrence. The sharpened claim is therefore: 'no-regret play has an attracting fixed point iff the linearized OGD map at equilibrium is a local contraction, with strong monotonicity as the global sufficient condition; otherwise the correct limit object is the CCE set of averaged play.' The research direction is to characterize the phase boundary between these regimes, especially under constraints and in non-monotone games, where neither pole applies cleanly.
- **Historical open question**: For vanilla fixed-step projected OGD on a constrained game with a monotone-but-not-strongly-monotone (or locally non-monotone) operator, characterize exactly - in terms of the spectrum of the projected linearization at equilibrium and the geometry of the active constraint face - when the last iterate converges for all initializations versus enters recurrence. In particular: is spectral radius strictly less than 1 of the projected Jacobian I - eta*DF(z*) restricted to the tangent cone both necessary and sufficient for local last-iterate convergence, and does constraint projection ever convert a recurrent unconstrained dynamic into a convergent one at positive measure of initializations?
- **Historical next step (not active)**: A pure-numpy sweep on parametrized two-player quadratic games: operator F(z) = (mu*I + gamma*S)z + b with S skew-symmetric, sweeping mu in [0, 1] (strong-monotonicity dial) and gamma (rotation dial), plus box constraints toggled on/off. For each (mu, gamma, eta) cell, run vanilla projected OGD from random initializations, record last-iterate distance to equilibrium and averaged-play distance to the CCE set, and separately compute the spectral radius of the (projected) linearized map. Plot the empirical convergence/cycling phase diagram against the predicted spectral-radius-equals-1 curve; the interesting cells are constrained ones where the active face changes the effective Jacobian. This directly mirrors the C2 finite-MDP sweep in scale: a few hundred lines, minutes of compute, and it either confirms or breaks the necessity direction of the conjectured spectral characterization.

### C7 — archived (historical_control_not_scientific_progress)
- **Current scope**: Closed-form recurrences illustrate known rates; neither parameter-free algorithm nor robustness lower bound tested.
- **Unresolved successor (not dispatch)**: Determine an actual parameter-free algorithm/lower-bound tradeoff under explicitly specified adversarial and eventually fixed-loss regimes.
- **Historical precise statement**: The type-correct core of C7 is that a single curvature modulus mu (equivalently condition number kappa = L/mu) simultaneously drives two theorems of different type, connected by a lossy bridge. Online: OGD with step 1/(mu*t) on any adversarial sequence of mu-strongly-convex losses has regret at most (G^2/(2*mu))(1 + log T) (Hazan-Agarwal-Kale), and this log T is tight. Offline: the fixed map x -> x - eta*grad f(x) on a single mu-strongly-convex, L-smooth f with eta <= 1/L is a (1 - mu*eta)-contraction, giving geometric last-iterate convergence. Online-to-batch conversion transports the first to the second but only up to O(log T / T) suboptimality of the averaged iterate - exponentially weaker than the contraction rate - so the analogy engine's CAUSE arrow is correct about the shared modulus but wrong to suggest the regimes are equivalent: adversarial regret provably cannot certify geometric convergence. The sharpened program is to quantify the interpolation between the two poles: for loss sequences that are all mu-strongly convex with minimizers drifting with path length P_T, the last iterate of constant-step OGD tracks at a rate 'geometric contraction plus kappa-dependent drift term,' recovering linear convergence when P_T = 0 and dynamic-regret behavior when P_T grows. The open frontier is whether one parameter-free algorithm can sit at both poles simultaneously without knowing which regime it is in.
- **Historical open question**: Does there exist a single parameter-free online algorithm that, on any adversarial sequence of mu-strongly-convex losses (mu unknown), guarantees O((G^2/mu) log T) regret, and additionally, whenever the sequence is eventually a fixed smooth strongly convex f, has last iterate converging geometrically at a rate polynomial in the true kappa - with a matching lower bound showing what degradation of the geometric rate (if any) is the necessary price of adversarial robustness? The question is genuinely open because existing curvature-adaptive methods (MetaGrad-style) control averaged regret only, and known last-iterate geometric guarantees all require knowing step sizes tied to mu and L in advance.
- **Historical next step (not active)**: A numpy experiment on quadratics f_t(x) = 0.5*(x - c_t)' H (x - c_t) with H of condition number kappa in {1, 10, 100}: three regimes - fixed c_t (offline pole), drifting c_t with controlled path length P_T, and adversarially alternating c_t. Run (a) OGD with eta_t = 1/(mu*t), (b) constant-step OGD with eta = 1/L, and (c) a simple curvature-adaptive candidate (e.g., a doubling-trick hedge over a geometric grid of step sizes, or coin-betting), logging both cumulative regret and last-iterate error. Verify the predicted log T / T versus geometric versus contraction-plus-P_T rates, then measure whether the adaptive candidate's last-iterate rate on the fixed-loss regime degrades with kappa faster than the informed constant-step baseline - that degradation curve is direct evidence for or against a price-of-robustness lower bound. This is the same scale as the C4 Gaussian-mixture-EM experiments: small, deterministic, and it turns the open question's quantitative form into a measurable exponent.

## 7. Numerical experiments

Historical numerical controls, not independent confirmations of research discovery, in pure Python (project doctrine):

### C2 — contraction modulus vs. change-of-measure (finite MDP)

Representative trial 0 of five seeded random 6-state Markov chains (γ=0.9), the L2(μ) contraction modulus of the discounted Markov operator γP, as the weighting μ moves away from the stationary d:

| χ²(d‖μ) | L2(μ) modulus |
|---|---|
| 0.0000 | 0.9000 |
| 0.0450 | 0.9169 |
| 0.1539 | 0.9567 |
| 0.3252 | 1.0167 |
| 0.5868 | 1.1022 |
| 1.0131 | 1.2281 |

At μ=d the modulus is exactly γ=0.9 (weighted stationary L2 norm). The reported monotonic increase is for the restricted interpolation, not a general identification result.

**Counterexample to identification by χ² alone.** Let d=(1/2,1/2), μ=(9/10,1/10), γ=9/10, χ²(d‖μ)=16/9, and J have every entry 1/2. Both Pε=(1−ε)I+εJ (ε=1/100 and ε=1) are positive symmetric stochastic matrices with the same stationary d. Since ‖J‖_L2(μ)=√(1+χ²)=5/3, the triangle inequality gives γ‖P₀.₀₁‖≤(9/10)(99/100+5/300)=453/500<1; at ε=1 the modulus is exactly 3/2>1. The numerical cross-check gives 0.903020 and 1.500000. The mismatch cannot determine the modulus or even contraction status without operator information. This does not refute valid mismatch-dependent bounds under additional premises. For a sharper characterization, test candidate functionals jointly with operator geometry.

### C4 — fixed-point uniform convergence (Gaussian-mixture EM)

On the Balakrishnan–Wainwright–Yu symmetric 2-Gaussian-mixture EM operator M(θ)=E[X·tanh(Xθ/σ²)] (θ*=3.0, σ=1.0): population fixed point M(θ*)=θ* recovered as 3.000000, local derivative-grid maximum κ=0.0210<1. Known Banach perturbation bound, illustrated using finite-grid estimates (30 simulations per n):

| n | εₙ (41-point grid max) | fixed-point error | bound εₙ/(1−κ) | εₙ·√n |
|---|---|---|---|---|
| 100 | 0.0841 | 0.0827 | 0.0859 | 0.841 |
| 200 | 0.0618 | 0.0607 | 0.0632 | 0.875 |
| 400 | 0.0413 | 0.0406 | 0.0422 | 0.826 |
| 800 | 0.0243 | 0.0238 | 0.0248 | 0.686 |
| 1600 | 0.0234 | 0.0230 | 0.0239 | 0.936 |

The errors in this one symmetric mixture track the known bound; the root-n pattern is a numerical reproduction at five sample sizes, not a proof of uniform convergence or a new generator. The population expectation uses a finite quadrature.

### C5 — OGD convergence/recurrence phase diagram vs. the spectral radius

Direction C5 — generated, judged *uncertain*, and refined in the same loop — proposed testing whether vanilla OGD's last-iterate behaviour on two-player quadratic games F(z)=(μI+γS)z+b is governed by the spectral radius ρ of the linearized map (η=0.1, 2000 steps):

| μ | γ | ρ (spectral) | empirical rate | phase |
|---|---|---|---|---|
| 1.00 | 0.50 | 0.9014 | 0.9014 | converge |
| 1.00 | 1.00 | 0.9055 | 0.9055 | converge |
| 1.00 | 2.00 | 0.9220 | 0.9220 | converge |
| 0.50 | 0.50 | 0.9513 | 0.9513 | converge |
| 0.50 | 1.00 | 0.9552 | 0.9552 | converge |
| 0.50 | 2.00 | 0.9708 | 0.9708 | converge |
| 0.20 | 0.50 | 0.9813 | 0.9813 | converge |
| 0.20 | 1.00 | 0.9851 | 0.9851 | converge |
| 0.20 | 2.00 | 1.0002 | 1.0002 | boundary |
| 0.10 | 0.50 | 0.9913 | 0.9913 | converge |
| 0.10 | 1.00 | 0.9950 | 0.9950 | boundary |
| 0.10 | 2.00 | 1.0100 | 1.0100 | diverge |
| 0.00 | 0.50 | 1.0012 | 1.0012 | boundary |
| 0.00 | 1.00 | 1.0050 | 1.0050 | boundary |
| 0.00 | 2.00 | 1.0198 | 1.0198 | diverge |

The empirical per-step rate equals ρ in every cell (the OGD map is a scaled rotation); the Banach condition η<2μ/L² is exactly ρ<1; and at the bilinear pole the averaged play converges toward the equilibrium (dist 0.07) while the last iterate wanders away (dist 5.12) — no attracting fixed point, a finite illustration of C5. For a scaled rotation M, the one-step norm equals ρ by construction; these cells check the recurrence, not discovery.

### C7 — regret vs. last-iterate: the price of adversarial robustness

Direction C7 proposed quadratics f_t(x)=½(x−c_t)ᵀdiag(1,κ)(x−c_t) across three regimes (offline / adversarial / drifting, horizon T=4000), comparing the informed constant step η=1/L against the regret-optimal schedule η_t=min(1/L, 1/(μt)):

| κ | geometric rate (=1−1/κ) | robust-schedule exponent | informed err@T | robust err@T | tracking err / δ(κ−1) |
|---|---|---|---|---|---|
| 1 | 0.0000 | 0.00 | 0.0e+00 | 7.9e-17 | — (exact) |
| 10 | 0.9000 | -1.00 | 2.8e-16 | 1.5e-03 | 1.000 |
| 100 | 0.9900 | -1.00 | 2.7e-15 | 1.6e-02 | 1.000 |

The same curvature modulus drives both theorems through a lossy bridge: the informed step contracts geometrically at exactly 1−1/κ while the regret-optimal schedule (stable regret/log T) decays only polynomially (exponent −1) — a **price of robustness** that grows with conditioning in this particular schedule and vanishes at κ=1; under drift the informed iterate tracks at exactly δ(κ−1). Both schedules know the curvature; the proposed parameter-free algorithm and lower bound remain untested.

## 8. Prediction ledger — structural evidence and unresolved claims

Of **7** analogical conjectures it projected and judged (2 plausible, 4 uncertain, 1 implausible), every historical uncertain one was refined into an archived direction and carried to a numerical control. These controls do not settle the open research directions. Exact structural confirmations: 0; conjectures with candidate papers: 1. Historical verdicts are not proof. The exact gate compares current declared namespaces and ordered grounded arguments; historical object identity is not established without pinned source revisions:

| conjecture | verdict | fate |
|---|---|---|
| C1 — The conformal prediction/calibration procedure has a fix… | plausible | open plausible prediction |
| C2 — An importance/likelihood-ratio reweighting between distr… | uncertain | → historical direction C2 (narrow), `experiment_c2` |
| C3 — A finite-capacity / complexity-control premise underlies… | implausible | historically judged implausible |
| C4 — The ERM / uniform-convergence operator has a fixed point… | uncertain | → historical direction C4 (promising), `experiment_c4` |
| C5 — The no-regret online play has a fixed point - a limit ob… | uncertain | → historical direction C5 (promising), `experiment_c5` |
| C6 — The weighted conformal calibration procedure is a no-reg… | plausible | candidate evidence: `adaptive_conformal_inference` (exact confirmation unresolved) |
| C7 — A curvature (strong-convexity) bound causes the offline… | uncertain | → historical direction C7 (narrow), `experiment_c7` |

C6 remains a historical plausible judgment. The linked Gibbs–Candès ACI paper supports a related online-conformal mechanism, but it changes the original target and argument bindings. Candidate evidence is retained; no exact mathematical confirmation follows from the shared relation labels.

For C6, "0 exact confirmations" holds by construction, not as an empirical finding: its projection contains a skolem (`skolem:the_losses`), which the exact gate never accepts, and the candidate paper has a different name from the original target, which needs an equivalence verifier that no caller supplies.

## Reproducibility

```
make setup        # pinned deps, pure-Python
make pipeline     # the unified graph + discover/predict/evaluate
make experiment   # reviewed current scope (no launch)
make historical-controls  # explicit archived numerical controls
make report       # regenerate this file
make test         # every epic's unit tests + integration
```

