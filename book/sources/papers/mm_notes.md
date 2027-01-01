# Market-making literature: working notes for Chapter 6

Fact notes extracted from the papers in sources/papers/lit/ (read in full, 2027-01-01); five parts: Guéant line; extensions (Fodra–Labadie, Gao–Wang, competition, robust); queue-reactive and imbalance line; Hawkes line; reinforcement-learning line and the Gašperov survey.

# Market-making paper fact notes, part 1

Source files: `/Users/vm/book/sources/papers/lit/arxiv_1605.01862.txt`, `/Users/vm/book/sources/papers/lit/arxiv_2106.06974.txt`. Formulas transcribed from the text extraction; where the extraction scrambled a formula it was rebuilt from the surrounding definitions and marked "(reconstructed)".

---

## Paper 1. Olivier Guéant (2017), "Optimal market making", Applied Mathematical Finance 24(2):112–154 (venue per the citation in Paper 2's reference list; the arXiv text itself gives no venue). arXiv:1605.01862v5 [q-fin.TR], 6 May 2017.

Author affiliation: Université Paris 1 Panthéon-Sorbonne, Centre d'Economie de la Sorbonne (initially ENSAE and CREST). Funded by the Research Initiative "Nouveaux traitements pour les données lacunaires issues des activités de crédit", financed by BNP Paribas under the Europlace Institute of Finance.

### Scope as stated (Sec. 1)

- A market maker is "somebody (or in fact an algorithm) who proposes prices at which he/she/it stands ready to buy or sell one or several assets"; no contractual constraints; all quotes are firm quotes for a given fixed size.
- Market prices are exogenous stochastic processes; probability of a fill depends on the distance between quoted price and market price ("the classical Avellaneda-Stoikov modeling framework"); competition between market makers is not explicitly modelled.
- Footnote 1: the reference price may be a mid-price, a price based on recent transactions, the Composite Bloomberg Bond Trader (CBBT) price for European corporate bonds, or a mix of TRACE data and CBBT for US corporate bonds.
- Footnote 8: "Models à la Avellaneda-Stoikov can hardly be applied to most stock markets for at least two reasons: (i) the discrete nature of prices (especially in the case of stocks with a large tick size), and (ii) the fact that the very nature of the limit order books, which are queuing systems with priorities and volumes, is not taken into account." The author has in mind "a market maker in a quote-driven market, or in an order-driven market if the tick sizes of the securities are small."
- Footnote 2: adverse selection effects are left to [7] (Cartea–Jaimungal–Penalva) and [13] (GLFT).

### Model, single asset (Sec. 2)

State variables: reference price S_t, inventory q_t, cash X_t; time t ∈ [0,T].

- Price: dS_t = σ dW_t, S_0 given (Eq. 2.1). Arithmetic Brownian motion, no drift.
- Quotes: bid S^b_t, ask S^a_t; controls are the distances δ^b_t = S_t − S^b_t and δ^a_t = S^a_t − S_t.
- Trades: point processes N^b_t, N^a_t (number of fills at bid and ask), independent of W. Trades occur in fixed size Δ: dq_t = Δ dN^b_t − Δ dN^a_t, q_0 given (Eq. 2.2).
- Intensities (Eq. 2.3): λ^b_t = Λ^b(δ^b_t) 1_{q_{t−} < Q}, λ^a_t = Λ^a(δ^a_t) 1_{q_{t−} > −Q}. The market maker stops quoting a bid (ask) once inventory reaches Q (−Q); Q is a multiple of Δ (footnote 10). Inventory grid: 𝒬 = {−Q, −Q+Δ, …, Q−Δ, Q}.
- Hypotheses on Λ^b, Λ^a (general intensity functions, not necessarily exponential): twice continuously differentiable; decreasing with Λ^{b′}(δ) < 0 and Λ^{a′}(δ) < 0 for all δ; lim_{δ→+∞} Λ^b(δ) = lim_{δ→+∞} Λ^a(δ) = 0; sup_δ Λ^b(δ)Λ^{b″}(δ)/(Λ^{b′}(δ))² < 2 and sup_δ Λ^a(δ)Λ^{a″}(δ)/(Λ^{a′}(δ))² < 2 (reconstructed). Footnote 11: the fourth hypothesis ensures that π^b: δ ↦ δΛ^b(δ) (instantaneous expected MtM PnL) has a unique maximiser, since υ^b: δ ↦ δ + Λ^b(δ)/Λ^{b′}(δ) is strictly increasing with inf υ^{b′} = 2 − sup Λ^bΛ^{b″}/(Λ^{b′})² > 0.
- Cash (Eq. 2.4): dX_t = S^a_t Δ dN^a_t − S^b_t Δ dN^b_t = (S_t + δ^a_t)Δ dN^a_t − (S_t − δ^b_t)Δ dN^b_t.
- Admissible controls 𝒜: predictable processes bounded from below.

Objectives (Sec. 2.2):

- Model A (CARA utility, as in Avellaneda–Stoikov [1] and GLFT [13]): maximise E[−exp(−γ(X_T + q_T S_T − ℓ(|q_T|)))], γ > 0, ℓ: R_+ → R_+ nondecreasing convex liquidation penalty.
- Model B (risk-adjusted expectation, "typically what is done by Cartea, Jaimungal and their coauthors (see the recent book [7])"): maximise E[X_T + q_T S_T − ℓ(|q_T|) − (1/2)γσ² ∫_0^T q_t² dt].

### Main results, single asset (Sec. 3)

HJB for Model A (Eq. 3.1) is 4-dimensional in (t, x, q, S), terminal condition u(T,x,q,S) = −exp(−γ(x + qS − ℓ(|q|))) (3.2). Ansatz u = −exp(−γ(x + qS + θ(t,q))) (3.3) gives (Eq. 3.4):

0 = −∂_t θ(t,q) + (1/2)γσ²q² − 1_{q<Q} sup_{δ^b} (Λ^b(δ^b)/γ)(1 − exp(−γ(Δδ^b + θ(t,q+Δ) − θ(t,q)))) − 1_{q>−Q} sup_{δ^a} (Λ^a(δ^a)/γ)(1 − exp(−γ(Δδ^a + θ(t,q−Δ) − θ(t,q)))), θ(T,q) = −ℓ(|q|).

HJB for Model B (Eq. 3.5), terminal u = x + qS − ℓ(|q|) (3.6); ansatz u = x + qS + θ(t,q) (3.7) gives (Eq. 3.8):

0 = −∂_t θ(t,q) + (1/2)γσ²q² − 1_{q<Q} sup_{δ^b} Λ^b(δ^b)(Δδ^b + θ(t,q+Δ) − θ(t,q)) − 1_{q>−Q} sup_{δ^a} Λ^a(δ^a)(Δδ^a + θ(t,q−Δ) − θ(t,q)).

Unifying Hamiltonians, for ξ > 0: H^b_ξ(p) = sup_δ (Λ^b(δ)/ξ)(1 − exp(−ξΔ(δ − p))), H^a_ξ(p) likewise; for ξ = 0: H^b_0(p) = Δ sup_δ Λ^b(δ)(δ − p), H^a_0(p) = Δ sup_δ Λ^a(δ)(δ − p). General equation (Eq. 3.9):

0 = −∂_t θ(t,q) + (1/2)γσ²q² − 1_{q<Q} H^b_ξ((θ(t,q) − θ(t,q+Δ))/Δ) − 1_{q>−Q} H^a_ξ((θ(t,q) − θ(t,q−Δ))/Δ), with θ(T,q) = −ℓ(|q|) (3.10).

Eq. 3.4 is Eq. 3.9 with ξ = γ; Eq. 3.8 is Eq. 3.9 with ξ = 0. Interpretation (Sec. 3.4): ξ "can be regarded as some form of risk aversion parameter applying to non-execution risk only: it is equal to γ in the case of Model A, and equal to 0 in the case of Model B"; Model A is averse to both price risk (from W) and non-execution risk (from N^b, N^a); Model B only to price risk.

- Lemma 3.1: for all ξ ≥ 0, H^b_ξ, H^a_ξ are decreasing C² functions. The sup in H^b_ξ(p) is attained at a unique δ̃^{b*}_ξ(p) characterised by p = δ̃ − (1/(ξΔ)) log(1 − ξΔ Λ^b(δ̃)/Λ^{b′}(δ̃)) if ξ > 0, and p = δ̃ + Λ^b(δ̃)/Λ^{b′}(δ̃) if ξ = 0; equivalently δ̃^{b*}_ξ(p) = (Λ^b)^{−1}(ξH^b_ξ(p) − H^{b′}_ξ(p)/Δ) (Eq. 3.11); same for the ask with (3.12). p ↦ δ̃^{b*}_ξ(p) is C¹ and increasing. Also H^{b′}_ξ(p) = −Λ^b(δ̃^{b*}_ξ(p)) Δ exp(−ξΔ(δ̃^{b*}_ξ(p) − p)).
- Lemma 3.2: comparison principle (sub/supersolution) for Eq. 3.9.
- Theorem 3.1: existence and uniqueness of θ: [0,T] × 𝒬 → R, C¹ in time, solving (3.9)–(3.10). A priori bound: θ(t,q) ≤ (H^b_ξ(0) + H^a_ξ(0))(T − t).
- Exponential case Λ^b(δ) = Λ^a(δ) = A e^{−kδ} =: Λ(δ): H_ξ(p) = (AΔ/k) C_ξ exp(−kp), with C_ξ = (1 + ξΔ/k)^{−(1 + k/(ξΔ))} if ξ > 0 and C_ξ = e^{−1} if ξ = 0 (reconstructed). Then v_q(t) = exp((k/Δ)θ(t,q)) solves the linear system (Eq. 3.13): −∂_t v_q(t) + (1/(2Δ)) kγσ²q² v_q(t) − A C_ξ (1_{q<Q} v_{q+Δ}(t) + 1_{q>−Q} v_{q−Δ}(t)) = 0, v_q(T) = exp(−(k/Δ)ℓ(|q|)). Footnote 13: GLFT [13] use this linear system in the case Δ = 1, ξ = γ.
- Theorem 3.2 (verification, Model A): with θ the solution for ξ = γ, u = −exp(−γ(x + qS + θ(t,q))) is the value function; optimal quotes S^b_t = S_t − δ^{b*}_t (for q_{t−} < Q), S^a_t = S_t + δ^{a*}_t (for q_{t−} > −Q), with (Eq. 3.14) δ^{b*}_t = δ̃^{b*}_γ((θ(t,q_{t−}) − θ(t,q_{t−}+Δ))/Δ), δ^{a*}_t = δ̃^{a*}_γ((θ(t,q_{t−}) − θ(t,q_{t−}−Δ))/Δ).
- Theorem 3.3 (verification, Model B): same with ξ = 0, u = x + qS + θ(t,q), quotes given by (3.16) with δ̃^{b*}_0, δ̃^{a*}_0.
- Sec. 3.4: dimensionality reduced from 4 to 2; both models reduce to a tridiagonal system of nonlinear ODEs.

### Closed-form approximations (Sec. 4)

Assumptions: Λ^b = Λ^a = Λ, H_ξ := H^b_ξ = H^a_ξ with H″_ξ(0) > 0 (footnote 14: always true for ξ = 0; sufficient condition in general ξΔ Λ(δ)²Λ″(δ)/Λ′(δ)³ < 1 ∀δ, satisfied if Λ is convex, e.g. exponential). Heuristic: replace ODE system by PDE (Eq. 4.1, boundaries at ±Q removed, footnote 15):

0 = −∂_t θ̃(t,q) + (1/2)γσ²q² − 2H_ξ(0) − H″_ξ(0)(∂_q θ̃(t,q))² + ΔH′_ξ(0) ∂²_{qq} θ̃(t,q),

obtained from a second-order expansion H_ξ((θ̃(t,q) − θ̃(t,q±Δ))/Δ) summed = 2H_ξ(0) − 2ΔH′_ξ(0)∂²_{qq}θ̃ + 2H″_ξ(0)(∂_qθ̃)² + o(ε²) (footnote 16: equivalent to an order-2 expansion in Δ; order 1 would be a fluid limit where non-execution risk vanishes). Hopf–Cole: ṽ(t,q) = exp(−(H″_ξ(0)/(ΔH′_ξ(0))) θ̃(t,q)) turns (4.1) into the linear PDE (Eq. 4.2): 0 = ∂_t ṽ − (H″_ξ(0)/(ΔH′_ξ(0)))(2H_ξ(0) − (1/2)γσ²q²) ṽ − ΔH′_ξ(0) ∂²_{qq} ṽ, terminal ṽ(T,q) = exp((H″_ξ(0)/(ΔH′_ξ(0))) ℓ(|q|)) (reconstructed).

Sec. 4.2: spectral theory gives ṽ(t,q) ∼_{T→+∞} (ṽ(T,·), f̃_0) f̃_0(q) exp(ν(T − t)), where ν, f̃_0 are the minimum and minimiser of f̃ ↦ ∫(αx² f̃(x)² + η f̃′(x)²)dx over ‖f̃‖_{L²} = 1, with α = −(1/2)(H″_ξ(0)/(ΔH′_ξ(0))) γσ² and η = −ΔH′_ξ(0); f̃_0(q) ∝ exp(−(1/2) sqrt(α/η) q²). Hence θ̃(t,q) + (ΔH′_ξ(0)/H″_ξ(0)) ν(T − t) → −(ΔH′_ξ(0)/H″_ξ(0)) log C − (1/2) sqrt(γσ²/(2H″_ξ(0))) q².

Resulting approximations (independent of t and of ℓ):
(θ(t,q) − θ(t,q+Δ))/Δ ≃ ((2q+Δ)/2) sqrt(γσ²/(2H″_ξ(0))), (θ(t,q) − θ(t,q−Δ))/Δ ≃ −((2q−Δ)/2) sqrt(γσ²/(2H″_ξ(0))).

General approximation formulas:
- (4.3) δ^{b*}_t ≃ δ^{b*}_approx(q_{t−}) := δ̃^*_ξ( ((2q_{t−}+Δ)/2) sqrt(γσ²/(2H″_ξ(0))) )
- (4.4) δ^{a*}_t ≃ δ^{a*}_approx(q_{t−}) := δ̃^*_ξ( −((2q_{t−}−Δ)/2) sqrt(γσ²/(2H″_ξ(0))) )
- (4.5) δ̃^*_ξ(p) = Λ^{−1}(ξH_ξ(p) − H′_ξ(p)/Δ).

Exponential case Λ(δ) = Ae^{−kδ}: δ̃^*_ξ(p) = p + (1/(ξΔ)) log(1 + ξΔ/k) if ξ > 0; δ̃^*_ξ(p) = p + 1/k if ξ = 0. Then (reconstructed from garbled layout):
- (4.6) δ^{b*}_approx(q) = (1/(ξΔ)) log(1 + ξΔ/k) + ((2q+Δ)/2) sqrt( (γσ²/(2AΔk)) (1 + ξΔ/k)^{1 + k/(ξΔ)} ) if ξ > 0; = 1/k + ((2q+Δ)/2) sqrt( γσ² e/(2AΔk) ) if ξ = 0.
- (4.7) δ^{a*}_approx(q) = (1/(ξΔ)) log(1 + ξΔ/k) − ((2q−Δ)/2) sqrt( (γσ²/(2AΔk)) (1 + ξΔ/k)^{1 + k/(ξΔ)} ) if ξ > 0; = 1/k − ((2q−Δ)/2) sqrt( γσ² e/(2AΔk) ) if ξ = 0.
- With Δ = 1 and ξ = γ this "recover[s] … the Guéant-Lehalle-Fernandez-Tapia's formula of [13] and [15] often used in the industry", i.e. δ^{b*}(q) ≃ (1/γ) ln(1+γ/k) + ((2q+1)/2) sqrt( (σ²γ/(2kA)) (1+γ/k)^{1+k/γ} ).
- (4.8) bid-ask spread δ^{b*}_approx(q) + δ^{a*}_approx(q) = (2/(ξΔ)) log(1 + ξΔ/k) + Δ sqrt( (γσ²/(2AΔk)) (1 + ξΔ/k)^{1 + k/(ξΔ)} ) if ξ > 0; = 2/k + Δ sqrt( γσ² e/(2AΔk) ) if ξ = 0. Independent of q.
- (4.9) skew δ^{b*}_approx(q) − δ^{a*}_approx(q) = 2q sqrt( (γσ²/(2AΔk)) (1 + ξΔ/k)^{1 + k/(ξΔ)} ) if ξ > 0; = 2q sqrt( γσ² e/(2AΔk) ) if ξ = 0. Linear in q.

Comparative statics (Sec. 4.3), on the approximations:
- d/dq δ^{b*}_approx(q) = sqrt(γσ²/(2H″_ξ(0))) δ̃^{*′}_ξ(…) > 0, d/dq δ^{a*}_approx(q) < 0: higher inventory lowers both bid and ask prices.
- Volatility: if q = 0, dδ^{b*}/dσ = dδ^{a*}/dσ > 0 (symmetric widening); if q ≥ Δ, dδ^{b*}/dσ > 0 and dδ^{a*}/dσ < 0; if q ≤ −Δ the reverse. Exponential case: spread affine in σ, skew linear in σ.
- Liquidity: replacing Λ by βΛ (β > 0) replaces H_ξ by βH_ξ and leaves δ̃_ξ unchanged, so it is equivalent to replacing σ² by σ²/β.
- Risk aversion: in Model B (ξ = 0) an increase in γ is equivalent to an increase in σ². In Model A with exponential intensities the spread (4.8) has two parts: (2/(ξΔ)) log(1 + ξΔ/k), decreasing in ξ (static/transaction-uncertainty risk), and Δ sqrt((γσ²/(2AΔk))(1 + ξΔ/k)^{1 + k/(ξΔ)}), increasing in γ and ξ = γ (dynamic risk of adverse price move without being able to unwind). Skew depends only on the second part.
- Footnote 19: with exponential intensities the actual (numerical) bid-ask spread is not independent of q.

### Multi-asset model (Sec. 5)

d assets; dS^i_t = σ^i dW^i_t (5.1), d-dimensional Brownian motion with nonsingular correlation matrix; Σ = (ρ^{i,j}σ^iσ^j)_{1≤i,j≤d}. Trade sizes Δ^i; dq^i_t = Δ^i dN^{i,b}_t − Δ^i dN^{i,a}_t (5.2); intensities λ^{i,b}_t = Λ^{i,b}(δ^{i,b}_t) 1_{q^i_{t−} < Q^i}, λ^{i,a}_t = Λ^{i,a}(δ^{i,a}_t) 1_{q^i_{t−} > −Q^i} (5.3); same hypotheses on Λ^{i,b}, Λ^{i,a}; cash (5.4) dX_t = Σ_i (S^i_t + δ^{i,a}_t)Δ^i dN^{i,a}_t − (S^i_t − δ^{i,b}_t)Δ^i dN^{i,b}_t.

- Model A (d-dim): maximise E[−exp(−γ(X_T + Σ_i q^i_T S^i_T − ℓ_d(q^1_T,…,q^d_T)))].
- Model B (d-dim): maximise E[X_T + Σ_i q^i_T S^i_T − ℓ_d(q_T) − (1/2)γ ∫_0^T Σ_i Σ_j ρ^{i,j}σ^iσ^j q^i_t q^j_t dt].
- General ODE system (Eq. 5.13): 0 = −∂_t θ(t,q) + (1/2)γ Σ_{i,j} ρ^{i,j}σ^iσ^j q^i q^j − Σ_i 1_{q^i<Q^i} H^{i,b}_ξ((θ(t,q) − θ(t,q+Δ^i e_i))/Δ^i) − Σ_i 1_{q^i>−Q^i} H^{i,a}_ξ((θ(t,q) − θ(t,q−Δ^i e_i))/Δ^i), θ(T,q) = −ℓ_d(q) (5.14); ξ = γ for Model A (Eq. 5.8), ξ = 0 for Model B (Eq. 5.12).
- Theorem 5.1: existence/uniqueness of θ on [0,T] × Π_i 𝒬^i; bound sup_q θ(t,q) ≤ Σ_i (H^{i,b}_ξ(0) + H^{i,a}_ξ(0))(T − t).
- Theorem 5.2 (Model A) and 5.3 (Model B): verification; optimal quotes (5.15)/(5.16): δ^{i,b*}_t = δ̃^{i,b*}_ξ((θ(t,q_{t−}) − θ(t,q_{t−}+Δ^i e_i))/Δ^i), δ^{i,a*}_t = δ̃^{i,a*}_ξ((θ(t,q_{t−}) − θ(t,q_{t−}−Δ^i e_i))/Δ^i), with δ̃^{i,b*}_γ(p) = (Λ^{i,b})^{−1}(γH^{i,b}_γ(p) − H^{i,b′}_γ(p)/Δ^i) and for ξ = 0 δ̃^{i,b*}_0(p) = (Λ^{i,b})^{−1}(−H^{i,b′}_0(p)/Δ^i).
- Sec. 5.4 closed-form approximations: the Hopf–Cole change of variables "does not work in general in dimension higher than 1". Instead PDE (5.17): 0 = −∂_t θ̃ + (1/2)γ Σ_{i,j} ρ^{i,j}σ^iσ^j q^i q^j − 2Σ_i H^i_ξ(0) − Σ_i [H^{i″}_ξ(0)(∂_{q^i}θ̃)² + Δ^i H^{i′}_ξ(0) ∂²_{q^iq^i}θ̃], θ̃(T,q) = −ℓ_d(q). If ℓ_d(q) = Σ_{i,j} a_{i,j} q^i q^j with (a_{i,j}) symmetric positive, the ansatz θ̃(t,q) = θ_0(t) − q′θ_2(t)q solves it in closed form (companion paper [9], Evangelista–Guéant–Vieira 2017), with θ_2(t) →_{T→+∞} (1/2) sqrt(γ/2) Γ, Γ = D^{−1/2}(D^{1/2} Σ D^{1/2})^{1/2} D^{−1/2}, D = diag(H^{1″}_ξ(0), …, H^{d″}_ξ(0)).
- Approximations: (θ(t,q) − θ(t,q+Δ^i e_i))/Δ^i ≃ sqrt(γ/2)( Γ^{ii}(2q^i+Δ^i)/2 + Σ_{j≠i} Γ^{ij}q^j ); (θ(t,q) − θ(t,q−Δ^i e_i))/Δ^i ≃ −sqrt(γ/2)( Γ^{ii}(2q^i−Δ^i)/2 + Σ_{j≠i} Γ^{ij}q^j ).
- (5.18) δ^{i,b*}_t ≃ δ̃^{i*}_ξ( sqrt(γ/2)( Γ^{ii}(2q^i_{t−}+Δ^i)/2 + Σ_{j≠i} Γ^{ij}q^j_{t−} ) ); (5.19) δ^{i,a*}_t ≃ δ̃^{i*}_ξ( −sqrt(γ/2)( Γ^{ii}(2q^i_{t−}−Δ^i)/2 + Σ_{j≠i} Γ^{ij}q^j_{t−} ) ); (5.20) δ̃^{i*}_ξ(p) = (Λ^i)^{−1}(ξH^i_ξ(p) − H^{i′}_ξ(p)/Δ^i).
- Footnote 21: closed-form approximations for asymmetric intensities are in [9].

### Numerical application: two credit indices (Sec. 6)

Instruments: CDX.NA.IG (coupon 100 bps annualised, paid quarterly; quoted in spread via a basic CDS model) and CDX.NA.HY (coupon 500 bps; quoted as 100(1 − upfront rate)). The paper treats buying as buying protection and quotes as upfront rates; theoretical assets = $1 of each index. Spread risk only, no default risk.

Data: BNP Paribas data; σ^{IG}, σ^{HY}, ρ estimated from mid-prices (upfront rates); exponential intensities with A^{IG}, k^{IG}, A^{HY}, k^{HY} estimated by "classical likelihood maximization techniques using real quotes posted by the bank and the trades occurring between the bank and other market participants"; estimation period "over the first semester of 2016" (footnote 23).

Parameters (table in Sec. 6, "figures are rounded"):
- σ^{IG} = 5.83 · 10^{−6} $·s^{−1/2}; σ^{HY} = 2.15 · 10^{−5} $·s^{−1/2} (reconstructed from garbled table: exponent −6 is printed above the IG entry).
- ρ = 0.9.
- A^{IG} = 9.10 · 10^{−4} s^{−1}; A^{HY} = 1.06 · 10^{−3} s^{−1}.
- k^{IG} = 1.79 · 10^4 $^{−1}; k^{HY} = 5.47 · 10^3 $^{−1}.
- Order sizes Δ^{IG} = $50 million, Δ^{HY} = $10 million.
- Risk aversion γ = 6 · 10^{−5} $^{−1}.
- Risk limits Q^{IG}/Δ^{IG} = Q^{HY}/Δ^{HY} = 4.
- T = 7200 s (2 hours).

Numerical method: θ from ODE system (3.9) (single asset) or (5.13) (two assets) approximated "by using an implicit scheme and a Newton's method at each time step to deal with the nonlinearity", yielding the feedback map (t, q) ↦ (δ^b(t,q), δ^a(t,q)).

Results (all for Model A unless stated; no tabulated numbers, figures only):
- Fig. 1: t ↦ δ^{IG,b}(t, q^{IG}); asymptotic regime reached "after less than 1 hour".
- Figs. 2–3: δ^{IG,b}(0,q), δ^{IG,a}(0,q) vs. closed-form (4.6)/(4.7): conservative bid and aggressive ask when long, reverse when short; approximations "satisfactory for small values of the inventory (in absolute value), but more questionable for larger values"; optimal quotes are not affine in inventory.
- Figs. 4–5: spread (4.8) and skew (4.9) vs numerical: spread not constant, skew not linear.
- Figs. 6–7: with σ^{IG} divided by 2, approximations "far better".
- Figs. 8–9: Model A vs Model B quotes for IG: "the differences between the two models is in fact very small".
- Fig. 10: HY, asymptotic regime reached "after nearly 1 hour". Figs. 11–14: same qualitative conclusions for HY. Figs. 15–16: Model A vs B for HY, differences "very small".
- Figs. 17–18: two-asset bid quotes δ^{IG,b}(0,q^{IG},q^{HY}) and δ^{HY,b}(0,q^{IG},q^{HY}) are increasing in both q^{IG} and q^{HY} (positive correlation). Ask quotes not displayed (footnote 25).
- Fig. 19: δ^{HY,b}(0, q^{IG}, 0) for ρ ∈ {0, 0.3, 0.6, 0.9}: "the more correlated the two assets, the more conservatively (respectively aggressively) the market maker should quote at the bid when he has a long (respectively short) inventory in the other asset."

### What a trading system must do to run it

- Observe: a reference price S_t (mid, composite, CBBT, etc.) continuously; own inventory q_{t−}; clock time t (only needed away from the asymptotic regime).
- Quote: firm two-sided quotes for a fixed size Δ per asset; quotes are feedback functions of (t, q) so they change when a fill changes q or as t advances; in the asymptotic regime (no natural T, e.g. OTC dealer markets, Sec. 4) quotes depend on q only. Skew is applied via δ^b ≠ δ^a; both sides move down when long.
- Stop quoting the bid when q = Q and the ask when q = −Q.
- Implicit assumptions: quotes can be updated instantaneously and continuously; fills are Poisson with intensity Λ(δ) depending only on distance from the reference price (no queue position, no tick grid, no competition, no adverse selection, no price impact of own trades; price exogenous).
- Parameters to estimate: σ (and ρ matrix) from reference mid-prices; Λ (A, k if exponential) by maximum likelihood on own posted quotes and resulting trades; choose γ, Q, Δ, T, ℓ.
- Computation: either solve the tridiagonal nonlinear ODE system (2Q/Δ + 1 equations per asset; (2Q^i/Δ^i+1)^d in d dimensions) by implicit scheme + Newton, or use (4.3)–(4.7)/(5.18)–(5.20) which need only Λ^{−1}, H_ξ, H′_ξ, H″_ξ (and Γ in the multi-asset case). Sec. 6: "Practitioners must subsequently understand in depth the trade-off between accuracy and computational time (especially when there are hundreds of assets) in order to choose between the two methods."

### Limitations stated by the author

- Prices exogenous; competition not modelled; adverse selection not modelled (footnote 2).
- Not suited to most stock markets because of tick size and queue-priority structure (footnote 8).
- Approximations in Sec. 4 are "based on heuristic arguments"; the multi-asset Hopf–Cole transform does not work in d > 1.
- Quality of closed-form approximations "depends therefore strongly on the considered market and on the market context" (worse at large |q| and higher σ).
- Comparative statics are done on approximations, "not on the original optimal bid and ask quotes, which can only be computed numerically".
- Trade size fixed at Δ.

### References to Avellaneda–Stoikov, GLFT, Cartea–Jaimungal

- Avellaneda–Stoikov [1] (Quantitative Finance 8(3):217–224, 2008): the "seminal paper"; framework with fill intensity depending on distance to reference price; inspired by Ho–Stoll [17] (1981). The paper generalises it to general intensity functions.
- Guéant–Lehalle–Fernandez-Tapia [13] (Math. Financ. Econ. 7(4):477–507, 2013): variant of AS with inventory limits; 4-D HJB reduced to linear ODE system via change of variables; contains the GLFT closed-form approximations "used in practice by major banks in Europe and Asia"; this paper recovers them for Δ = 1, ξ = γ (Sec. 4.2) and extends to general Λ and to Model B; GLFT asymptotic regime far from T.
- Cartea–Jaimungal (and Penalva, Ricci, Donnelly) [4], [5], [6], [7]: objective "expected value of the P&L minus a running penalty on the inventory" = Model B here; their models include price impact, short-term alpha, adverse selection, ambiguity aversion. Numerical comparison (Figs. 8–9, 15–16): Model A and Model B quotes differ very little on the CDX examples; "although Model B ignores part of the risk (or more precisely aversion to part of the risk), it constitutes a very interesting simplification of Model A."
- Fodra–Labadie [10]: CARA, risk-neutral, and risk-neutral with terminal penalty. Guilbaud–Pham [16]: "one of the only market making models really well suited to stocks".

---

## Paper 2. Alexander Barzykin, Philippe Bergault, Olivier Guéant, "Algorithmic market making in dealer markets with hedging and market impact", arXiv:2106.06974v6 [q-fin.TR], 11 Dec 2022. (Journal venue not stated in the extracted text.)

Affiliations: Barzykin — HSBC, 8 Canada Square, London; Bergault — Ecole Polytechnique, CMAP; Guéant — Université Paris 1 Panthéon-Sorbonne. Part of the HSBC FX Research Initiative.

### Scope as stated (Sec. 1)

- Dealer markets (FX cash, corporate bonds) where clients trade via RFQ/RFS; dealers also have access to D2D platforms and all-to-all venues ("liquidity pools") to hedge.
- "in most (if not all) models, the dealer is a pure internalizer"; the only other instance found of combining quotes with pool access is [8] (Bakshaev, reinforcement learning). Internalisation vs externalisation discussed by Butz–Oomen [12] via queuing theory and in the BIS Triennial Survey [36] ("internalization ratios for top trading centers exceed 80% in FX markets").
- Setup "inspired by Almgren-Chriss-like models of optimal execution"; footnote 5: "an encounter between two topics: optimal market making and optimal execution, i.e. Avellaneda-Stoikov and Almgren-Chriss."
- Footnote 2: the models may be relevant for order-driven markets with a large spread-to-tick ratio. Footnote 4: order books are not modelled. Footnote 7: the model can be generalised to multiple assets as in [27].

### Model (Sec. 2.1)

State variables: reference price S_t (e.g. mid-price of the liquidity pool; footnote 8: EBS or Refinitiv mid for FX; CBBT or MarketAxess CP+ for bonds), inventory q_t, cash X_t.

- Price with permanent impact: dS_t = σ dW_t + k w_t dt, S_0 given, k, σ > 0 constants, w_t = execution rate in the pool (buy if w_t ≥ 0). Footnote 10: linear permanent impact justified by Gatheral [22]; Brownian assumption fine for FX because the relevant horizon is far less than one day; "For other asset classes, like corporate bonds, the Brownian assumption may be more questionable" (cites [19] for Ornstein–Uhlenbeck prices).
- Size-dependent quotes: S^b, S^a: Ω × [0,T] × R*_+ → R_+, 𝒫 ⊗ ℬ(R*_+)-measurable; δ^b(t,z) = S_t − S^b(t,z), δ^a(t,z) = S^a(t,z) − S_t.
- Trades: J^b(dt,dz), J^a(dt,dz) càdlàg R_+-marked point processes (no simultaneous jumps a.s.); compensated versions J̃^b, J̃^a.
- Inventory: dq_t = ∫_{R*_+} z J^b(dt,dz) − ∫_{R*_+} z J^a(dt,dz) + w_t dt, q_0 given.
- Risk limits: inventory must stay in Q = [−q̃, q̃], q̃ > 0.
- Intensity kernels: ν^b_t(dz) = 1_{q_{t−}+z∈Q} Λ^b(δ^b(t,z)) μ^b(dz), ν^a_t(dz) = 1_{q_{t−}−z∈Q} Λ^a(δ^a(t,z)) μ^a(dz), where μ^b, μ^a are probability measures on R*_+, absolutely continuous w.r.t. Lebesgue, with ∫ z μ^b(dz) =: Δ^b < +∞, ∫ z μ^a(dz) =: Δ^a < +∞.
- Hypotheses (H_Λ) on Λ^b, Λ^a: C²; decreasing with Λ^{b′} < 0, Λ^{a′} < 0; lim_{δ→+∞} Λ^b(δ) = lim_{δ→+∞} Λ^a(δ) = 0; sup_δ Λ^b(δ)Λ^{b″}(δ)/(Λ^{b′}(δ))² < 2 and sup_δ Λ^a(δ)Λ^{a″}(δ)/(Λ^{a′}(δ))² < 2 (reconstructed; identical to Paper 1).
- Cash: dX_t = ∫ z(S_t + δ^a(t,z)) J^a(dt,dz) − ∫ z(S_t − δ^b(t,z)) J^b(dt,dz) − w_t S_t dt − L(w_t) dt = ∫ zδ^b(t,z) J^b(dt,dz) + ∫ zδ^a(t,z) J^a(dt,dz) − L(w_t) dt − S_t dq_t.
- Temporary impact / execution cost L: R → R_+ with hypotheses (H_L): L(0) = 0; L strictly convex, increasing on R_+, decreasing on R_−; asymptotically superlinear lim_{|ρ|→+∞} L(ρ)/|ρ| = +∞.
- Admissible controls: 𝒜_T = {w: 𝒫-measurable, |w_t| ≤ v_∞ a.e., q_t ∈ Q a.e.} for given v_∞ > 0; 𝒜_M = {δ = (δ^b, δ^a) measurable, δ^b(t,z) ∧ δ^a(t,z) ≥ −δ_∞ a.e.}, δ_∞ > 0 prespecified.
- Objective: maximise E[X_T + q_T S_T − ℓ(q_T) − ∫_0^T ψ(q_t) dt] over 𝒜_M × 𝒜_T, with continuous penalties ψ: R → R_+ (inventory), ℓ: R → R_+ (terminal). Remark 1: e.g. ψ(q) = (γ/2)σ²q² or ψ(q) = γσ|q|; ℓ should satisfy ℓ(q) ≥ (k/2)q² to cover liquidation cost of the remaining inventory (citing [26]).

### Regularised problem (Sec. 2.2)

State constraint replaced by penalties near the limits to avoid discontinuous viscosity solutions. Fix ε̃ ∈ (0, q̃); ζ: R → [0,1] Lipschitz (constant L_ζ) approximation of 1_{R_+} with ζ(q) = 1 ∀q ≥ ε̃, ζ(q) = 0 ∀q ≤ 0. New control v ∈ 𝒜̃_T = {v 𝒫-measurable, |v_t| ≤ v_∞}; execution rate w_t = −(v_t)^− ζ(q̃ + q_{t−}) + (v_t)^+ ζ(q̃ − q_{t−}); cost L̃(v,q) = L(−v^−) ζ(q̃ + q) + L(v^+) ζ(q̃ − q). Controls and costs identical to the original on [−q̃ + ε̃, q̃ − ε̃]. Footnote 11 gives the exact (infinite-valued) version L̃_0. Price: dS_t = σ dW_t + k(−(v_t)^− ζ(q̃ + q_{t−}) + (v_t)^+ ζ(q̃ − q_{t−})) dt. Cash: dX_t = ∫ zδ^b J^b + ∫ zδ^a J^a − L̃(v_t, q_{t−}) dt − S_t dq_t.

After Itô on X_t + q_t S_t the problem is equivalent to maximising
E[ ∫_0^T { ∫ zδ^b(t,z) 1_{q_{t−}+z∈Q} Λ^b(δ^b(t,z)) μ^b(dz) + ∫ zδ^a(t,z) 1_{q_{t−}−z∈Q} Λ^a(δ^a(t,z)) μ^a(dz) + k q_t(−(v_t)^− ζ(q̃+q_{t−}) + (v_t)^+ ζ(q̃−q_{t−})) − L̃(v_t, q_{t−}) − ψ(q_{t−}) } dt − ℓ(q_{T−}) ].
Value function θ(t,q) = sup_{(δ̄,v̄)∈𝒜} J(t,q,δ̄,v̄).

Hamilton–Jacobi PIDE (HJ):
0 = −∂_t θ(t,q) + ψ(q) − ∫_{R*_+} 1_{q+z∈Q} z H^b((θ(t,q) − θ(t,q+z))/z) μ^b(dz) − ∫_{R*_+} 1_{q−z∈Q} z H^a((θ(t,q) − θ(t,q−z))/z) μ^a(dz) − ℋ(∂_q θ(t,q), q), t ∈ [0,T); θ(T,q) = −ℓ(q),
with H^b(p) = sup_{δ≥−δ_∞} Λ^b(δ)(δ − p), H^a(p) = sup_{δ≥−δ_∞} Λ^a(δ)(δ − p), and ℋ(p,q) = sup_{|v|≤v_∞} (−v^− ζ(q̃+q) + v^+ ζ(q̃−q))(p + kq) − L̃(v,q).

### Main results (Sec. 3)

- Lemma 1 (from [11]): H^b, H^a are C¹ decreasing; sup reached at unique δ^{b*}(p), δ^{a*}(p), continuous and nondecreasing in p.
- Lemma 2: for bounded ϕ, (t,q,z) ↦ 1_{q±z∈Q} z H^{b/a}((ϕ(t,q) − ϕ(t,q±z))/z) is bounded; bounds 2q̃H^a(0) + 2Λ^a(−δ_∞) sup|ϕ| above and −2Λ^a(0) sup|ϕ| below.
- Proposition 1: θ bounded: J ≤ T(Δ^b H^b(0) + Δ^a H^a(0) + k v_∞ q̃); θ(t,q) ≥ −Tψ(q) − ℓ(q) (zero-control strategy).
- Lemma 3: ℋ continuous with |ℋ(p,q) − ℋ(p,y)| ≤ C_H(1 + |p|)|q − y|, C_H = max(L_ζ v_∞, L_ζ v_∞ k q̃ + 2v_∞ k). Optimal execution rate v*(p,q) = H̄′(p + kq), where H̄(r) = sup_{|v|≤v_∞}(rv − L(v)) is C¹ with H̄(0) = 0 and Lipschitz constant v_∞; ℋ(p,q) = ζ(q̃−q) H̄((p+kq)^+) + ζ(q̃+q) H̄(−(p+kq)^−).
- Definition 1: viscosity sub/supersolution with C¹ test functions; Proposition 2 (appendix): equivalent formulation with u in the nonlocal terms and ϕ only in the derivative terms.
- Proposition 3: θ is a viscosity subsolution of (HJ) on [0,T) × Q. Proposition 4: θ is a viscosity supersolution. Proposition 5: θ*(T,q) = θ_*(T,q) = −ℓ(q).
- Theorem 1 (comparison): bounded USC subsolution u and bounded LSC supersolution v with u ≤ v on {T} × Q imply u ≤ v on [0,T] × Q. Proof via doubling of variables φ_{n,ε}(t,s,q,y) = u(t,q) − v(s,y) − n(q−y)² − n(t−s)² − ε(2T − t − s), with 0 < ε < sup(u−v)/(4T).
- Theorem 2: θ is continuous and is the unique viscosity solution of (HJ).
- Stated open problem (end of Sec. 3): further regularity (semi-convexity, semi-concavity, differentiability, C¹) of θ "because (HJ) contains both finite difference terms like in models à la Avellaneda-Stoikov and partial derivative terms (in the inventory variable) like in models à la Almgren-Chriss."
- Optimal controls in feedback form (used in Sec. 4): δ^b(t,z) = δ^{b*}((θ(t,q_{t−}) − θ(t,q_{t−}+z))/z), δ^a(t,z) = δ^{a*}((θ(t,q_{t−}) − θ(t,q_{t−}−z))/z) (Lemma 1); v_t = v*(∂_q θ(t,q_t), q_t) (Lemma 3).

### Numerical application: USDCNH spot (Sec. 4)

Market context: FX spot; venues named: Refinitiv, EBS (inter-dealer brokers), Cboe FX, FXSpotStream, LMAX Exchange (ECNs). Reference price: firm prices on EBS, not ECN prices (because of "Last Look", citing Oomen [35] and Cartea et al. [17]).

Data: "a set of HSBC FX streaming clients trading US Dollar against offshore Chinese Renminbi, USDCNH"; "sufficiently diverse to provide realistic results but by no means complete to fully represent HSBC FX franchise"; "mainly consider connections sensitive to pricing and do not take into account any cross currency trading". Data Availability Statement: "The data used is not shared." No dates given for the estimation sample; the spread comparison is dated "early June 2021".

Units: S_0 factored out of σ, k, δ, L, ψ, ℓ (and intensities adjusted) so everything is in basis points; approximation noted (base price should be S_t not S_0, "very little difference given the time frame").

Trade-size discretisation (pricing-ladder sizes): z^1 = 1 M$, z^2 = 5 M$, z^3 = 10 M$, z^4 = 20 M$. Footnote 13: volumes off the ladder are priced by VWAP in practice.

Parameters (Sec. 4.1):
- σ = 50 bps · day^{−1/2}.
- μ^a, μ^b discretised: p^1 = 0.76, p^2 = 0.15, p^3 = 0.075, p^4 = 0.015.
- Logistic intensities Λ^b(δ) = Λ^a(δ) = λ_R / (1 + e^{α_Λ + β_Λ δ}), λ_R = 1000 day^{−1}, α_Λ = −1, β_Λ = 10 bps^{−1}. Implied: 1000/(1 + e^{−1}) ≃ 731 trades per day if quoting at the reference price; 1000/(1 + e^{1}) ≃ 269 trades per day if the quote is worsened by 0.2 bps.
- L(v) = ηv² + φ|v|, η = 10^{−5} bps · day · M$^{−1}, φ = 0.1 bps.
- Permanent impact k = 0.005 bps · M$^{−1}.
- ψ(q) = (γ/2)σ²q², γ = 0.0005 bps^{−1} · M$^{−1}.
- ℓ(q) = −(k/2)q² as printed in the text (Remark 1 earlier states ℓ(q) ≥ (k/2)q²; sign as printed).
- T = 0.05 day; stated to suffice for convergence of quotes and rates to stationary values at t = 0.
- Risk limit q̃ = 100 M$ (no trade admitted that would give |q| > q̃).
- Numerical scheme: "monotone implicit Euler scheme on a grid with 201 points for the inventory".
- Footnote 14: after bucketing trades into the 4 sizes, "a standard maximum likelihood procedure on our dataset of trades and quotes" for μ^a, μ^b, Λ^a, Λ^b; execution costs and market impact estimated "using an approach similar to that of [5]" (Almgren, Thum, Hauptmann, Li 2005, "Direct estimation of equity market impact").

Results (Sec. 4.2):
- Fig. 1: optimal execution rate vs time for inventories from −100 M$ to 100 M$ in steps of 5 M$; y-axis spans roughly −20000 to 20000 (units per day implied by T in days); stationary by t = 0.
- Fig. 2: optimal bid quotes vs time, four panels for sizes 1.0, 5.0, 10.0, 20.0 M$; y-axis 0.0–1.0 bps; same inventory grid.
- Fig. 3: value function q ↦ θ(0,q), y-axis roughly −40 to 10, inventory −100 to 100 M$.
- Fig. 4: stationary optimal execution rate (in M$·s^{−1}) vs inventory; y-axis ±0.2 M$·s^{−1}; nonincreasing in inventory with a plateau at zero around q = 0 — the "pure flow internalization area" — attributed to execution costs (especially proportional cost φ) and to permanent impact. The text notes permanent impact has no effect on classical continuous-time Almgren–Chriss schedules but does matter here because internalised flow has no impact.
- Fig. 5: stationary quotes q ↦ −δ̄^b(q,z^k) and q ↦ δ̄^a(q,z^k), k = 1..4, y-axis ±1.00 bps; size affects quotes; quotes monotone in inventory. Model bid-ask spread for $1M size: 0.32 bps. Comparison: "average composite interbank spread of USDCNH at London open as of this writing (early June 2021) is 0.38 bps." No market spread was parametrically introduced in the estimation.
- Fig. 6: Monte-Carlo simulation playing the feedback controls reproduces the PDE value function ("the values coincide").

Comparative statics on the internalisation area (Sec. 4.3), one parameter changed at a time from the base case:
- Fig. 7: φ = 0.3 bps (vs 0.1) → wider pure internalisation area; y-axis ±0.20 M$·s^{−1}.
- Fig. 8: k = 0.01 bps·M$^{−1} (vs 0.005) → wider area; y-axis ±0.2.
- Fig. 9: γ = 0.005 bps^{−1}·M$^{−1} (vs 0.0005) → narrower area; y-axis ±0.75 M$·s^{−1}.
- Fig. 10: λ_R = 3000 day^{−1} (vs 1000) → wider area ("more frequent opportunities to trade and therefore less reasons to pay the costs of externalization"); y-axis ±0.15.
- Fig. 11: asymmetric flow Λ^b(δ) = λ^b_R/(1 + e^{α_Λ+β_Λδ}), Λ^a(δ) = λ^a_R/(1 + e^{α_Λ+β_Λδ}) with λ^b_R = 2500 day^{−1}, λ^a_R = 500 day^{−1} (5× more likely to trade at the bid) → area "widened and shifted to the left"; dealer sells in the pool even at q = 0 and slightly below; y-axis roughly −0.2 to 0.1.
- Conclusion: the area "is wider for a less risk averse dealer with a larger franchise, exposed to higher transaction costs and market impact."

### What a trading system must do to run it

- Observe: a firm reference price (EBS mid in the FX example) continuously; own inventory q_{t−}; the size z of each incoming request.
- Quote: a size-dependent two-sided price ladder (here 4 sizes), δ^b(t,z), δ^a(t,z) recomputed from θ whenever inventory changes (feedback form); in practice the stationary (time-independent) quotes are used since T = 0.05 day suffices for convergence.
- Hedge: continuously send market orders to the pool at rate v_t = H̄′(∂_qθ + kq); zero inside the internalisation band; capped at |v| ≤ v_∞.
- Implicit assumptions: continuous-time trading in the pool with instantaneous execution at rate w_t subject to cost L(w) and linear permanent impact kw dt; order books not modelled (no queue position, no latency); client fills are Poisson in δ and size with no adverse selection; quotes can be updated instantaneously; risk limits enforced by refusing trades that would breach |q| ≤ q̃.
- Parameters to estimate: σ from reference prices; size distribution μ (p^1..p^4) and logistic Λ (λ_R, α_Λ, β_Λ) by MLE on own quotes and trades; η, φ, k by Almgren-et-al.-style impact estimation; chosen by the dealer: γ, q̃, v_∞, δ_∞, T, ℓ, ζ/ε̃.
- Computation: solve the PIDE (HJ) on an inventory grid (201 points) with a monotone implicit Euler scheme; multi-asset extension claimed possible via [27].

### Limitations stated by the authors

- Dataset is a subset of HSBC's USDCNH streaming clients, "by no means complete"; cross-currency trading ignored "which may significantly contribute to risk management"; data not shared.
- Order books / venue microstructure not modelled (footnote 4); pool treated as an aggregate (footnote 6).
- Brownian price assumption acceptable for FX because of the short horizon; "may be more questionable" for corporate bonds (footnote 10).
- Regularity of θ beyond continuity is an open problem.
- Risk limits implemented by penalty/regularisation ζ rather than hard state constraint, argued to have "absolutely no impact on the optimal strategy" when limits are high enough.
- Sizes discretised to the pricing ladder; factoring out S_0 instead of S_t is an approximation.
- Single asset in the numerics; multi-asset generalisation only indicated (footnote 7).

### References to Avellaneda–Stoikov, GLFT, Cartea–Jaimungal, and others

- Avellaneda–Stoikov [7] (2008): "proposed a stochastic optimal control model to determine the optimal bid and ask quotes that a single-asset risk-averse market maker should set", inspired by Ho–Stoll [32]; "most market making models [for dealer markets] derive from the seminal work of Avellaneda and Stoikov"; (HJ) contains finite-difference terms "like in models à la Avellaneda-Stoikov".
- Guéant–Lehalle–Fernandez-Tapia [28] (2013): "provided a rigorous analysis of the stochastic optimal control problem introduced in Avellaneda and Stoikov [7] and showed that, by adding risk limits to the inventory of the market maker, the problem boils down to a finite system of ordinary differential equations (ODEs) – in particular, those ODEs are linear in the case of the exponential intensity functions proposed in [7]."
- Cartea–Jaimungal–Ricci [16] (2014): "a different kind of objective function: instead of the Von Neumann-Morgenstern expected utility of [7], they optimized a risk-adjusted expectation of the PnL" — the objective type adopted here (expected terminal wealth minus running penalty ψ). Cartea–Donnelly–Jaimungal [14]: parameter uncertainty. Cartea et al. [15] book and Cartea–Jaimungal–Walton [17] (last look).
- Guéant [26, 27] (book 2016; "Optimal market making" 2017, Applied Mathematical Finance 24(2):112–154): multi-asset extensions for both objective types, again reducing to ODEs; route for the multi-asset version of the present model.
- Bergault–Guéant [11] (Math. Finance 31(1):279–322, 2021): trade-size distribution and size-dependent quotes; Lemma 1 is taken from it; the finite-difference structure of (HJ) is "like in the infinite-dimensional ODE of [11]". Bergault–Evangelista–Guéant–Vieira [10] and Guéant–Manziuk [25] for high-dimensional approximations.
- No numerical comparison with AS/GLFT/CJ strategies is made; the comparison reported is of the model's spread (0.32 bps) against the observed interbank spread (0.38 bps).
# Market-making papers: fact notes, part 2

Source files: /Users/vm/book/sources/papers/lit/arxiv_1206.4810.txt, arxiv_1806.05849.txt, arxiv_2407.17393.txt, arxiv_2508.16588.txt. All formulas transcribed from the text extraction; where the extraction scrambled a formula it has been rebuilt from context and marked "(reconstructed)".

---

## 1. Pietro Fodra and Mauricio Labadie (2012), "High-frequency market-making with inventory constraints and directional bets", arXiv:1206.4810v1 [q-fin.TR], 21 Jun 2012. Preprint; no journal venue stated. Both authors at EXQIM (Paris); Fodra also Université Paris-Diderot.

### Model (Section 2)

- Mid-price: Itô diffusion, eq. (1): dS(t) = b(t, S(t)) dt + σ(t, S(t)) dW(t), W a standard Brownian motion on (Ω, F, F=(F_t)_{0≤t≤T}, P). S(t) is Markov; the mid-price is assumed unaffected by the market-maker's own quotes.
- Controls: ask and bid quotes p+(t), p−(t), expressed as distances to mid, δ+(t) := p+(t) − S(t), δ−(t) := S(t) − p−(t); assumed predictable processes. Bid-ask spread δ+ + δ− ≥ 0. For tractability δ± ∈ R is allowed (no boundary at 0); in simulations δ± ≤ 0 is interpreted as a market order executed at the mid-price (Figures 1-2).
- State: mid-price s = S(t), inventory Q(t) ∈ Z, cash X(t) ∈ R, time t ∈ [0,T].
- Dynamics: dQ(t) = dN−(t) − dN+(t); dX(t) = (S(t) + δ+) dN+(t) − (S(t) − δ−) dN−(t), where N± are independent Poisson processes with intensities λ±(δ±), δ ↦ λ±(δ) decreasing. Each fill is one share.
- Intensity: following Avellaneda-Stoikov (citing Potters-Bouchaud), λ±(δ) = A e^{−kδ} (Section 2, eq. (6)).
- PNL(t) = X(t) + Q(t) S(t).
- Objective: value function u(t,s,q,x) := max_{(δ+,δ−)} E_{t,s,q,x}[ φ(S(T), Q(T), X(T)) ] for a terminal utility φ(s,q,x).
- HJB, eq. (5)/(6): (∂_t + L) u + max_{δ+} A e^{−kδ+} [u(t,s,q−1,x+(s+δ+)) − u(t,s,q,x)] + max_{δ−} A e^{−kδ−} [u(t,s,q+1,x−(s−δ−)) − u(t,s,q,x)] = 0, u(T,s,q,x) = φ(s,q,x), with L := b(t,s) ∂_s + (1/2) σ²(t,s) ∂_ss (eq. (2)). Sup attained and solution unique if b, σ Lipschitz and jump dynamics bounded.
- Solution method: ansatz on u from the form of φ; compute implicit controls; plug back to get a "verification equation"; solve by Feynman-Kac. If the exact ansatz fails, linearise the jump functional (first-order Taylor/Fréchet derivative) to obtain a sub-solution u̲ ≤ u whose controls are explicit ("controls that minimise potential losses").
- Outputs reported as spread ψ* := δ+* + δ−* and indifference price r* := (p+* + p−*)/2 = s + (δ+* − δ−*)/2.
- Constraints: none on δ± beyond the reinterpretation above; no inventory bounds; no market orders in the model proper (only in the simulation reinterpretation).

### Main results

Theorem 1 (Section 3, linear utility φ = x + qs, value (8)): with ansatz (9) u = x + θ0(t,s) + q θ1(t,s),
- δ±* = 1/k ± (E_{t,s}[S(T)] − s), ψ* = 2/k, r* = E_{t,s}[S(T)] (θ1 = E_{t,s}[S(T)] solves (12); θ0 solves (11): (∂_t + L)θ0 + (2A/(ek)) cosh[k(θ1 − s)] = 0, θ0(T,s)=0).
- Unique solution u(t,s,q,x) = x + (2A/(ek)) E_{t,s}[∫_t^T cosh(k(θ1(ξ,S(ξ)) − S(ξ))) dξ] + q E_{t,s}[S(T)].
- Lower bound u ≥ u̲ := x + (2A/(ek))(T − t) + q E_{t,s}[S(T)], with equality iff s = E_{t,s}[S(T)], i.e. iff S is a martingale; then r* = S(t), δ±* = 1/k, u = x + qs.
- Remark: the martingale is the worst price dynamic for this utility; the separation into q⁰ and q¹ equations is justified a posteriori by uniqueness, not by perturbation in q (contrasting with the A-S expansion). Finiteness condition (13): E_{t,s}[∫_t^T cosh(k(θ1 − S)) dξ] < ∞; sufficient: E_{t,s}[S(T)] affine in s and finite MGF for all λ (Gaussian Markov processes: ABM with drift, Ornstein-Uhlenbeck); fails for geometric BM with drift.

Theorem 2 (Section 4, φ = x + qs − η q², η ≥ 0, value (14)): ansatz (15) u = x + θ0 + qθ1 − η q² θ2. Controls in terms of θ's: δ±* = 1/k + ηθ2 ± (θ1 − s − 2qηθ2), ψ* = 2/k + 2ηθ2, r* = θ1 − 2ηqθ2. Jump functional J_q(δ+*,δ−*) := (A/(ek))(e^{1−kδ+*} + e^{1−kδ−*}); first-order expansion (A/(ek))(4 − k(δ+*+δ−*)) + O(|1−kδ+*|² + |1−kδ−*|²) = (A/(ek))(2 − kηθ2) + O(...) (as printed). Linearised equations (16)-(18) give θ2 = 1, θ1 = E_{t,s}[S(T)], θ0(t) = (A/(ek))(2 − kη)(T − t). Since (A/(ek))(e^{1−kδ+} + e^{1−kδ−}) ≥ (A/(ek))(4 − k(δ+ + δ−)), the linear-jump solution is a sub-solution.
- Result: u̲ := x + (A/(ek))(2 − kη)(T − t) + q E_{t,s}[S(T)] − η q² is a sub-solution, u ≥ u̲; controls δ±* = 1/k + η ± (E_{t,s}[S(T)] − s − 2qη), ψ* = 2/k + 2η, r* = E_{t,s}[S(T)] − 2ηq.

Theorem 3 (general penalty φ = x + qs − η q² π(s), value (19), π continuous, non-decreasing, non-negative for s ≥ 0; π ≡ 1 recovers Theorem 2, π(s) = s² is the mean-variance criterion): θ2(t,s) = E_{t,s}[π(S(T))], θ1 = E_{t,s}[S(T)], θ0 = (2A/(ek))(T−t) − (ηA/e) E_{t,s}[∫_t^T θ2(ξ,S(ξ)) dξ]. Sub-solution u̲ = x + θ0 + q E_{t,s}[S(T)] − η q² θ2. Controls: δ±* = 1/k + η ± (E_{t,s}[S(T)] − s − 2qη E_{t,s}[π(S(T))]), ψ* = 2/k + 2η, r* = E_{t,s}[S(T)] − 2ηq E_{t,s}[π(S(T))].
- Remarks: for η > 0 the spread widens and r* shifts down (up) for positive (negative) inventory; linearised jump is independent of q, so no asymptotics in q needed; for Gaussian or martingale S, π ≡ 1 suffices; for GBM, π(s) = s². Maximum principle: u̲_η ≤ u_η ≤ u_0, so u_η bounded if E_{t,s}[S(T)] = α(t) + β(t) s.

Theorem 4 (Section 5, exponential utility φ = −exp{−γ(x + qs − η q²)}, value (32); assumes dS = b(t,S) dt + σ(t) dW and E_{t,s}[S(T)] = α(t,T) + s β(t,T)): ansatz (25) u = −exp{−γ(x + θ(t,s,q))}, θ = θ0(t) + qθ1(t,s) + q²θ2(t). HJB for θ, eq. (26): (∂_t + L)θ − (1/2)σ²γ(∂_sθ)² + (A/γ) max_{δ+} e^{−kδ+}[1 − exp{−γ(s + δ+ − θ1 + (1−2q)θ2)}] + (A/γ) max_{δ−} e^{−kδ−}[1 − exp{−γ(−s + δ− + θ1 + (1+2q)θ2)}] = 0 (reconstructed; the extraction prints the second A/γ factor inconsistently). Jump functional (28): J_q := (A/(k+γ))(e^{−kδ+*} + e^{−kδ−*}); first order (A/(k+γ))(2 − k(δ+*+δ−*)) = (2A/(k+γ))(1 − (k/γ) log(1 + γ/k) + kθ2) + O(...). Equations (29)-(31) (and (33) with penalty) give
- θ1(t,s) = E_{t,s}[S(T)],
- θ2(t) = −η − (1/2) γ ∫_t^T σ²(ξ) β²(ξ,T) dξ,
- θ0(t) = (2A/(k+γ))(1 − (k/γ) log(1 + γ/k) − kη)(T − t) − (kγA/(k+γ)) ∫_t^T {∫_ζ^T σ²(ξ) β²(ξ,T) dξ} dζ.
- Controls, eq. (27): δ±* = (1/γ) log(1 + γ/k) − θ2 ± (θ1 − s + 2qθ2), ψ* = (2/γ) log(1 + γ/k) − 2θ2, r* = θ1 + 2qθ2. u̲ = −exp{−γ(x + θ)} is a sub-solution, u ≥ u̲.
- Remark: with η = 0 the inventory penalty θ2 → 0 as t → T, which is not strong enough to force flat end-of-day inventory; hence η > 0 is needed.

Examples (Section 5):
- ABM with drift dS = b dt + σ dW: E_{t,s}[S(T)] = s + b(T−t), θ1 = s + b(T−t), θ2 = −η − (1/2)γσ²(T−t); δ±* = (1/γ) log(1+γ/k) + η + (1/2)γσ²(T−t) ± (b(T−t) − q[2η + γσ²(T−t)]); ψ* = (2/γ) log(1+γ/k) + 2η + γσ²(T−t); r* = s + b(T−t) − q(2η + γσ²(T−t)). With b = η = 0 this is exactly Avellaneda-Stoikov.
- Ornstein-Uhlenbeck dS = a(µ − S) dt + σ dW: E_{t,s}[S(T)] = s e^{−a(T−t)} + µ(1 − e^{−a(T−t)}); θ2 = −η − (γσ²/(4a))(1 − e^{−2a(T−t)}); δ±* = (1/γ) log(1+γ/k) + η + (γσ²/(4a))(1 − e^{−2a(T−t)}) ± ((µ − s)(1 − e^{−a(T−t)}) − q[2η + (γσ²/(2a))(1 − e^{−2a(T−t)})]); ψ* = (2/γ) log(1+γ/k) + 2η + (γσ²/(2a))(1 − e^{−2a(T−t)}); r* = s e^{−a(T−t)} + µ(1 − e^{−a(T−t)}) − q[2η + (γσ²/(2a))(1 − e^{−2a(T−t)})].

Lehalle's approach extended (Section 5, "Solving the nonlinear equation"): for dS = b(t) dt + σ(t) dW with b, σ uniformly bounded, ansatz (34) u = −exp{−γ(x+qs)} v_q(t)^{−γ/k}; optimal quotes δ+* = (1/γ) log(1+γ/k) + (1/k) log(v_q(t)/v_{q−1}(t)), δ−* = (1/γ) log(1+γ/k) − (1/k) log(v_{q+1}(t)/v_q(t)); v solves the infinite ODE system (35): v_q'(t) = ((kγq²/2) σ²(t) − γ q b(t)) v_q(t) − A(1 + γ/k)^{−1−k/γ} (v_{q+1}(t) + v_{q−1}(t)), v_q(T) = 1. Existence/uniqueness/positivity shown non-constructively via Cauchy-Picard on E = ℓ^∞(Z), F := {v ∈ E : sup_q q² v_q < ∞} (37); GLFT's framework corresponds to the Hilbert spaces (38) E = ℓ²(Z), F = {Σ q² v_q < ∞}. The ansatz (34) rules out s-dependent drift/volatility (OU, GBM).

### Numerical parameters and results (Sections 6-7)

Simulation parameters: OU mid-price dS = a(µ − S) dt + σ dW; k = 100, A = 1500, T = 1 (one trading day), n = 1000 quote updates per day ("approx. once every 30 seconds"), S(0) = 1, σ = 0.05 (daily volatility 5%), a = 1, η = 0.0001; µ ∈ {0.98, 1.00, 1.02} (bets of −2%, 0, +2%). Linear spread is constant ψ* = 0.0202; exponential spread is time-dependent. Four strategies: linear/exponential utility × mean-reverting (MR, OU with correct µ) / martingale (ABM, no bet). Figures 3-5: one path each for µ = 0.98, 1.00, 1.02 (e.g. Fig. 3: inventory q = −170 at t = 0.2; Fig. 5: q = 50 on (0, 0.10), q = −90 at t = 0.55).

Section 7: 100,000 simulations, η ∈ {0, 0.0001, 0.001}, γ = 1, µ ∈ {0.98, 1.00, 1.02}. Tables 1A-3C report PNL mean, std dev, "Sharpe" (= mean/std dev), skewness, kurtosis, Jarque-Bera, VaR 5%, VaR 1%; inventory mean, std dev, skewness, kurtosis, Jarque-Bera, Q(T) 90% interval; columns linear ABM / linear MR / exp ABM / exp MR.

Table 1A (µ = 0.98, η = 0): PNL mean 11.039 / 14.290 / 10.668 / 11.084; std 1.013 / 13.678 / 0.356 / 0.520; Sharpe 10.90 / 1.04 / 29.97 / 21.32; skew 0.075 / −0.550 / 0.026 / −1.008; kurt 5.721 / 4.692 / 3.043 / 6.176; JB 30947.9 / 16970.7 / 19.1 / 58949.6; VaR5% 9.430 / −10.909 / 10.086 / 10.177; VaR1% 8.346 / −25.726 / 9.842 / 9.465. Inv mean 0.087 / −333.297 / 0.004 / −3.311; std 33.258 / 418.200 / 7.672 / 15.227; skew −0.005 / 0.622 / 0.003 / 0.007; kurt 2.981 / 2.346 / 3.001 / 3.010; JB 1.8 / 8232.0 / 0.2 / 1.3; Q(T) 90% [−55,55] / [−847,463] / [−13,13] / [−28,22].

Table 1B (µ = 0.98, η = 0.0001): PNL mean 10.982 / 11.576 / 10.607 / 10.945; std 0.412 / 1.541 / 0.347 / 0.444; Sharpe 26.66 / 7.51 / 30.57 / 24.65; skew 0.023 / −2.164 / 0.038 / −0.605; kurt 3.016 / 11.418 / 3.007 / 4.460; JB 10.2 / 373263.9 / 24.7 / 14982.6; VaR5% 10.308 / 8.640 / 10.041 / 10.183; VaR1% 10.026 / 5.794 / 9.809 / 9.691. Inv mean −0.020 / −1.739 / 0.008 / −0.785; std 5.025 / 8.428 / 4.574 / 5.696; skew 0.006 / 0.004 / −0.001 / −0.003; kurt 3.024 / 2.995 / 2.965 / 3.000; JB 3.0 / 0.4 / 5.2 / 0.2; Q(T) 90% [−8,8] / [−16,12] / [−8,8] / [−10,9].

Table 1C (µ = 0.98, η = 0.001): PNL mean 10.435 / 10.494 / 10.000 / 10.234; std 0.336 / 0.364 / 0.324 / 0.342; Sharpe 31.06 / 28.83 / 27.47 / 29.92; skew 0.023 / −0.158 / 0.037 / −0.034; kurt 3.013 / 3.306 / 3.021 / 3.073; JB 9.5 / 806.5 / 24.3 / 41.2; VaR5% 9.886 / 9.889 / 9.470 / 9.672; VaR1% 9.659 / 9.594 / 9.252 / 9.426. Inv mean −0.001 / −0.018 / 0.005 / −0.020; std 1.667 / 1.680 / 1.674 / 1.673; skew −0.011 / −0.014 / −0.010 / −0.001; kurt 3.004 / 3.030 / 3.022 / 3.029; JB 2.2 / 7.1 / 3.6 / 3.5; Q(T) 90% [−3,3] all.

Table 2A (µ = 1.00, η = 0): PNL mean 11.030 / 13.457 / 10.670 / 11.039; std 0.992 / 11.708 / 0.356 / 0.501; Sharpe 11.12 / 1.15 / 29.97 / 22.03; skew 0.014 / −0.676 / 0.022 / −0.864; kurt 5.666 / 5.176 / 2.996 / 5.632; JB 29607.8 / 27355.7 / 8.4 / 41315.1; VaR5% 9.460 / −8.180 / 10.086 / 10.167; VaR1% 8.368 / −22.205 / 9.850 / 9.524. Inv mean −0.021 / 0.055 / −0.013 / 0.031; std 33.126 / 468.213 / 7.682 / 15.245; skew −0.009 / 0.000 / 0.007 / 0.007; kurt 2.990 / 1.849 / 3.024 / 2.988; JB 1.8 / 5523.2 / 3.2 / 1.5; Q(T) 90% [−55,55] / [−732,731] / [−13,13] / [−25,25].

Table 2B (µ = 1.00, η = 0.0001): PNL mean 10.982 / 11.453 / 10.606 / 10.913; std 0.411 / 1.317 / 0.345 / 0.433; Sharpe 26.72 / 8.70 / 30.74 / 25.20; skew 0.029 / −2.070 / 0.036 / −0.554; kurt 3.031 / 10.934 / 2.992 / 4.443; JB 17.7 / 333649.4 / 22.1 / 13802.7; VaR5% 10.312 / 8.956 / 10.043 / 10.178; VaR1% 10.037 / 6.601 / 9.813 / 9.699. Inv mean −0.006 / −0.046 / 0.016 / −0.018; std 5.034 / 8.378 / 4.570 / 5.664; skew −0.003 / 0.006 / 0.008 / −0.001; kurt 2.992 / 2.974 / 3.008 / 2.969; JB 0.5 / 3.4 / 1.5 / 4.0; Q(T) 90% [−8,8] / [−14,14] / [−7,8] / [−9,9].

Table 2C (µ = 1.00, η = 0.001): PNL mean 10.436 / 10.483 / 10.000 / 10.226; std 0.335 / 0.356 / 0.325 / 0.338; Sharpe 31.15 / 29.45 / 30.77 / 30.25; skew 0.031 / −0.097 / 0.031 / −0.023; kurt 3.001 / 3.162 / 2.988 / 3.069; JB 15.5 / 266.4 / 16.5 / 28.6; VaR5% 9.888 / 9.889 / 9.469 / 9.668; VaR1% 9.658 / 9.623 / 9.246 / 9.431. Inv mean −0.011 / −0.009 / 0.005 / 0.006; std 1.673 / 1.684 / 1.672 / 1.676; skew 0.006 / −0.004 / −0.001 / 0.002; kurt 3.026 / 2.992 / 3.025 / 3.026; JB 3.6 / 0.5 / 2.7 / 3.0; Q(T) 90% [−3,3] all.

Table 3A (µ = 1.02, η = 0): PNL mean 11.038 / 14.230 / 10.670 / 11.081; std 1.011 / 13.653 / 0.356 / 0.522; Sharpe 10.92 / 1.04 / 29.97 / 21.23; skew 0.015 / −0.554 / 0.021 / −0.987; kurt 5.638 / 4.702 / 2.986 / 5.941; JB 29009.6 / 17181.5 / 8.0 / 52288.0; VaR5% 9.435 / −10.866 / 10.084 / 10.168; VaR1% 8.332 / −26.196 / 9.849 / 9.451. Inv mean 0.045 / 335.118 / −0.013 / 3.297; std 33.253 / 417.302 / 7.641 / 15.295; skew 0.008 / −0.626 / −0.003 / 0.006; kurt 3.004 / 2.358 / 3.024 / 2.992; JB 1.2 / 8241.5 / 2.5 / 0.9; Q(T) 90% [−55,55] / [−459,847] / [−13,13] / [−22,28].

Table 3B (µ = 1.02, η = 0.0001): PNL mean 10.982 / 11.581 / 10.605 / 10.945; std 0.412 / 1.517 / 0.345 / 0.446; Sharpe 26.66 / 7.63 / 30.74 / 24.54; skew 0.031 / −2.074 / 0.028 / −0.647; kurt 3.052 / 10.611 / 3.011 / 4.642; JB 27.2 / 313076.3 / 13.9 / 18207.8; VaR5% 10.308 / 8.659 / 10.039 / 10.182; VaR1% 10.026 / 5.977 / 9.807 / 9.662. Inv mean −0.003 / 1.712 / 0.005 / 0.795; std 5.024 / 8.420 / 4.574 / 5.681; skew 0.001 / −0.005 / 0.010 / 0.008; kurt 3.006 / 2.976 / 2.993 / 2.980; JB 0.2 / 2.8 / 1.9 / 2.8; Q(T) 90% [−8,8] / [−12,16] / [−7,8] / [−9,10].

Table 3C (µ = 1.02, η = 0.001): PNL mean 10.436 / 10.495 / 10.000 / 10.234; std 0.335 / 0.365 / 0.326 / 0.342; Sharpe 31.15 / 28.75 / 30.67 / 29.92; skew 0.038 / −0.154 / 0.033 / −0.061; kurt 3.004 / 3.348 / 2.990 / 3.103; JB 24.0 / 901.2 / 18.5 / 106.9; VaR5% 9.890 / 9.889 / 9.468 / 9.669; VaR1% 9.666 / 9.598 / 9.252 / 9.414. Inv mean 0.006 / 0.022 / −0.006 / 0.018; std 1.678 / 1.677 / 1.672 / 1.671; skew 0.002 / −0.001 / −0.018 / −0.001; kurt 3.001 / 3.030 / 3.027 / 3.023; JB 0.0 / 3.8 / 8.5 / 2.2; Q(T) 90% [−3,3] all.

Authors' summary of Tables 1A-3C: as η increases, "Sharpe" rises by a factor of 3 (linear ABM), 26 (linear MR), 1.5 (exp MR), no significant change (exp ABM); inventory std falls by a factor of 18 (linear ABM), 230 (linear MR), 4 (exp ABM), 8 (exp MR); PNL mean falls −5% (linear ABM), −25% (linear MR), −6% (exp ABM), −7% (exp MR); no PNL distribution is normal; inventory distributions have low JB.

Table 5 (20,000 MC simulations, µ = 1.00, linear MR vs martingale as function of η; columns Martingale / η=0 / η=0.0001 / η=0.0004 / η=0.001): mean 11.035 / 13.386 / 11.452 / 10.930 / 10.474; std 1.002 / 11.800 / 1.320 / 0.473 / 0.356; Sharpe 11.01 / 1.13 / 8.68 / 23.11 / 29.42; skew 0.009 / −0.645 / −2.037 / −0.810 / −0.131; kurt 5.754 / 5.153 / 10.346 / 5.100 / 3.189; JB 6,322.0 / 5,250.2 / 58,797.2 / 5,863.1 / 86.6; VaR5% 9.447 / −8.343 / 9.001 / 10.115 / 9.882; VaR1% 8.306 / −22.297 / 6.435 / 9.502 / 9.599; Q(T) 90% [−55,56] / [−730,732] / [−14,14] / [−4,4] / [−3,3]. Authors: martingale → linear MR with η = 0.001 trades 5% of PNL for Sharpe ×2.7, VaR(5%) −8%, VaR(1%) −15%, inventory risk −95%. (Figure 6 histograms.)

Table 6 (20,000 MC, η = 0, µ = 1.00, exp MR as function of γ; columns linear martingale / γ=0.1 / γ=0.3 / γ=0.7 / γ=1): mean 11.023 / 12.609 / 11.581 / 11.193 / 11.039; std 0.977 / 3.862 / 1.230 / 0.611 / 0.493; Sharpe 11.06 / 3.26 / 9.42 / 18.32 / 22.39; skew 0.055 / −2.348 / −1.881 / −1.254 / −0.808; kurt 5.411 / 13.242 / 10.143 / 6.939 / 5.185; JB 4,853.1 / 105,790.2 / 54,307.3 / 18,172.4 / 6,154.9; VaR5% 9.421 / 6.225 / 9.273 / 10.044 / 10.186; VaR1% 8.330 / 0.658 / 7.277 / 9.106 / 9.572; Q(T) 90% [−55,55] / [−205,209] / [−73,73] / [−34,34] / [−25,25]. Authors: vs linear martingale, exp MR γ = 1 has Sharpe ×2, VaR(5%) −8%, VaR(1%) −14%, inventory risk −50%, with no PNL sacrifice. (Figure 7.)

Table 7 (20,000 MC, µ = 1.00; columns γ=0.3 / η=0.0001 / % change of linear MR relative to exp MR; the caption says "linear MR η = 0.001" while the column header says η = 0.0001): mean 11.629 / 11.452 / −1.53; std 1.235 / 1.320 / 6.91; Sharpe 9.42 / 8.68 / −7.86; skew −1.832 / −2.037 / 11.21 (absolute); kurt 10.165 / 10.346 / 1.78; JB 53967.9 / 58797.1 / 8.95; VaR5% 9.305 / 9.001 / 3.27; VaR1% 7.281 / 6.435 / 11.63; Q(T) 90% [−72,74] / [−14,14] / −80.8. Authors: exp MR inventory about 5 times larger than linear MR. (Figure 8.)

Abstract claims: vs martingale benchmark, a market-maker can increase average PNL by more than 15% with large inventory/PNL risk, or give up 5% of benchmark PNL for inventory/PNL control and a Sharpe ratio increase by a factor bigger than 2. Conclusions: directional bets improve PNL up to 25% over the martingale benchmark.

### Data used

None. All results are Monte Carlo simulations.

### Requirements on a trading system

- Observe mid-price S(t), own inventory Q(t), time to close T − t. Quotes δ±* are explicit functions of (t, s, q).
- Recompute quotes each decision step; simulation uses n = 1000 updates over T = 1 (≈ every 30 s on a trading day).
- Parameters to estimate: A, k (exponential fill intensity), drift model parameters (b, or a and µ for OU), σ (only for the exponential utility); choose η (and γ for exponential utility). Authors note the linear-utility controls are independent of σ, "which is very hard to estimate for high-frequency data", so the linear case is easier to calibrate.
- Execution assumptions: fills are Poisson with intensity A e^{−kδ} per unit-size order; no queue position; own quotes do not move the mid; δ± ≤ 0 interpreted as a market order executed at mid (zero market spread, cost |δ±|); no latency.

### Limitations stated by the authors (Section 8, "Further developments")

- No market orders in the model; simulation assumes market spread zero and impact cost |δ±|.
- No market-impact analysis; market spread not a state variable; improving best quotes would move mid by half a tick.
- Framework not easily extended to joint limit/market orders (cf. Guilbaud-Pham).
- Continuous mid-price assumption requires the market-maker's spread to be large relative to tick; invalid for futures with spread 1-2 ticks.
- S(t) Markov, zero autocorrelation; non-local generators (fractional BM, multifractal, Hawkes) break the Feynman-Kac approach.
- Theorems 2-4 give controls optimal for a sub-solution (lower bound), not for the true HJB solution; "there is no solution with the chosen ansatz" without the jump linearisation.
- Finiteness of the value function needs E_{t,s}[S(T)] affine in s (excludes GBM with π ≡ 1).

### Relation to Avellaneda-Stoikov (2008) and Guéant-Lehalle-Fernandez-Tapia

- Explicitly an extension of both (abstract; Section 1). Adopts their framework: Itô mid-price, Poisson fills with A e^{−kδ}, exponential utility, HJB (originally Ho-Stoll 1981).
- Extends A-S from Brownian mid-price to any Markov process with E_{t,s}[S(T)] affine in s (Theorem 4) and adds the inventory penalty η; A-S is recovered with b = η = 0 in the ABM example.
- Claims the A-S perturbation expansion in q is "a very rough approximation" (q is discrete, as GLFT pointed out); instead justifies the q-separation by uniqueness / maximum principle.
- Extends GLFT's ODE system (35) to time-dependent b(t), σ(t), proves existence non-constructively (Cauchy-Picard on ℓ^∞), notes GLFT's ℓ² framework and constructive spectral asymptotics, and states the GLFT ansatz cannot be extended to s-dependent coefficients (OU, GBM).
- Cites GLFT as "Dealing with inventory risk, Preprint 2011".

---

## 2. Xuefeng Gao and Yunhan Wang, "Optimal Market Making in the Presence of Latency", arXiv:1806.05849v3 [q-fin.TR], 17 Mar 2020 (v1 2018). Venue not stated in text (acknowledges two anonymous reviewers; supported by Hong Kong RGC Grants 24207015 and 14201117). Gao: Department of Systems Engineering and Engineering Management, The Chinese University of Hong Kong.

### Model (Section 2, Appendix A)

- Asset: large-tick asset, bid-ask spread exogenously fixed at one tick. Mid-price is a compound Poisson process, eq. (2.1): p(t) = p(0) + Σ_{i=1}^{N(t)} X_i, N Poisson with rate λ, X_i i.i.d. ±1 tick with probability 0.5 each. Best ask = p(t) + 0.5, best bid = p(t) − 0.5 (ticks).
- Latency: constant absolute latency Δτ ∈ [0, Δt), defined (following Hasbrouck-Saar 2013; Cartea-Sánchez-Betancourt 2018) as "the time delay between an exchange sending market data to a trader, the trader processing information and deciding to trade, and the exchange receiving the order from the trader". Footnote 3: Δτ > Δt would require MDPs with delays (out of scope).
- Timing: horizon [0,T]; decision epochs t_i := i·Δt, i = 0,...,N (eq. (2.2)); orders sent at t_i reach the book at t_{i+} := t_i + Δτ; N = ⌊(T − Δτ)/Δt⌋; at t_N the maker unwinds with a market order arriving at t_{N+} = N·Δt + Δτ ≤ T.
- Orders: one unit (e.g. 100 shares) per side; at most one outstanding ask and one outstanding bid. Actions per side: (i) cancel + new order at relative price, (ii) cancel only, (iii) do nothing. Action pair (δ+, δ−), δ± ∈ Z̄ ∪ {o}: δ+ ∈ Z quotes ask at p + 0.5 + δ+ with cancellation of the old ask; δ+ = ∞ cancel only; δ+ = −∞ sell market order with cancellation; δ+ = o do nothing. Bid: δ− ∈ Z quotes at p − 0.5 − δ−; symmetric conventions.
- Execution (Section 2.2), ask side: (1) if limit price ≤ best bid at arrival, executed immediately at the best bid at arrival (can happen when mid moves up during latency); (2) else enters book and fills either (a) when sitting at best ask and the best bid jumps up one tick through it ("adverse selection", trade-through), or (b) when cumulative time at best ask exceeds an Exp(λ+) variable — the "uninformed" buy flow hit rate. λ− analogous for bids. The λ± flows are independent of each other and of the price; they "may depend on λ and Δτ" but this is suppressed.
- State: s(t) := (w(t), p(t), q(t), r+(t), r−(t)) ∈ Z³ × Z̄²: wealth, mid, inventory, relative prices of outstanding ask (p + 0.5 + r+) and bid (p − 0.5 − r−), r± = ∞ meaning none. State space S: q̲ ≤ q ≤ q̄ (integers q̲ < −1, q̄ > 1), r± ≥ 0, and r+ = ∞ if q = q̲, r− = ∞ if q = q̄. Order book depth, queue position, signals are not in the state (for tractability).
- Admissible actions A_s (A.1, eqs. (A1)-(A3)): near the lower bound (set S̲ := {q = q̲} if Δτ = 0; {q = q̲ or (q = q̲ + 1 and r+ < ∞)} if Δτ > 0) actions are {∞, o} × Z̄^o ∪ Z̄^o × {−∞}; symmetrically near the upper bound; otherwise Z̄^o × Z̄^o.
- Dynamics (A.2), for i = 0..N−1, Δp_i := p(t_{i+}) − p(t_i), Δp_{i+} := p(t_{i+1}) − p(t_{i+}):
  w_{i+1} = w_i + (p_i + 0.5 + r_i+) 1_{fill_i+} − (p_i − 0.5 − r_i−) 1_{fill_i−} + p^{fill+}_{i+} 1_{fill_{i+}+} − p^{fill−}_{i+} 1_{fill_{i+}−} (A4); p_{i+1} = p_i + Δp_i + Δp_{i+} (A5); q_{i+1} = q_i − 1_{fill_i+} + 1_{fill_i−} − 1_{fill_{i+}+} + 1_{fill_{i+}−} (A6); r±_{i+1} = (1 − 1_{out±}) · ∞ + 1_{out±} r^{out±}_{i+1} (A7), with p^{fill±}_{i+} := p_i ± max{0.5 + δ_i±, −0.5 ± Δp_i} if δ_i± ∈ Z, p_i ± (0.5 + r_i±) if δ_i± = o; r^{out±}_{i+1} = δ_i± ∓ (Δp_i + Δp_{i+}) (new order) or r_i± ∓ (Δp_i + Δp_{i+}) (do nothing). Final step (A8)-(A11): unwind only.
- Terminal wealth (2.4): W := w_{N+} + p_{N+} q_{N+} − 0.5|q_{N+}| (unwind at best bid/ask, no price impact).
- Objective (2.5): v_0(s) := sup_π E^π[W | s_0 = s] over Markov policies π = (f_0,...,f_N), f_i(s) ∈ A_s. Risk-neutral. No fees/rebates, no price impact, no order size decisions. Bellman equation (2.7): v_{N+}(s) = w + pq − 0.5|q|; v_N(s) = E[v_{N+}(s_{N+}) | s_N = s]; v_i(s) = sup_{(δ+,δ−) ∈ A_s} E^{(δ+,δ−)}[v_{i+1}(s_{i+1}) | s_i = s]. Bounding function C(|w| + |p| + 1).

### Value of an order (Section 3)

Order with relative price x sent on time-0 information; placement confirmed after delay t'_1; fundamental value = mid at t'_1 + t'_2. Eq. (3.1): H±(t'_1, t'_2, x) = E[(max{0.5 + x ∓ Δp[0,t'_1], −0.5} ∓ Δp[t'_1, t'_1 + t'_2]) · 1_{fill±_{t'_1,t'_2,x}}]. H±(·,·,∞) ≡ 0; H±(·,·,−∞) ≡ −0.5 (market order pays half-spread).

### Main results (Section 4)

Theorem 4.1 (for t'_1 ≥ 0, t'_2 > 0, δ± ∈ Z̄):
(a) eq. (4.1): H±(0, t'_2, δ±) = (λ±/(λ± + λ/2) − 0.5) · E[1_{fill±_{0,t'_2,δ±}}] for δ± ≥ 0; = −0.5 for δ± < 0. Interpretation: value = (spread capture − adverse selection cost) × fill probability; conditional expected profit given fill = (λ+/(λ+ + λ/2))·0.5 + ((λ/2)/(λ+ + λ/2))·(−0.5).
(b) eq. (4.2): H±(t'_1, t'_2, δ±) = E[H±(0, t'_2, δ± ∓ Δp[0, t'_1])] — latency perturbs the quote by the price move in the latency window.
(c) H±(t'_1, t'_2, δ±) ≤ 0 for all δ± ∈ Z iff λ± ≤ λ/2.

Theorem 4.2 (value-function structure): v_{N+}(s) = w + pq − 0.5|q|; v_i(s) = w + pq + g_i(q, r+, r−) (4.4), with g_N = H+(0,Δτ,r+) + H−(0,Δτ,r−) − 0.5 E[|q − 1_{fill0+} + 1_{fill0−}| | (r+_0,r−_0) = (r+,r−)], and for i < N, g_i = max_{(δ+,δ−) ∈ A_s} G_i, G_i := E[g_{i+1}(q_1, r+_1, r−_1) | ...] + H+_act(r+, δ+) + H−_act(r−, δ−) (4.5)-(4.6), where (4.3) H±_act(r±, δ±) := H±(0, Δτ, r±) + H±(Δτ, Δt − Δτ, δ±) if δ± ∈ Z̄, := H±(0, Δt, r±) if δ± = o. Reduces the recursion from five to three state variables; the one-period reward is the order value of outstanding + new orders; terminal penalty −0.5|q|. With Δτ = 0 the value does not depend on (r+, r−) and the decomposition matches Cartea-Jaimungal (2015).

Theorem 4.3 (profitability; P := v_0(w,p,0,∞,∞) − w, eq. (4.7)): fix Δτ ≥ 0, λ, λ±, Δt, q̲, q̄. (1) If λ+ ≤ λ/2 and λ− ≤ λ/2 then P = 0 for any N ≥ 1. (2) If λ+ > λ/2 and λ− > λ/2 there is a finite N_min such that P = 0 for N < N_min and P > 0 for N ≥ N_min. Lemma B.1: P is non-decreasing in N. Proof of (2) uses an explicit alternating policy π̃ (quote at (δ^{+,M}, δ^{−,M}) with positive order values at even epochs when inventory is ±1, cancel at odd epochs, inventory stays in {−1,0,1}) giving (B14): g_2^π̃(±1) = (−0.5 − H±(Δτ,Δt,δ±,M)/p±)(1 − p±)^{K−1} + H±(Δτ,Δt,δ±,M)/p±, N = 2K, p± := P(fill of the order quoted at δ±,M within [Δτ, Δτ + Δt)) (B12)-(B13). Upper bound: N̄_min := 2 max{ ln[H+(Δτ,Δt,δ+,M) / (H+(Δτ,Δt,δ+,M) + 0.5 p+)] / ln(1 − p+), ln[H−(Δτ,Δt,δ−,M) / (H−(Δτ,Δt,δ−,M) + 0.5 p−)] / ln(1 − p−) } + 2 (reconstructed from the garbled display using (B14)), N̄_min ≥ N_min. Mixed cases (λ+ > λ/2 ≥ λ−) can go either way.

Qualitative conclusions: latency is an additional source of risk; new orders may land at undesired prices or be adversely filled on arrival (lower order value); outstanding orders that cannot be cancelled in time have negative value under unfavorable conditions and the loss grows with Δτ; the optimal policy frequently "does nothing" when outstanding orders are already well placed; quotes become asymmetric with nonzero inventory.

### Numerical parameters and results (Section 5, Appendix C)

Data: NASDAQ TotalView-ITCH message data via LOBSTER (https://lobsterdata.com/); stock General Electric (GE), 10:00 a.m.-4:00 p.m., Oct 3, 2016 ("randomly selected day"); Appendix C additionally uses GE for the fourth quarter of 2016. Table 1 (GE, Oct 3, 2016): spread 1 tick 88.236%, 2 ticks 11.757%, ≥ 3 ticks 0.007%. Average best-ask queue 8758 shares, best-bid queue 7727 shares.

Estimation (5.1.2): delete data when spread > 1 tick; λ = average mid-price jumps per minute → λ_GE = 1.56 per minute. A market order is "uninformed" if the mid does not change after it generates trades; total uninformed intensity split in half → λ+_GE = λ−_GE = 1.25 per minute (corresponds to always being at the front of the queue). For experiments: λ+ = λ− = 0.7 · λ+_GE = 0.875 per minute > 0.5 λ_GE; λ± assumed independent of Δτ in Section 5.

Figure 2 (one simulated path): q̲ = −4, q̄ = 4, Δτ = 0.02 seconds, Δt = 1 second, T = 600 seconds (100-minute window stated in text; figure caption says T = 600 seconds), λ = λ_GE, λ± = 0.7 λ+_GE; maker sent 129 ask orders and 35 bid orders; 13 asks and 13 bids executed; plotting code: quote value 15 = δ+ = o, −14 = δ− = o, y ∈ (−14,15) means δ+ = y − 1 (ask) or δ− = −y (bid); at t = 450 s inventory −2, action (δ+, δ−) = (4, 0).

Table 2 (value of new ask orders H+(Δτ, Δt − Δτ, δ+) in dollars; Δt = 4 seconds, λ = λ_GE, λ± = 0.7 λ+_GE): Δτ = 0.2 s: δ+ = 0: 1.48 × 10^−3; 1: 7.36 × 10^−5; 2: 1.31 × 10^−6; 3: 1.91 × 10^−8; 4: 1.27 × 10^−9. Δτ = 0.8 s: δ+ = 0: −2.79 × 10^−3; 1: 4.58 × 10^−5; 2: 1.20 × 10^−6; 3: 1.76 × 10^−8; 4: 6.49 × 10^−10. Max at δ+ = 0 for Δτ = 0.2 s and at δ+ = 1 for Δτ = 0.8 s; values ≈ 0 for δ+ > 4, ≈ −0.5 for δ+ < 0.

Figure 3: H+(0, Δτ, r+) for r+ = 0, 1 vs Δτ from 0 to 10 seconds, with λ = λ_GE, λ± = 0.4 λ+_GE < 0.5 λ_GE; all values negative, decreasing in Δτ (y-axis 0 to −0.02 dollars).

Figure 4: expected profit P vs Δτ ∈ [0, 0.5] seconds for λ± = 0.7 λ+_GE and λ± = 0.5 λ_GE; q̲ = −2, q̄ = 2, Δt = 0.5 seconds, T = 90 seconds, λ = λ_GE, N = 599 quotes (as stated in text); P ≡ 0 for λ± = 0.5 λ_GE; P non-increasing in Δτ, reaching zero for large Δτ (y-axis up to 2.5 × 10^−3 dollars).

Appendix C (estimating λ± for a hypothetical maker): eq. (B1 of App. C): P[p(t_exe) = p(0) | p(Δτ) = p(0), t_exe < t_firstmove] = λ−/(λ− + 0.5λ), t_firstmove := inf{t : p(t) = p(0) + 1}. Procedure: insert 500 artificial infinitesimal bid orders per day at the best bid (subject to latency), track under exchange matching rules (as in Moallemi-Yuan 2017); keep only orders with no mid move in the latency window; count Type I (filled, mid unchanged) n_1 and Type II (filled by price move) n_2; n_1/(n_1+n_2) ≈ λ−/(λ− + 0.5λ) so λ− ≈ (n_1/n_2)(λ/2). Table 3 (GE, 2016Q4, average ratio λ−/(0.5λ)): Δτ = 0 ms: 1.07; 10 ms: 1.04; 50 ms: 1.03; 100 ms: 1.02; 500 ms: 1.00; 1000 ms: 0.97; 2000 ms: 0.94.

Numerical method: backward recursion of Theorem 4.2 with truncation of state/action spaces and exhaustive search over (4.5).

### Requirements on a trading system

- Observe: mid-price (ticks), own inventory, own outstanding orders' relative prices r± (requires tracking whether resting orders were filled during the latency window). Queue position and book depth are not used.
- Decision cadence: periodic, every Δt (examples: 0.5 s, 1 s, 4 s), with one-unit orders, at most one per side; actions include cancel/replace, cancel, do-nothing, market order.
- Latency assumption: constant Δτ < Δt; outstanding orders may fill before cancellations arrive; new orders may be marketable on arrival.
- Parameters: λ (mid jump rate), λ± (uninformed hit rates, maker-specific and latency-dependent, Appendix C procedure), Δt, T, q̲, q̄ chosen by the maker. Profitability pre-check: λ± > λ/2.

### Limitations stated by the authors (Section 2.6, Section 6)

- Stylized MDP: no order-book state, queue position, or microstructure signals.
- Risk-neutral maker; under risk adjustment the profitability condition becomes only necessary.
- Competition not modelled directly; captured only via λ± which may decrease with latency.
- Constant latency; in practice latency is random and varies with conditions (e.g. quote/cancel bursts).
- Symmetric, memoryless price jumps; real high-frequency prices show autocorrelation.
- No fees/rebates, no price impact, no order-size decision; clean-up trade assumed to have no impact (valid if inventory bounds do not exceed best-quote depth).
- Δτ > Δt excluded.

### Relation to Avellaneda-Stoikov (2008) and Guéant-Lehalle-Fernandez-Tapia (2013)

- Both cited as part of the continuous-time stochastic-control literature using expected utility; this paper instead uses a discrete-time MDP, a compound Poisson mid-price, and explicit latency, and allows orders at any discrete price including market orders.
- Like A-S and Cartea et al. (2015), rebates and fees are omitted.
- Inventory bounds q̲, q̄ adopted "as standard in the literature (see e.g., Guéant et al. (2013); Cartea et al. (2015))".
- Closest models named: Fodra-Pham (2015) and Cartea et al. (2015) Ch. 10.2.2 (large-tick, post/not-post control at best quotes).

---

## 3. Robert Boyce, Martin Herdegen, Leandro Sánchez-Betancourt (2024), "Market Making with Exogenous Competition", arXiv:2407.17393v1 [q-fin.MF], 24 Jul 2024. "Preprint submitted to SIFIN" (SIAM Journal on Financial Mathematics), dated July 25, 2024. Affiliations: Imperial College London (Mathematics), University of Warwick (Statistics), University of Oxford (Mathematical Institute; Oxford-Man Institute). MSC 93E20, 91B70, 49L20; JEL C61, G11, G12.

### Model (Section 2)

- One "reference market maker" (she) optimises; all competing market makers follow a linear-in-inventory "rule of thumb" derived from the A-S/GLFT approximation (GLFT Proposition 3) and are therefore aggregated into a single competitor (he).
- Unaffected price: S_t = S_0 + σ W_t, t ∈ [0,T], W standard Brownian motion on (Ω, F, F, P).
- Reference controls: depths δ = (δ^a, δ^b), F-predictable, E[∫_0^T (|δ^a_t| + |δ^b_t|) dt] < ∞; quotes S^{δ,a}_t = S_t + δ^a_t, S^{δ,b}_t = S_t − δ^b_t.
- Competitor depths (2.1): δ̃^a_t = ã − β Q̃^δ_{t−} − Z_t, δ̃^b_t = b̃ + β Q̃^δ_{t−} + Z_t, with ã, b̃ > 0 base levels, β > 0, noise Z_t = σ_Z W^Z_t, σ_Z > 0, W^Z independent of W. Competitor quotes S̃^{δ,a} = S + δ̃^a, S̃^{δ,b} = S − δ̃^b; competitor mid S̃^δ_t = (S̃^{δ,a}_t + S̃^{δ,b}_t)/2 = S_t + (ã − b̃)/2 − β Q̃^δ_t − Z_t.
- Market orders: Poisson processes M^a, M^b with constant intensities λ^a, λ^b > 0. Fills of the reference maker: point processes N^{δ,a}, N^{δ,b}; fills of the competitor: Ñ^{δ,a}, Ñ^{δ,b}. Inventories Q^δ_t = N^{δ,b}_t − N^{δ,a}_t, Q̃^δ_t = Ñ^{δ,b}_t − Ñ^{δ,a}_t. Every market order is filled by one of the two.
- Fill intensities (2.2): Λ^a := λ^a min{exp(−κ(δ^a − δ̃^a + ι)), 1}, Λ^b := λ^b min{exp(−κ(δ^b − δ̃^b + ι)), 1}, κ > 0 decay rate, ι > 0 tick size. Posting one tick better than the competition fills with probability one; otherwise exponential decay in how much less generous she is. Classical A-S is δ̃^a = δ̃^b = 0, ι = 0. ι is then absorbed into ã, b̃ (so δ̃ denotes depths one tick more generous than the competitor's).
- Inventory constraints q̲ < 0 < q̄ (integers): no bid at q̲, no ask at q̄.
- Cash: X^δ_t = X_0 + ∫ (S_r + δ^a_r) dN^{δ,a}_r − ∫ (S_r − δ^b_r) dN^{δ,b}_r.
- Objective (linear-quadratic): J(δ) = E[X^δ_T + Q^δ_T S̃^δ_T − γ(Q^δ_T)² − φ ∫_0^T (Q^δ_r)² dr] = E[X^δ_T + Q^δ_T S_T + ((ã − b̃)/2 − β Q̃^δ_T − Z_T) Q^δ_T − γ(Q^δ_T)² − φ ∫_0^T (Q^δ_r)² dr]; γ terminal liquidation penalty, φ running inventory aversion. Terminal mark-to-market at the competitor's mid.
- Value function u(t,s,x,q,q̃,z) = sup_{δ ∈ A_t} u^δ; state variables t, s, x, q, q̃, z.

### Main results (Section 3)

- HJB (3.1): 0 = ∂_t u + (σ²/2) ∂_ss u + (σ_Z²/2) ∂_zz u − φq² + λ^a[u(t,s,x,q,q̃−1,z) − u] + λ^b[u(t,s,x,q,q̃+1,z) − u] + sup_{δ^a} λ^a min(e^{−κ(δ^a − ã + βq̃ + z)}, 1)[u(t,s,x+s+δ^a,q−1,q̃,z) − u(t,s,x,q,q̃−1,z)] 1_{q > q̲} + sup_{δ^b} λ^b min(e^{−κ(δ^b − b̃ − βq̃ − z)}, 1)[u(t,s,x−s+δ^b,q+1,q̃,z) − u(t,s,x,q,q̃+1,z)] 1_{q < q̄}; terminal u(T,...) = x + qs + ((ã − b̃)/2) q − γq² − βq̃q − zq. The jump terms compare "filled by competitor" vs "no order" and "filled by reference" vs "filled by competitor".
- Ansatz: u = x + qs − (β/2)q² − βq̃q − zq + g(t,q); c^a := δ^a + βq̃ + z − β/2, c^b := δ^b − βq̃ − z − β/2. Equation (3.2) for g: 0 = ∂_t g − φq² + (λ^a − λ^b)βq + sup_{c^a} λ^a min(e^{−κ(c^a + β/2 − ã)}, 1)[c^a + g(t,q−1) − g(t,q)] 1_{q>q̲} + sup_{c^b} λ^b min(e^{−κ(c^b + β/2 − b̃)}, 1)[c^b + g(t,q+1) − g(t,q)] 1_{q<q̄}; g(T,q) = ((ã − b̃)/2) q − (γ − β/2) q².
- Feedback optimum (3.3)-(3.4): δ^{*,a} = max{δ̂^a, ã − βq̃ − z}, δ^{*,b} = max{δ̂^b, b̃ + βq̃ + z}, with δ̂^a = 1/κ − g(t,q−1) + g(t,q) − βq̃ − z + β/2, δ̂^b = 1/κ − g(t,q+1) + g(t,q) + βq̃ + z + β/2. (Equivalently c^{*,a} = max{ĉ^a, ã − β/2}, ĉ^a = 1/κ − g(t,q−1) + g(t,q).)
- Approximate closed form (Section 3.1): assume the unconstrained maximisers (3.4) are ≥ the competitor's (one-tick-better) depths (analogous to GLFT's assumption of non-negative maximisers). Then with ω(t,q) = exp(κ g(t,q)) the system is linear: 0 = ∂_t ω + κ(−φq² + (λ^a − λ^b)βq) ω(t,q) + λ^a e^{−1−κ(β/2 − ã)} ω(t,q−1) 1_{q>q̲} + λ^b e^{−1−κ(β/2 − b̃)} ω(t,q+1) 1_{q<q̄}, ω(T,q) = exp(κ[((ã − b̃)/2) q − (γ − β/2) q²]).
- Theorem 3.1 (assume q̲ = −q̄): tridiagonal matrix A with A_{q,q} = −φκq² + βκ(λ^a − λ^b) q, A_{q−1,q} = λ^a exp(−1 − κ(β/2 − ã)), A_{q+1,q} = λ^b exp(−1 − κ(β/2 − b̃)), zero otherwise; vector v_q := exp(κ[((ã − b̃)/2) q − (γ − β/2) q²]); ω(q,t) := (exp(A(T − t)) v)_q; u = x + qs − (β/2)q² − βq̃q − zq + (1/κ) log ω(t,q) solves the approximate HJB (3.5) (same as (3.1) with the min(·,1) removed). Optimisers (3.6): δ̂^a(t,q,q̃,z) = β/2 + (1/κ)(1 + log(ω(t,q)/ω(t,q−1))) − βq̃ − z, δ̂^b = β/2 + (1/κ)(1 + log(ω(t,q)/ω(t,q+1))) + βq̃ + z; independent of x and s.
- Practical rule (3.7): δ^{**,a} := max{δ̂^a, ã − βq̃ − z}, δ^{**,b} := max{δ̂^b, b̃ + βq̃ + z}; in general ≠ δ^{*} from the true HJB but numerically very close or identical; used in all simulations.
- Qualitative: ask (bid) depth increases (decreases) in own inventory Q_t; the reverse in competitor inventory Q̃_t (via (2.1)); reference depths "follow the competition", driven by Z_t and Q̃_t; ask/bid gaps close/widen with inventory moves and close towards T because mark-to-market is at the competitor's mid; a large negative Q_t can force the reference maker one tick better than competition until a sell market order arrives (Figure 2).

### Numerical parameters and results (Section 4)

Parameters: S_0 = 100, σ = 1, T = 1, λ^a = λ^b = 10, q̲ = −10, q̄ = 10, ã = b̃ = 0.1, β = 0.05, κ = 2, ι = 0.01 (included in ã, b̃), φ = 0.1, γ = 0.03. Figure 1: depths (3.6) at t = 0.5, Z = 0 vs Q̃_t (left) and vs t for Q̃ = 0 (right); red lines = competitor depths (truncation level). Simulation: [0,T] discretised in 1,000 timesteps, 10,000 simulations; the reference maker was more generous than the competition (ask or bid) in thirteen simulations (0.13%). Figure 2 (one such path, zoom t ∈ [0.250, 0.400]); Figure 3 (two sample paths of Q, Q̃, Z, δ^{**}, δ̃ and their differences).

Benchmark comparison: performance criterion mean (std): approximate closed form 3.64 (2.57); Euler-scheme approximation of the original value function with 1,000,000 equally-spaced discretisation points 3.66 (2.56); reinforcement learning (PPO, Schulman et al. 2017) 3.14 (2.76). The 0.5% improvement of Euler over closed form is significant by paired t-test at 99% confidence. PPO trained for 500 million epochs; built on the 'mbt gym' environment (Jerome et al. 2023); code at https://github.com/leandro-sbetancourt/mm-pooled-competition and https://github.com/leandro-sbetancourt/gym-mm-pooled-competition. Figure 4: PPO policy vs Q_t (left); mean reward vs epoch with the two benchmarks as horizontal lines (right).

### Data used

None; synthetic simulations only.

### Requirements on a trading system

- Observe own inventory Q_t, the competitor's aggregate inventory Q̃_t (the paper assumes she "monitors her inventory and the aggregated inventory of the competing market makers") and the competitor's depths / noise Z_t (the optimal depth is expressed through βq̃ + z, i.e. the competitor's current posted depth relative to base). Price S_t enters only through the quote level, not the depth.
- Recompute continuously (simulation: 1,000 steps over T = 1) via the precomputed matrix exponential ω(t,q) = (exp(A(T−t))v)_q and (3.6)-(3.7); then apply the max with the competitor's one-tick-better depth.
- Parameters to estimate: λ^a, λ^b, κ, ã, b̃, β, σ_Z (competitor rule), σ, tick ι; choose φ, γ, q̲, q̄. No estimation procedure is given.
- Fill model: unit-size orders; fill probability depends only on depth relative to the competitor; no queue position, no latency, no fees.

### Limitations stated by the authors

- Approximation assumes unconstrained maximisers exceed the competitor's depths ("usually holds for appropriate parameters"); u of the approximate HJB does not in general solve the true HJB.
- Competitor behaviour is an exogenous linear rule (not a game-theoretic equilibrium); noise Z added because Q̃ does not fully explain competitor depths.
- Theorem 3.1 requires q̲ = −q̄.
- PPO underperformance "might be corrected with fine-tuning".

### Relation to Avellaneda-Stoikov (2008) and Guéant-Lehalle-Fernandez-Tapia (2013)

- Model is "in the spirit of Avellaneda and Stoikov (2008)": arithmetic Brownian unaffected price, Poisson market orders, exponential fill probabilities; A-S recovered when δ̃^a = δ̃^b = 0 and ι = 0. The authors state A-S and subsequent literature do not consider interaction between market makers.
- Competitor rule of thumb derived from GLFT Proposition 3 (optimal depths approximately linear in inventory, constant spread).
- Solution method "inspired by Guéant et al. (2013)": linear-quadratic objective as in Cartea et al. (2015); assumption on unconstrained maximisers analogous to GLFT's; substitution ω = exp(κg) yields a linear matrix ODE as in GLFT.

---

## 4. Ziyi Wang, Carmine Ventre, Maria Polukarov (2023), "Robust Market Making: To Quote, or not To Quote", in 4th ACM International Conference on AI in Finance (ICAIF '23), November 27-29, 2023, Brooklyn, NY, USA, ACM, 9 pages, https://doi.org/10.1145/3604237.3626858; arXiv:2508.16588v1 [q-fin.TR], 7 Aug 2025. All authors King's College London.

### Model (Section 3)

- Builds on Spooner and Savani (2020) [23] adversarial RL market making, itself built on Avellaneda-Stoikov; model-based RL (the environment is the A-S stochastic model), reimplemented in Python (Spooner-Savani's was in Rust).
- Price: discrete-time Brownian motion with drift, Z_{n+1} = Z_n + b_n Δt + σ_n W_n, W_n ~ N(0, Δt) independent. Initial price Z_0 = 100, fixed volatility σ = 2 throughout.
- Controls: bid offset δ_n^+ and ask offset δ_n^− defined by δ_n^± = ±[Z_n − P_n^±] ≥ 0, where P_n^+ is the maker's bid price and P_n^− the ask price. Not quoting is δ_n^± = +∞.
- Fill model: Poisson with intensity λ_n^± = A_n^± e^{−k_n^± δ_n^±}; A_n^± = market-order arrival rate, k_n^± = book volume distribution/decay. One unit traded per fill; inventory H_n = N_n^+ − N_n^− ∈ [H̲, H̄], H̲ = −50, H̄ = 50, initial inventory H_0 ∈ [−50, 50].
- Cash: X_{n+1} = X_n + P_n^− ΔN_n^− − P_n^+ ΔN_n^+ = X_n + δ_n^− ΔN_n^− + δ_n^+ ΔN_n^+ − Z_n ΔH_n. Wealth Π(X,H,Z) = X + HZ.
- Time: t ∈ [0.0, 1.0], Δt = 0.005 (200 steps per episode), t_n = nT/N = nΔt.
- Model uncertainty ("epistemic risk") is represented by an adversary controlling (b_n, A_n^±, k_n^±) in a zero-sum game. Three adversary types: Fixed: b_n = 0, A_n^± = 140, k_n^± = 1.5 for all episodes (stationary single-agent problem). Random: at episode start, b ∈ [−5, 5], A ∈ [105, 175], k ∈ [1.125, 1.875] drawn independently and uniformly, fixed through the episode (non-stationary across episodes). Strategic: adversary chooses (b_n, A_n^±, k_n^±) within the same bounds each episode with reward equal to the negative of the maker's; also three single-parameter strategic adversaries controlling only b ("B"), only A ("A"), only k ("K"); "All" controls all three.
- Agents: (i) always-quoting MM: state s_n = (t_n, H_n); action a = (δ_n^+, δ_n^−) with δ_n^± ∈ [−3, 3]; trained with SAC (Haarnoja et al. 2018). (ii) 2-action MM: action ∈ {0 = do not quote, 1 = quote both sides using the stored always-quoting policy}; trained with DQN. (iii) 4-action MM: quote both sides / no quote / ask only / bid only; DQN. Adversary trained first with SAC (same state, transition, hyperparameters; action = one-dimensional for single-parameter adversaries, a = (b_n, A_n^±, k_n^±) for "All"), then stored in the environment; MM trained against the fixed adversary policy.
- Reward (following [23]): R_n = ΔΠ_n − ζ H_n² − {0 for t < T; η H_n² otherwise} (reconstructed from a split display); η = terminal-inventory risk coefficient, ζ = running inventory penalty. η = ζ = 0 is the risk-neutral (RN) case; six risk-averse (RA) coefficient sets: (η, ζ) ∈ {(1.0, 0.0), (0.5, 0.0), (0.1, 0.0), (0.01, 0.0), (0.0, 0.01), (0.0, 0.001)}. Adversary reward is the negative: −ΔΠ_n + ζ H_n² + {0; η H_n²}. The reward is identical for all three agent types.
- State transition: one unit per fill; if not quoting, only market conditions change and inventory is unchanged.
- Training configuration: always-quoting MM and adversaries: 30,000 episodes, policy update every 1000 time-steps, learning rate 3 × 10^−4 for actor and critic, batch size 64, same actor/critic network hyperparameters across all 42 environment sets. 2-/4-action MM (DQN): 30,000 episodes, update every 1 time-step, learning rate 1 × 10^−4, batch size 64.

### Main results (Section 5)

Evaluation: 100 evaluations × 1000 episodes each in a fixed adversarial environment; metrics: mean and sample std of terminal return, Sharpe ratio E(Π_N)/σ(Π_N), quoting ratio reported as "no-quote + bilateral + ask-only + bid-only" (%), and mean ± std of quoted spread (bid offset + ask offset) when two-sided. Columns: Fix, Random, A, B, K, All (A, B, K only evaluated for the RN case).

Table 1 (always-quoting MM), Return / Sharpe / Quoting ratio / Spread:
- η=0.0, ζ=0.0: Fix 66.77±11.26 / 5.93 / 0+100+0+0 / 1.68±0.26; Random 61.00±4.12 / 14.79 / 1.49±0.24; A 54.57±4.09 / 13.35 / 1.80±0.34; B 61.10±4.07 / 15.01 / 1.50±0.25; K 54.55±4.07 / 13.39 / 1.72±0.31; All 57.74±3.49 / 16.54 / 1.60±0.28.
- η=1.0, ζ=0.0: Fix 29.97±3.88 / 7.72 / 2.30±0.95; Random 30.01±3.84 / 7.81 / 2.34±1.08; All 36.10±3.48 / 10.37 / 2.80±0.62.
- η=0.5, ζ=0.0: Fix 42.80±4.36 / 9.81 / 3.01±0.78; Random 42.90±4.36 / 9.85 / 2.87±0.81; All 42.86±4.32 / 9.93 / 3.04±0.77.
- η=0.1, ζ=0.0: Fix 59.87±4.74 / 12.62 / 1.49±0.37; Random 60.03±4.07 / 14.76 / 1.30±0.31; All 61.57±3.73 / 16.52 / 1.52±0.32.
- η=0.01, ζ=0.0: Fix 58.37±4.10 / 14.25 / 1.60±0.36; Random 56.07±3.92 / 14.30 / 1.82±0.50; All 49.95±3.40 / 14.68 / 1.92±0.51.
- η=0.0, ζ=0.01: Fix 53.13±3.93 / 13.53 / 1.89±0.54; Random 53.14±3.89 / 13.66 / 1.79±0.60; All 51.03±3.54 / 14.41 / 2.03±0.33.
- η=0.0, ζ=0.001: Fix 64.61±4.44 / 14.56 / 1.49±0.27; Random 59.64±4.06 / 14.70 / 1.53±0.30; All 62.70±3.88 / 16.15 / 1.53±0.26.
All quoting ratios 0.00+100.00+0.00+0.00.

Table 2 (2-action MM):
- η=0.0, ζ=0.0: Fix 66.85±11.10 / 6.02 / 1.69±0.31; Random 61.05±4.13 / 14.79 / 1.45±0.22; A 54.52±4.08 / 13.35 / 1.76±0.30; B 61.09±4.07 / 15.02 / 1.44±0.22; K 54.56±4.08 / 13.38 / 1.78±0.32; All 57.73±3.47 / 16.61 / 1.61±0.26; all 0+100+0+0.
- η=1.0, ζ=0.0: Fix 30.03±3.87 / 7.75 / 0.01+99.99+0.00+0.00 / 2.29±0.99; Random 32.95±4.21 / 7.83 / 3.14±0.95; All 36.07±3.47 / 10.39 / 2.80±0.55.
- η=0.5, ζ=0.0: Fix 42.81±4.36 / 9.81 / 3.01±0.76; Random 42.82±4.33 / 9.88 / 3.04±0.81; All 42.13±4.22 / 9.99 / 2.95±1.04.
- η=0.1, ζ=0.0: Fix 59.97±4.75 / 12.64 / 1.57±0.43; Random 60.07±4.05 / 14.83 / 1.19±0.24; All 61.62±3.73 / 16.52 / 1.48±0.33.
- η=0.01, ζ=0.0: Fix 58.29±4.06 / 14.36 / 1.58±0.33; Random 56.01±3.88 / 14.42 / 1.79±0.49; All 49.94±3.39 / 14.73 / 1.93±0.50.
- η=0.0, ζ=0.01: Fix 56.69±4.17 / 13.59 / 1.81±0.26; Random 53.10±3.89 / 13.66 / 1.73±0.51; All 51.02±3.54 / 14.41 / 1.99±0.32.
- η=0.0, ζ=0.001: Fix 64.53±4.38 / 14.72 / 1.42±0.27; Random 59.67±4.05 / 14.73 / 1.51±0.31; All 62.69±3.88 / 16.14 / 1.51±0.26.
Other quoting ratios 0.00+100.00+0.00+0.00.

Table 3 (4-action MM):
- η=0.0, ζ=0.0: Fix 65.85±10.85 / 6.07 / 0.00+98.23+0.29+1.48 / 1.71±0.34; Random 61.03±4.11 / 14.84 / 0.00+99.96+0.00+0.04 / 1.44±0.23; A 52.83±3.95 / 13.39 / 0.00+99.96+0.00+0.04 / 1.73±0.43; B 60.12±4.00 / 15.04 / 0+100+0+0 / 1.26±0.28; K 54.51±4.03 / 13.52 / 0.00+99.92+0.00+0.07 / 1.77±0.29; All 57.61±3.46 / 16.64 / 0.00+99.61+0.19+0.20 / 1.56±0.28.
- η=1.0, ζ=0.0: Fix 30.00±3.87 / 7.75 / 0+100+0+0 / 2.29±1.14; Random 32.94±4.21 / 7.83 / 2.90±1.11; All 36.13±3.48 / 10.39 / 2.84±0.56.
- η=0.5, ζ=0.0: Fix 42.92±4.29 / 10.01 / 0.00+96.33+3.67+0.00 / 2.90±0.80; Random 45.66±4.55 / 10.03 / 0.00+99.52+0.00+0.48 / 1.93±0.71; All 45.35±4.35 / 10.43 / 0.00+97.44+0.00+2.56 / 2.07±0.70.
- η=0.1, ζ=0.0: Fix 59.95±4.73 / 12.66 / 1.41±0.31; Random 60.01±4.04 / 14.84 / 1.21±0.28; All 61.63±3.73 / 16.51 / 1.46±0.28 (all 0+100+0+0).
- η=0.01, ζ=0.0: Fix 58.25±4.05 / 14.40 / 0.00+99.47+0.00+0.53 / 1.62±0.34; Random 56.03±3.88 / 14.43 / 0+100+0+0 / 1.76±0.49; All 51.58±3.48 / 14.84 / 0.03+99.20+0.00+0.77 / 1.93±0.28.
- η=0.0, ζ=0.01: Fix 64.72±4.75 / 13.63 / 0.00+99.87+0.00+0.13 / 1.43±0.26; Random 53.10±3.89 / 13.66 / 0+100+0+0 / 1.66±0.58; All 51.18±3.54 / 14.46 / 0.09+99.11+0.19+0.61 / 1.95±0.28.
- η=0.0, ζ=0.001: Fix 64.53±4.36 / 14.80 / 1.40±0.26; Random 59.64±4.01 / 14.87 / 1.55±0.24; All 62.66±3.87 / 16.17 / 1.46±0.29 (all 0+100+0+0).

Authors' qualitative findings: always-quoting MMs have lower average profits than in [23] but high Sharpe due to low variance; random-adversary training gives slightly higher Sharpe than fixed; "All" adversary training gives the best evaluation performance; A-only and K-only trained MMs perform poorly; results qualitatively similar to [23]. 2-/4-action MMs have essentially the same Sharpe as always-quoting when they quote two-sided (they reuse that policy); when they refrain or quote one-sided the Sharpe is "slightly higher"; MMs tend to quote two-sided anyway; average quoting ratios exceed 95% (abstract: up to 99.9%), meeting LSE (≥ 90% of continuous trading) and Deutsche Börse (50% of daily trading hours on monthly average) rules. Explanation offered: one unit per fill makes inventory risk small, so quoting remains attractive.

### Data used

None; synthetic A-S-type environment.

### Requirements on a trading system

- Observed state: only time t_n and inventory H_n. Price Z_n is used for wealth/reward computation, not as an input to the policy.
- Decision cadence: every Δt = 0.005 of the horizon (200 decisions per episode); one-unit orders; offsets in [−3, 3] (with σ = 2, Z_0 = 100).
- No latency or queue modelling; Poisson fills with A e^{−kδ} per step.
- Parameters: none estimated from data; environment parameters b, A, k set or drawn from the ranges above; the RL policies (SAC actor/critic, DQN) are trained offline for 30,000 episodes.

### Limitations stated by the authors (Section 6)

- Environment is a simple parametric model; more realistic simulations needed.
- Randomness of experiments; suggest more training episodes, other RL algorithms.
- State space only (time, inventory); no transaction costs or rebates.
- Focus on inventory risk; volatility monitoring / adverse-selection indicators not included.
- Fixed volume of 1 unit; quoting volume not a decision.
- Stricter quoting-ratio limits could be imposed in the mechanism.

### Relation to Avellaneda-Stoikov (2008) and Guéant-Lehalle-Fernandez-Tapia (2013)

- Market dynamics "inspired by the standard model of market making proposed in [2]" (A-S) and "largely based on" Spooner-Savani [23], which turned the A-S single-agent model into a discrete-time zero-sum game. A-S described as a two-step approach (reservation price from inventory, then calibrate quotes via execution probability vs distance from mid) that assumes perfect knowledge of the stochastic dynamics; the paper cites Cartea et al. [4] on the absence of a "correct" model and Guéant [10] (2017) on misspecification.
- GLFT [11] cited as solving the inventory-constrained problem as a stochastic control problem formalised in [2]; Fodra-Labadie [7] cited as extending [2] and [11] to general mid-price processes with an inventory-risk-aversion parameter. The paper's own contribution is positioned in the RL line (Chan-Shelton, Abernethy-Kale, Spooner et al., Spooner-Savani, Gašperov-Kostanjčar, Guéant-Manziuk) rather than as an extension of the analytic models.
# Market-making / microstructure fact notes, part 3

Source files: `/Users/vm/book/sources/papers/lit/arxiv_1312.0563.txt`, `arxiv_1806.05101.txt`, `arxiv_1610.00261.txt`, `arxiv_1803.05690.txt`, `arxiv_2307.15599.txt`. All formulas are transcribed from the text extraction; items marked "(reconstructed)" were rebuilt from context where the extraction was garbled. Numbers are quoted exactly as printed.

---

## 1. Weibing Huang, Charles-Albert Lehalle, Mathieu Rosenbaum (2014). "Simulating and analyzing order book data: The queue-reactive model." arXiv:1312.0563v2 [q-fin.TR], 3 Sep 2014 (manuscript dated September 5, 2014). Affiliations: LPMA Univ. Pierre et Marie Curie (Paris 6), Kepler-Cheuvreux, Capital Fund Management. (Cited by the other four papers as Journal of the American Statistical Association 110(509):107–122, 2015.)

### Model

**State.** The LOB is a 2K-dimensional vector (Sec. 2.1). K = number of limits per side. Reference price p_ref is the centre; bid side [Q_{-i}: i=1..K], ask side [Q_i: i=1..K], Q_{±i} at distance i − 0.5 ticks from p_ref. q_i = number of orders at Q_i, in units of a constant per-limit order size AES_i (average event size at Q_i). X(t) = (q_{-K}(t),...,q_{-1}(t), q_1(t),...,q_K(t)) is a continuous-time Markov jump process on Ω = N^{2K} with unit jumps. Empty limits are part of the LOB. K is set to 3 (Sec. 2.3.2), because dynamics/distributions at Q_{±4}, Q_{±5} are similar to Q_{±3}.

**Generator (Sec. 2.1).**
Q_{q,q+e_i} = f_i(q), Q_{q,q−e_i} = g_i(q), Q_{q,q} = −Σ_{p≠q} Q_{q,p}, Q_{q,p} = 0 otherwise.

**Assumption 1 (negative individual drift):** ∃ integer C_bound and δ>0 s.t. for all i and q, if q_i > C_bound then f_i(q) − g_i(q) < −δ.
**Assumption 2 (bound on incoming flow):** ∃ H s.t. Σ_{i∈[−K..−1,1..K]} f_i(q) ≤ H for all q.
**Theorem 2.1:** Under Assumptions 1 and 2, X(t) is ergodic. Proof (App. 5.1) uses Lyapunov function V(q) = Σ_{j=−K, j≠0}^{K} z^{|q_j − C_bound|_+} for z>1, yields QV(q) ≤ −(z−1) r' V(q) + (z−1)[H + 2 r' K z]; V-uniform ergodicity via Meyn–Tweedie (1993) Thm 4.2 and Norris (1998) Thm 3.6.2.

**Reference price (Sec. 2.2.2).** p_ref = (p_1 + p_{−1})/2. Spread odd (in ticks): p_ref = p_mid = (p_bestbid + p_bestask)/2. Spread even: p_ref = p_mid + tick/2 or p_mid − tick/2, whichever is closest to the previous p_ref.

**Model I (Sec. 2.3): independent queues.** Intensities depend only on own queue size: λ^L_i(n) (limit insertion), λ^C_i(n) (cancellation), λ^M_i(n) (market orders) when q_i = n; symmetry λ^L_i = λ^L_{−i}, etc.
f_i(q) = λ^L_i(q_i), g_i(q) = λ^C_i(q_i) + λ^M_i(q_i).
Market orders may hit Q_i with Q_1 non-empty (authors: acceptable for large tick assets since flow at Q_{±i}, i≠1, is very small). Each queue is a birth–death process.
Invariant law (Sec. 2.3.3): ρ_i(n) = λ^L_i(n) / (λ^C_i(n+1) + λ^M_i(n+1)); π_i(n) = π_i(0) Π_{j=1}^{n} ρ_i(j−1); π_i(0) = (1 + Σ_{n=1}^{∞} Π_{j=1}^{n} ρ_i(j−1))^{−1}. Long-term LOB shape is determined entirely by ρ.

**Model II (Sec. 2.4): dependent queues.** Market orders consume at the best quote (first non-empty queue), with intensities λ^M_buy, λ^M_sell:
f_i(q) = λ^L_i(q); g_i(q) = λ^C_i(q) + λ^M_buy(q) 1_{bestask(q)=i} for i>0; g_i(q) = λ^C_i(q) + λ^M_sell(q) 1_{bestbid(q)=i} for i<0. Symmetry: for q' = [q_3,q_2,q_1,q_{−1},q_{−2},q_{−3}], λ^L_i(q) = λ^L_{−i}(q'), λ^M_i(q) = λ^M_{−i}(q'), λ^M_buy(q) = λ^M_sell(q').
- **Model IIa (Sec. 2.4.1):** λ^L_{±2}, λ^C_{±2} are functions of q_{±2} and 1_{q_{±1}>0}; other limits depend on own size only; market orders only sent to Q_{±1} and Q_{±2}; when q_{±1}>0, λ^M_{buy/sell} is a function of q_{±1}; when q_{±1}=0, a function of q_{±2}. (q_1, q_2) is a quasi-birth-and-death (QBD) process (App. 5.3); generator blocks A_0^{(k)} = λ^L_1(k) I, A_2^{(k)} = (λ^C_1(k) + λ^M_buy(k)) I; invariant law by matrix-geometric method under **Assumption 5** (level independence): for k≥1, λ^C_1(k) + λ^M_buy(k) = μ_1, λ^L_1(k) = λ_1, λ^L_1(0) = λ_1, λ_1 < μ_1 (λ_1, μ_1 = averages of estimated first-limit intensities). Truncation "first column augmentation by block" (Bean & Latouche 2010); solved with Matlab toolbox SMCSolver.
- **Model IIb (Sec. 2.4.4): bid–ask dependence.** Marks Q^0, Q^−, Q̄, Q^+ via S_{m,l}(x) = Q^0 if x=0; Q^− if 0<x≤m; Q̄ if m<x≤l; Q^+ if x>l. m = 33% lower quantile, l = 33% upper quantile of q_{±1} conditional on positive values. λ^L_{±1}, λ^C_{±1} and (when q_{±1}>0) λ^M_{buy/sell} are functions of q_{±1} and S_{m,l}(q_{∓1}); Q_{±2} regime switching as in IIa. Reduces to the 4-dim process (Q_{−2},Q_{−1},Q_1,Q_2), and since Q_{±2} do not influence Q_{±1}, to (Q_{−1},Q_1,Q_2) or (Q_{−1},Q_1). Authors note imbalance (q_1 − q_{−1})/(q_1 + q_{−1}) or spread size are alternative conditioning variables. Invariant law by Monte Carlo.

**Model III, the queue-reactive model (Sec. 3.1).** δ = tick. When p_mid increases/decreases, p_ref increases/decreases by δ with probability θ, provided q_{±1} = 0 at that moment. Triggers: (i) limit order inserted within the spread while the opposite-side first queue is empty, (ii) cancellation of the last order at a best queue, (iii) market order consuming the last order at a best queue. On a p_ref change, q_i takes its neighbour's value (right if p_ref up, left if down), q_{±1} becomes zero on the appropriate side, q_{±3} redrawn from its invariant measure, values renormalised by the ratio of AES between limits. With probability θ_reinit the whole LOB is redrawn from its invariant distribution around the new p_ref (interpreted as the fraction of price changes due to exogenous information; Cont & De Larrard 2013 corresponds to θ_reinit = 1). State X̃(t) = (X(t), p_ref(t)) on N^{2K} × δN. Model I used within constant-p_ref periods (IIa/IIb give very similar simulation results).
Calibration targets: 10-minute standard deviation of p_mid returns and mean reversion ratio η = N_c / (2 N_a) (N_c continuations, N_a alternations of p_ref).

**Order-placement application (Sec. 3.2).** n_total to execute, M slices, n_i per slice. Tactics: T1 "Fire and forget": post limit order of size n_i at best at slice start; when p_mid changes, cancel and send market order for the remainder; market order for remainder at slice end. T2 "Pegging to the best": when best price changes or own order is the only one left at the best, cancel and repost remainder at new best; market order at slice end. Schedules: S1 linear n_i = n_total/M (VWAP benchmark); S2 exponential n_i = n_total (e^{−(i−1)/4} − e^{−i/4}) (arrival price S_0 benchmark). Slippage = (P_benchmark − P_exec)/P_benchmark; P^theo_exec = Σ_{i=1}^{M} n_i VWAP_i; Slippage^theo = (P_benchmark − P^theo_exec)/P_benchmark. Market impact MI_i(t,n) = E[(S_t − S_0)/S_0], S_t = midprice. Assumptions 3 and 4 (below) in force.

**Execution probability (Sec. 2.5).** Trader A posts buy limit of size n_0 at Q_{−1}; waits until executed or Q_1 depleted. **Assumption 3:** all orders at Q_{−1} equally likely to be cancelled except A's (never cancelled). **Assumption 4:** cancellation intensity at Q_{−1} is λ^C_1(q_{−1}) (q_{−1} − n_0)/q_{−1}.

### Estimation method (Sec. 2.3.2)
Event ω = any change of queue size. Record Δt_i(ω) (seconds since previous event at Q_i), type T_i(ω) ∈ {E^+ insertion, E^− cancellation, E^t market}, and q_i(ω) = ceiling(volume / AES_i) before the event. Recording restarts when p_ref changes. MLE:
Λ̂_i(n) = [mean(Δt_i(ω) | q_i(ω) = n)]^{−1};
λ̂^L_i(n) = Λ̂_i(n) · #{T_i(ω)∈E^+, q_i(ω)=n} / #{q_i(ω)=n}; λ̂^C_i(n), λ̂^M_i(n) analogously with E^−, E^t.
Data at Q_i and Q_{−i} pooled. 95% CIs (App. 5.2): Λ_i(n) ∈ [Λ̂_i(n) ± 1.96 Λ̂_i(n)/√#{q_i=n}], λ^L_i(n)/Λ_i(n) ∈ [p̂^L_i(n) ± 1.96 √(p̂^L_i(1−p̂^L_i))/√#{q_i=n}]; combined interval holds with probability at least 90%. For IIa: record events at Q_1 or Q_2 with (q_1,q_2) before; for IIb: events at Q_1 or Q_{−1} with (q_1,q_{−1}); CIs for IIb are approximate (intersections neglected). Empirical queue distributions sampled every 30 seconds (other frequencies similar).

### Main results
- **Fig. 2 (France Telecom, Model I intensities, units events per second, x = queue size in AES, 0–50):** Limit insertion at Q_{±1} ≈ constant in queue size, significantly smaller at 0; at Q_{±2} and Q_{±3} decreasing in queue size (interpreted as posting at small second queues to seize priority). Cancellation at Q_{±1} increasing concave for q between 0 and 25, flat/slightly decreasing beyond (contrasts with linear cancellation of Cont–Stoikov–Talreja 2010); Q_{±2} reaches a lower asymptote faster; Q_{±3} increases almost linearly for sizes > 3 AES_3, with a large rate at size 1. Market orders at Q_{±1} decrease exponentially with queue size; Q_{±2} similar shape, much smaller; Q_{±3} rare, exponentially decreasing. Plotted ranges: insertion 0–3.5/s, cancellation 0–0.9/s, market 0–0.3/s.
- **Fig. 3:** Model I invariant laws approximate the empirical 30-s-sampled distributions of q_{±1}, q_{±2}, q_{±3} very well; Poisson model (constant limit/market, linear cancel) does not.
- **Fig. 4 (Model IIa, Q_2 intensities vs 1_{q_1>0}):** insertion decreasing in both regimes; when q_1=0 it reaches asymptote quickly and is relatively high at q_2=0 (market makers rarely allow spreads > 3 ticks); when q_1>0 it falls to a much lower value. Cancellation higher when q_1=0; when q_1>0 large at q_2=1. Market orders at Q_2 only when Q_1 empty; rate not very different from Q_1's, with an increasing trend for size > 5 AES_2. Ranges: insertion/cancellation 0–2/s, market 0–0.06/s.
- **Fig. 5:** QBD joint law of (q_1,q_2) matches empirical.
- **Fig. 6 (Model IIb, Q_1 intensities vs S_{m,l}(q_{−1}), France Telecom, m = 4 AES_1, l = 9 AES_1, classes q_{−1}=0, 0<q_{−1}≤4, 4<q_{−1}≤9, q_{−1}>9):** insertion decreasing in opposite queue size, significantly larger when opposite queue is empty; cancellation decreasing in opposite liquidity; market orders more frequent when opposite side abundant, and larger when opposite queue is empty than when it is small. Ranges: insertion/cancellation 0–1.4/s, market 0–0.3/s. For Alcatel-Lucent (Fig. 15) the classes are 0<q_{−1}≤2, 2<q_{−1}≤5, q_{−1}>5 (i.e. m=2, l=5 AES_1).
- **Fig. 7/8:** Model IIb with constant p_ref over-weights states (x,0),(0,y) relative to empirical (x,y) both small; adding p_ref moves (Model III mechanics) fixes this.
- **Fig. 9 (execution probability, n_0 = 1, initial bid/ask sizes 1–30 AES):** Models I, IIa, IIb give fairly similar probabilities; Poisson model clearly overestimates.
- **Sec. 3.1.2, maximal mechanical volatility:** with θ_reinit = 0, θ = 1, simulated 10-min volatility is 5 bps versus 14 bps empirical (France Telecom); mean reversion ratio η = 0.08 versus empirical 0.39. Model reproduces the frequency of price changes; the low volatility is due to strong mean reversion (reversed imbalance after a p_ref change). Calibrated values used later: **θ = 0.7, θ_reinit = 0.85** (Sec. 3.2.1).
- **Sec. 3.2.1 (Fig. 11), 2000 simulations per (S1/S2, T1/T2), n_total = 60 AES_1, M = 20, slice 10 min (3h20 total), France Telecom intensities:** T2 beats T1 under S1/VWAP; T1 slightly beats T2 under S2/arrival price. Slippage axes: −6 to 6 bp (VWAP), −80 to 60 bp (arrival). T2 achieves higher passive execution rate but larger impact because orders stay longer.
- **Sec. 3.2.2 (Fig. 12), T = 10 min, n = 1..60 AES_1, t = 1..600 s, 2000 simulations per (n,t):** impact concave in time and volume (square-root-law-like); T1 impact essentially instantaneous and depends on n (plotted up to ≈6 bp); T2 impact progressive in both n and t (plotted up to ≈25 bp); no price relaxation observed in the Markov framework.

### Numerical data tables
- **Table 1:** France Telecom: 159250 orders/day, 7282 trades/day, average spread 1.43 ticks. Alcatel Lucent: 129400 orders/day, 8626 trades/day, 1.99 ticks.
- **Table 2 (number of shares):** France Telecom ATS 637, AES_1 836, AES_2 1068, AES_3 1069. Alcatel Lucent ATS 2340, AES_1 3033, AES_2 3451, AES_3 3528.
- Large-tick relevance threshold: average spread smaller than 2.5 ticks (footnote 1).

### Data
Cheuvreux LOB database, Euronext Paris, January 2010 to March 2012; prices, volumes and number of orders up to the 5th best limit on both sides, recorded at every LOB change; first and last trading hour removed. Stocks: France Telecom (main text), Alcatel-Lucent (appendix, Figs. 13–18).

### System requirements implied
Observables: queue volumes at the first 3 limits each side (data to 5 levels), every LOB update; reference price tracked with the even/odd-spread rule; AES_i per limit; for Model IIb, opposite-side queue class. Parameters: λ^L_i(n), λ^C_i(n), λ^M_i(n) for n on a grid (per-second rates), m, l quantiles, θ, θ_reinit (from 10-min volatility and η). Estimation by the MLE above over ~2 years of data. Execution-probability and tactic analysis by Monte Carlo (2000 paths). No own-queue-position data required beyond Assumptions 3–4.

### Limitations stated by authors
Historical order flow (autocorrelated market orders) not used (Sec. 4). Which order is cancelled is undefined in the model; lower-priority orders are actually more likely to be cancelled, so execution probabilities may be slightly overestimated (Sec. 2.5); order-ID data would be needed. Endogenous dynamics alone cannot reproduce observed volatility, hence θ_reinit (Sec. 3.1.2). Model IIb without p_ref moves misallocates mass to (x,0)/(0,y) states (Sec. 2.4.6). Confidence intervals for IIb approximate (App. 5.2). No price relaxation in the Markovian framework (Sec. 3.2.2). Shape of intensity curves not explained structurally (Sec. 4).

---

## 2. Xiaofei Lu, Frédéric Abergel (2018). "Order-book modelling and market making strategies." arXiv:1806.05101v1 [q-fin.TR], 13 Jun 2018 (manuscript dated June 14, 2018). Chaire de finance quantitative, Laboratoire MICS, CentraleSupélec, Université Paris Saclay.

### Model

**Starting point (Sec. 2.1):** queue-reactive model of Huang et al. with generator Q_{q,q+e_i} = f_i(q), Q_{q,q−e_i} = g_i(q) (the extracted text misprints the diagonal and zero entries). Only the best bid and ask are followed (justified by SX5E being large tick with <0.5% multi-limit trades).

**Empirical intensities (Sec. 2.2, Fig. 2, x = queue length 0–500 contracts):** three regimes: λ^L slightly higher than λ^C + λ^M for queue < ≈70; comparable for 70–300; above 300, λ^L decreases while λ^C + λ^M stays stable (λ^L < λ^C + λ^M at large queue guarantees ergodicity). Market order intensity decreases drastically with queue size. Mean order sizes (Fig. 3): limit and cancellation sizes stable across queue sizes (except very small queues); mean market order size increasing in queue size.

**Order-size model (Sec. 2.2).** Bins of 10 futures; q, Q ∈ N* denote bins [10(q−1),10q) and [10(Q−1),10Q).
- Limit sizes: geometric p^L(q;Q) with parameter p^L_0(Q).
- Cancellation sizes: truncated geometric p^C(q;Q) = P[q|Q] = p^C_0 (1 − p^C_0)^{q−1} / (1 − (1 − p^C_0)^Q) · 1_{q≤Q}.
- Market order sizes: mixture p^M(q;Q) = θ_0 p^M_0 (1 − p^M_0)^{q−1} / (1 − (1 − p^M_0)^Q) · 1_{q≤Q} + Σ_{k=1}^{⌊(Q−1)/5⌋} θ_k 1_{q=5k+1} + θ_∞ 1_{q=Q, Q≠5n+1} (Dirac masses at multiples of 50 contracts and at the full queue), parameters {p^M_0, θ_0, θ_k, θ_∞} depending on Q. Log-likelihood:
log L = Σ_{q_i≠5n+1, q_i≠Q} [log θ_0 + (q_i−1) log(1−p^M_0) + log p^M_0 − log(1−(1−p^M_0)^Q)] + Σ_{k=1}^{⌊(Q−1)/5⌋} Σ_{q_i=5k+1} [log(θ_0 (1−p^M_0)^{q_i−1} p^M_0 + θ_k (1−(1−p^M_0)^Q)) − log(1−(1−p^M_0)^Q)] + 1_{Q≠5n+1} Σ_{q_i=Q} [log(θ_0 (1−p^M_0)^{q_i−1} p^M_0 + θ_∞ (1−(1−p^M_0)^Q)) − log(1−(1−p^M_0)^Q)].
Resulting LOB driven by compound Poisson processes with queue-size-conditional intensities.

**Limit removal / establishing orders (Sec. 2.3).** Removal process Y(t) = (q^r(t), O^r(t)), O^r ∈ {O^M market, O^C cancellation}, jump times τ^r_i. Establishing process Z(t) = (q^e(t), O^e(t)), O^e ∈ {F "follow" (new limit at a different price than the removed one, P(τ^e_i) ≠ P(τ^r_i−)), R "revert"}, jump times τ^e_i.

**Enriched models (Sec. 2.4):**
- Model 0: unit order size, Model I transition rule (benchmark).
- Model I: order-size distributions above; when a limit is empty, the next spread-closing limit order depends only on which side was emptied; size and recurrence time independent.
- Model II: (O^e, q^e) depend on side and on the last removal (O^r, q^r); arrival τ^e = τ^r + Δτ with Δτ depending on (O^r, q^r). Empirical distribution used for q^e | q^r.

**Market-making control (Sec. 3, App. A).** State (x^B, x^A, y^B, y^A): best bid/ask quantities (lots) and positions of the MM's orders in the queues; initially x^B = y^B, x^A = y^A (orders at queue end). Max queue size 500 contracts; spread always 1 tick. Risk-neutral MM places the pair of orders if state value > 0. Markov decision process (Hult & Kiessling 2010): actions A = C ∪ T (continuation/termination), value V(s,α), optimal V_*(s) = sup_α V(s,α); if all policies terminate in finite time a.s., optimal stationary policy exists; value iteration (Algorithm 1): V_n(s) = max(max_{a∈C(s)} v_C(s,a) + Σ_{s'} P_{ss'}(a) V_{n−1}(s'), max_{a∈T(s)} v_T(s,a)), stop when d = max_s (V_n − V_{n−1}) < TOL.
- A.1 keep-or-cancel buy-one-unit: limit at j_0 < j^A(X_0); stop-loss J > j^A(X_0); state S_n = (X_n, Y_n, O^r_n, q^r_n) with Y_n position; value (1): V_∞(s,α) = Σ_{s'} P_{ss'} V_∞(s',α) if α(s)=0 (wait); π^J − π^{j^A(x)} if α(s)=−1 (cancel, market buy); π^J − π^{j_0} if α(s)=−2 (executed). Iteration V_{n+1}(s) = max(Σ P V_n, π^{j^A(s)}) for y>0, j^A<J; 0 for y>0, j^A=J; π^J − π^{j_0} for y=0. 1-tick hypothesis matters for boundary conditions (ignoring price reversion by a new ask underestimates the bid fill probability).
- A.2 making the spread: chain (X_n, Y^0_n, Y^1_n, j^0_n, j^1_n, O^r_n, q^r_n), Y^0, Y^1 non-increasing; levels J^{B0} < j^A(X_0), J^{B1} > j^A(X_0), J^{A1} > j^B(X_0), J^{A0} < j^B(X_0); V_∞(s) = max(Σ P V_∞(s'), 0) if y^0>0, y^1>0; π^{j^1} − V^B_∞(x,y^0,j^0,o^r,q^r) if y^0>0, y^1=0; V^A_∞(x,y^1,j^1) − π^{j^0} if y^0=0, y^1>0. Extended version allows cancel-and-resubmit at new levels k^0, k^1 (term max V_∞(s_{k^0 k^1})).

### Main results
- **Table 3 (daily average counts):** O^r = O^M: F 7554, R 1409, P[O^e = F | O^M] = 84.3%. O^r = O^C: F 1043, R 2823, P[F | O^C] = 27.0%. Market orders are more informative; cancellation-triggered moves tend to revert.
- **Fig. 6:** P[O^e = F | O^r, q^F, q^S] (q^F = q_{−1}, q^S = q_2 for ask removals) nearly flat in (q^F,q^S): O^e depends on O^r, not on queue sizes.
- **Fig. 7:** P[F | O^M, q^r] increases with q^r and reaches almost 1 for q^r ≥ 30; over 20% of market orders lie in (30,∞). For O^C, P[F] stays near 0.5; cancellations of size >20 are rare; decrease for q^r > 50 not significant.
- **Table 4 (per-day counts / mean q^e by q^r interval (0,10), [10,20), [20,∞)):** (O^M,F): 3623, 1128, 2802 / 7.46, 10.18, 27.93. (O^M,R): 1153, 180, 75 / 6.69, 6.75, 27.98. (O^C,F): 906, 112, 23 / 7.22, 7.45, 9.08. (O^C,R): 2552, 243, 26 / 5.60, 7.71, 7.99.
- **Fig. 8/9:** q^e monotonically increasing in q^r (new limit can exceed 100 after a very large market order); q^e | q^r geometric for small q^r, fat tails and discrete peaks for large q^r.
- **Fig. 10 (log10 inter-event durations τ^e − τ^r):** for (O^M, F), density beyond 1 ms is near 0 (except very small q^r) with a sharp peak around 200 µs, identified as the typical market round-trip latency; distributions for O^C cases similar regardless of O^e, q^r.
- **Table 1 (p^L_0 / p^C_0 for Q = 21..30):** p^L_0: 0.6421, 0.6415, 0.6458, 0.6410, 0.6443, 0.6430, 0.6418, 0.6439, 0.6404, 0.6387. p^C_0: 0.6578, 0.6591, 0.6600, 0.6623, 0.6598, 0.6611, 0.6557, 0.6554, 0.6538, 0.6496.
- **Table 2 (market order size parameters; for Q ≠ 5k+1 the last θ column is θ_∞):**
  Q=21: p^M_0 0.3486, θ_0 0.8357, θ_1 0.0185, θ_2 0.0338, θ_3 0.0081, θ_4 0.1038.
  Q=22: 0.3557, 0.8311, 0.0198, 0.0338, 0.0094, 0.0215, θ_5 0.0844.
  Q=23: 0.3383, 0.8517, 0.0148, 0.0366, 0.0084, 0.0188, 0.0697.
  Q=24: 0.3327, 0.8475, 0.0108, 0.0373, 0.0099, 0.0192, 0.0753.
  Q=25: 0.3333, 0.8310, 0.0234, 0.0379, 0.0084, 0.0214, 0.0779.
  Q=26: 0.3292, 0.8391, 0.0203, 0.0408, 0.0115, 0.0167, 0.0716.
  Q=27: 0.3250, 0.8374, 0.0188, 0.0369, 0.0114, 0.0220, 0.0116, θ_6 0.0619.
  Q=28: 0.3134, 0.8351, 0.0191, 0.0452, 0.0086, 0.0201, 0.0164, 0.0554.
  Q=29: 0.3090, 0.8262, 0.0192, 0.0476, 0.0086, 0.0181, 0.0135, 0.0668.
  Q=30: 0.3050, 0.8426, 0.0205, 0.0402, 0.0096, 0.0188, 0.0103, 0.0580.
- **Fig. 11 (best-limit quantity distributions, 1-s sampling, 0–1000):** Model 0 concentrated around the constructive–destructive equilibrium (~300), little mass at small or large queues; Model I closer; Model II reduces the peak and gives fatter tails.
- **Model 0 values (Sec. 3.1.1, Fig. 12, colour scale 0.5–0.9):** values mostly positive; lowest when both queues short or book imbalanced; minimum still above 0.5 (tick); implies a naive always-quote strategy—judged unrealistic because Model 0 limits are too stable.
- **Model II values (Sec. 3.1.2, Fig. 13, scale 0–0.005):** in most initial states the optimal action is cancel; favourable states are balanced, relatively long queues. Fig. 14 (x = (200,300), scale 0–0.40): value increases as MM's orders approach queue top; asymmetric: value(200,300,50,10) > value(200,300,10,50) (priority worth more in the longer queue). Fig. 15 (y^B = 300, y^A = 200, scale 0–0.14): regardless of bid queue length, do not stay if ask queue length ≤ 220. Fig. 16 (x=(100,200) scale 0–0.14; x=(50,100) scale 0–0.008): at (50,100) stay only when at top of both queues. Buy-one-lot (Figs. 17–18): ask queue x^A = 140 is a threshold above which always stay in the bid queue; below, market buy may be better.
- **Table 5 (Monte Carlo, Model II; continuous "locally optimal" strategy run 1 hour, naive 10 minutes; final inventory closed by market order; daily averages, std of mean in parentheses; inventory and turnover in contracts):** P&L 1.35 (0.47) vs −7.12 (0.71); |Inv| 3.33 (0.02) vs 10.47 (0.09); turnover 19.01 (0.06) vs 113.46 (0.22). Continuous strategy P&L Z-score 2.87.
- **Backtest (Sec. 3.2.3, Table 6, daily averages, July to mid-November 2016, order size 1 lot = 10 contracts, max inventory 80):** Optimal: P&L 0.54 k€, turnover 45.20 M€, profitability 0.12 bp. Naive q_min=0: −26.89 k€, 3430.42 M€, −0.08 bp. Naive q_min=250: −3.43 k€, 119.25 M€, −0.29 bp. Naive q_min=400: −2.13 k€, 35.83 M€, −0.59 bp. Fig. 19 cumulative PnL (thousand euros, 07-01 to 11-20): only locally optimal strategy ends positive.

### Data
Eurostoxx 50 futures (SX5E): June and July 2016 for calibration/analysis; backtest July to mid-November 2016. Average spread very close to 1 tick; multiple-limit trades < 0.5%; lot size 10 contracts; typical first-limit quantity around 500 contracts.

### Backtester design (Sec. 3.2.1)
Fixed round-trip latency (variable latency not measurable). Market impact of passive orders ignored (small relative to ~500-contract queues). Cancelled order position chosen randomly with a capped exponential law (low priority more likely cancelled). MM order executed if its queue position is within the incoming market order size; after the trade the queue is reset to the observed length. If a market order clears the limit, MM's order is executed even at the queue bottom (affects up to 20% of turnover; ignoring it overestimates performance). Locally optimal rule: after a fill, re-submit on the same side if value > 0, else do not resubmit and cancel the opposite order. Naive with threshold q_min keeps the order only if its queue exceeds q_min. Inventory control: stop submitting when |inventory| reaches 80 until it falls below.

### System requirements implied
Observables: best bid/ask quantities, own queue positions (y^B, y^A), type and size of the last limit-removal event, inter-event timing at microsecond resolution (200 µs peak). Parameters: queue-conditional intensities λ^L, λ^C, λ^M; size-law parameters (Tables 1–2); conditional laws of (O^e, q^e, Δτ) given (O^r, q^r); value function over (x^B, x^A, y^B, y^A) ≤ 500 by value iteration. Decision taken at every market transition.

### Limitations stated by authors
Passive-order market impact ignored; cancellations cannot be attributed (no order IDs; size decreases indistinguishable from cancellations), improvement from matching judged marginal; variable latency not measurable; 1-tick hypothesis underestimates execution probability at the stop-loss boundary; inventory constraint of 1 unit relaxed only heuristically (the locally optimal strategy violates it); Model I results omitted; the only true validation is live trading; backtest results require care in interpretation.

---

## 3. Charles-Albert Lehalle, Othmane Mounjid (2017/2018). "Limit Order Strategic Placement with Adverse Selection Risk and the Role of Latency." arXiv:1610.00261v4 [q-fin.TR], 15 Mar 2018 (v4 dated March 16, 2018). Affiliations: Capital Fund Management Paris and Imperial College London; Université Pierre et Marie Curie. (Cited by papers 4 and 5 as Market Microstructure and Liquidity 3(01):1750009, 2017.)

### Empirical part (Sec. 2)

**Imbalance (eq. 1):** Imb_t := (Q^Bid_t − Q^Ask_t)/(Q^Bid_t + Q^Ask_t). Stylised fact: E((P_{t+δt} − P_t) × sign(Imb_t) | Imb_t) > 0, P_t = (P^Bid_t + P^Ask_t)/2. Microprice P_{+∞}(t) = lim_{δt→+∞} E(P_{t+δt} | P_t, Imb_t). For large tick assets first limits suffice; for small tick assets more levels increase predictive power.
**Fig. 1 (AstraZeneca, 2013-01-02 to 2013-09-30, 376,672 trades):** (a) imbalance just before a trade vs average midprice move over the next 50 trades: highly linear positive relation (y range −8 to 8); (b) distribution of imbalance before a trade: activity concentrated at extreme imbalances (pct of events 0.35–0.75 over −0.8..0.8).
**Participant statistics.** For agent a with a limit-order trade at τ: Q^same_τ(a), Q^opposite_τ(a); ρ_τ(a) = (Q^same − Q^opposite)/(Q^same + Q^opposite); R(a) = (1/Card(T)) Σ_τ ρ_τ(a); neutralised R'(a) = (1/Card(T(buy))) Σ_{buy} ρ_τ + (1/Card(T(sell))) Σ_{sell} ρ_τ. Price profile: ΔP^mid_δt(τ,a) = (P^mid_{τ+δt} − P^mid_τ)/ψ̄ · ε_τ(a) (ε = +1 buy, −1 sell; ψ̄ = average spread); p_a(δt) = (1/Card(T)) Σ_τ ΔP^mid_δt(τ,a), δt from −5 to +5 minutes (plotted as −100 to 400 trades).
**Table 2 (AstraZeneca 2013-01 to 2013-09; average imbalance at limit-order fills, number of events):** Global Banks: Sell 0.35 (62,111), Buy −0.38 (63,566). HFP: Sell 0.32 (52,315), Buy −0.33 (46,875). Instit. Brokers: Sell 0.57 (6,226), Buy −0.52 (4,646).
**Fig. 2 (neutralised imbalance R'(a)):** institutional brokers accept fills at the most negative imbalance (≈ −0.5 on the plotted −0.6..0.1 scale), HFP at about half that; within HFP, market makers accept more negative imbalance than proprietary traders; global banks in between. **Fig. 3 (price profiles, y in spread units −0.10..0.04):** institutional brokers buy while price falls; for global banks price stable before, falls after; for HFP price rises before the fill (orders inserted shortly before the trade); HF proprietary traders suffer less post-trade adverse selection than HF market makers.
**Data:** NASDAQ-OMX direct feed recorded by Capital Fund Management, AstraZeneca, 2013-01-02 to 2013-09-30; labelled transactions (buyer ID, seller ID, size, price, timestamp) synchronised to order-book snapshots. **Table 1 (fragmentation, AstraZeneca / Vodafone, traded value):** BATS Europe 7.16% / 7.63%; Chi-X 19.27% / 20.02%; Primary market 72.24% / 61.09%; Turquoise 1.33% / 11.26%. Member groups (App. B, Tables 3–5): HFT = All Options, Hardcastle, IMC (MM), KCG Europe (MM), MMX, Nyenburgh, Optiver (prop), Spire Europe (prop), SSW, WEBB, Wolverine; Global banks = Barclays, Citigroup, Commerzbank, Deutsche, HSBC, Merrill Lynch, Nomura; Institutional brokers = ABG Sundal Collier, Citadel Securities, Erik Penser, Jefferies, Neonet, Remium, Timber Hill.

### Model (Sec. 3)

**Setting.** One buy limit order of atomic size q, horizon T_f (events, trades or seconds); large tick (spread = 1 tick); no posting inside the spread. State U^μ_t = (Q^{Before,μ}_t, Q^{After,μ}_t, Q^{Opp,μ}_t, P^μ_t): quantity ahead of the order, behind it, at the first opposite limit, and midprice; Q^Same = Q^Before + Q^After (q neglected).
**Flows (Fig. 4):** counting processes N^{Opp,+}, N^{Same,+} (insertions) with intensities λ^{Opp,+}(Q^Opp,Q^Same), λ^{Same,+}(Q^Opp,Q^Same); N^{Opp,−}, N^{Same,−} (cancellations/trades, not distinguished) with λ^{Opp,−}, λ^{Same,−}. Symmetry: λ^{Opp,+}(Q^Opp,Q^Same) = λ^{Same,+}(Q^Same,Q^Opp); λ^{Opp,−}(Q^Opp,Q^Same) = λ^{Same,−}(Q^Same,Q^Opp). Dynamics (eq. 2, reconstructed): Q^Opp_t = Q^Opp_{t−} + qΔN^{Opp,+} − qΔN^{Opp,−}; Q^Before_t = Q^Before_{t−} − qΔN^{Same,−} 1_{Q^Before_{t−} ≥ q}; Q^After_t = Q^After_{t−} + qΔN^{Same,+} − q 1_{0 ≤ Q^Before_{t−} < q} ΔN^{Same,−}.
**Depletion rules:** (1) Q^Opp = 0: price up one tick; Q^Opp ← Q^Disc(Q^Opp_{t−},Q^Same_{t−}), Q^Before ← Q^Ins(Q^Opp_{t−},Q^Same_{t−}), Q^After ← 0 (Fig. 5). (2) Q^Before = 0: order executed. (3) Q^After also 0: price down one tick; Q^Opp ← Q^Ins, Q^Before ← Q^Disc, Q^After ← 0; trader may reinsert at top of Q^Disc (Fig. 6). Q^Disc, Q^Ins random with laws conditional on the pre-depletion state; simultaneous events neglected.
**Controls C = {s, c}:** c = stay; s = cancel and wait, reinserting at the top of Q^Same when the state improves.
**Objective:** V_T(0,U) = sup_μ E[ΔP^μ_∞]; T^μ_Exec = inf{t ≥ 0: Q^{Before,μ}_t < q, μ_t = c} ∧ T_f; ΔP^μ_∞ = lim_{t→∞} P^μ_t − P^{Exec,μ}_{T_Exec}; P^Exec = P − 1/2 if executed before T_f, P + 1/2 otherwise (spread crossed at T_f). Benchmark = expected price at +∞ given imbalance (introduces adverse-selection cost; contrasted with Moallemi 2014's mid-at-t=0 benchmark).
**Discrete time (Sec. 3.2):** t_n = nΔt, n = 0..f; per step only one of five events (bid +1, bid −1, opposite +1, opposite −1, nothing); conjunctions O(λ²Δt) neglected. Chain U^μ_n = (Q^Before_n, Q^After_n, Q^Opp_n, P_n, Exec_n), Exec_n ∈ {−1 (already executed, cemetery), 0, 1 (executed at t_n)}, Exec_0 = 0. Microprice P_{∞,k} = F(Q^Opp_k, Q^Same_k, P_k) = P_k + (α/2)·(Q^Same_k − Q^Opp_k)/(Q^Opp_k + Q^Same_k), α = sensitivity of future price to imbalance. Execution price P_{Exec,k} = P_k + 1/2 when Exec_k = 0; P_k + 1/2 when Exec_k ∈ {−1,1} and P_{k+1} − P_k ≠ 0; P_k − 1/2 when Exec_k ∈ {−1,1} and P_{k+1} − P_k = 0 (as printed). k_0 = inf(k ≥ 0: Exec_k = 1) ∧ f; terminal value Z_{k_0} = P_{∞,k_0} − P_{Exec,k_0} (eq. 3). V_{U_0,f} = sup_{μ∈U} E(Z_{k_0}) = sup E(Σ_{i=1}^{f−1} g_i(U_i,μ_i) + g_f(U_f)), g_i = Z_i if Exec_i = 1 and μ_i = c, else 0; g_f = Z_f if Exec_f ∈ {0,1}. Dynamic programming (eq. 4): G_f = Z_f; G_n = max(P^c_n G_{n+1}, P^s_n G_{n+1}), P^c_n, P^s_n transition matrices under c and s. Forward pass enumerates reachable states, backward pass computes G_0 (Sec. 4). Appendix C: ΔP = ±0.5 + (α/2) × Imb.
**Transition probabilities (App. A), e.g.:** P^{(c)}(Q^Opp + 1) = λ^{Opp,+}_n Δt (1 − λ^{Opp,−}_n Δt)(1 − λ^{Same,−}_n Δt)(1 − λ^{Same,+}_n Δt); under s the same probability but the state becomes (p, q^bef + q^aft, 0, q^opp + 1, e) (order out of the book, all same-side volume counted ahead). Opposite depletion (q^opp ≤ 1, decrement): → (p+1, q^ins, 0, q^disc, e) with factor φ_{n+1}(q^disc, q^ins). Same-side decrement with q^bef = 0, q^aft > 1 under c → Exec = 1; under s → (p, q^aft − 1, 0, q^opp, 0). q^bef + q^aft = 1 decrement: → (p, q^disc, 0, q^ins, 1) under c, (…, 0) under s. Nothing: (1 − λ^{Same,−}Δt)(1 − λ^{Opp,+}Δt)(1 − λ^{Opp,−}Δt)(1 − λ^{Same,+}Δt). Total mass ≈ 1 + O(ΣλΔt) (Remark).
**Latency (Sec. 4.2, eq. 5):** slower participant modelled by U^μ_{τn}, τ ∈ N* latency factor (acts only every τ periods); Latency_{U_0,f}(τ) = V_{U_0,f} − V_{U_0,f,τ}, V_{U_0,f,τ} = sup_μ E(Z_{τ,f}).

### Numerical frameworks (Sec. 4)
- (NC) no control: always stay, join the bid when it changes. (OC) optimal control with {c, s}.
- (CONST): λ^{Same,+}_k = λ^{Opp,+}_k = 0.06, λ^{Same,−}_k = λ^{Opp,−}_k = 0.5 for all k; Q^Ins, Q^Disc constant.
- (IMB): λ^{Opp,+}(Q^Opp_k,Q^Same_k) = λ^{Same,+}(Q^Same_k,Q^Opp_k) = λ^+_0 + β^+ · Q^Opp_k/(Q^Opp_k + Q^Same_k); λ^{Opp,−}(Q^Opp_k,Q^Same_k) = λ^{Same,−}(Q^Same_k,Q^Opp_k) = λ^−_0 + β^− · Q^Same_k/(Q^Opp_k + Q^Same_k). When Q^Opp consumed: Q^Disc_k = ⌈q^disc_0 + θ_disc Q^Same_k⌉, Q^Ins = ⌈q^ins_0 + θ_ins Q^Same_k⌉; when Q^Same consumed, same with Q^Opp_k. (Stated as compatible with Huang et al. 2015 and different from Cont & De Larrard 2013 where Q^Disc = Q^Ins independent of imbalance.)
- Fig. 7a (CONST) parameters: λ^{Same,+} = λ^{Opp,+} = 0.06, λ^{Same,−} = λ^{Opp,−} = 0.5, α = 4, Q^Disc = 6, Q^Ins = 4, f = 20, q = 1, P_0 = 10; initial Q^Opp_0 from 2 to 12, Q^After_0 from 1 to 11, Q^Before_0 = 1.
- Fig. 7b (IMB) parameters: λ^+_0 = 0.06, λ^−_0 = 0.5, β^+ = 0.075, β^− = 0.25, q^disc_0 = 6, q^ins_0 = 2, θ_disc = 3, θ_ins = 0.5 (printed as "θdisc = 3, θdisc = 0.5"; second is θ_ins, reconstructed), α = 4, f = 20, P_0 = 10; same initial-state grid.
- Fig. 10 and 11: initial imbalance fixed at 0.5; Fig. 11 initial state Q^After_0 = 2, Q^Before_0 = 1, Q^Opp_0 = 1; α ∈ {2, 5, 10}; latency factor plotted 1.5–5.5.

### Main results
- **Fig. 7:** E_{U_0,μ}(ΔP | Exec) vs initial imbalance (−1..1) for NC and OC; OC ≥ NC everywhere; at highly negative imbalance the first action is cancel (red points); under IMB the agent cancels earlier than under CONST (more weight on cancellations). Plotted values range roughly −1.5 to 2.0 (CONST) and −1.5 to 1.5 (IMB). Downward slope at the far right explained in App. C (execution at T_f followed by a price move gives smaller ΔP than early execution without move).
- **Fig. 8a:** price improvement E_{μ*}(ΔP|Exec) − E_{μ^c}(ΔP|Exec) is non-negative, ≈0 for highly positive imbalance, up to ≈2 (CONST) for highly negative imbalance. **Fig. 8b:** E_{μ*}(P_{k_0}|Exec) − E_{μ^c}(P_{k_0}|Exec) negative for negative imbalance (optimal buys at a lower average midprice), range −0.8 to 0.1.
- **Fig. 9:** average strategy duration under OC always ≥ NC (cancellation postpones execution); under IMB duration increases with imbalance (plotted 2–20); stay ratio (9c) decreases as imbalance becomes negative (range 0.4–1.1).
- **Fig. 10a:** E_{μ*}(ΔP|Exec) increases with remaining time (1–10), concave, from ≈0.25–0.30 to ≈0.50–0.55, suggesting convergence to an "almost ergodic" limit. **Fig. 10b:** cancel fraction rises near T_f (more active close to maturity).
- **Fig. 11:** latency cost increases with τ; higher for larger α (CONST range ≈0.2–1.0; IMB ≈0.1–0.8 in units of ticks of ΔP). Conclusion (Sec. 4.2): value of imbalance predictability is eroded by latency; of two agents acting optimally by the same criterion, the faster earns more.

### System requirements implied
Observables: best bid and ask sizes; own position in queue (Q^Before, Q^After) — the controller uses queue position (Sec. 5); ability to cancel and reinsert at every LOB state change (the latency factor τ quantifies acting only every τ-th change). Parameters to estimate: λ^±_0, β^±, q^disc_0, q^ins_0, θ_disc, θ_ins, α (imbalance sensitivity of the microprice), horizon f; authors say these should be taken from observed values (Sec. 5) but do not estimate them in this paper. Computation: forward–backward enumeration, described as highly memory consuming.

### Limitations stated by authors (Sec. 3, 5)
Single limit order of small size (no influence on imbalance; no inventory); no distinction between cancellations and trades; unit jumps only; intensities depend on best-limit quantities only; no simultaneous events; large-tick only (no inside-spread posting); primary-venue liquidity used as proxy for all venues (no synchronisation across venues); one-agent optimum, not a game (cf. Lachapelle et al. 2016); simulations memory-consuming, no closed forms yet; value of speed may depend on market stress; not an exhaustive study of the exchange (one stock, Jan–Sep 2013).

---

## 4. Charles-Albert Lehalle, Othmane Mounjid, Mathieu Rosenbaum (2018). "Optimal liquidity-based trading tactics." arXiv:1803.05690v1 [q-fin.TR], 15 Mar 2018 (manuscript dated March 16, 2018). Affiliations: Capital Fund Management Paris and Imperial College London; École Polytechnique CMAP. Funding: ERC grant 679836 Staqamof, Chair Analytics and Models for Regulation.

### Empirical preliminaries (Sec. 2.1)
Definitions: Imb_t = ε_t (Q^1_t − Q^2_t)/(Q^1_t + Q^2_t), ΔP^mid_δ(t) = ε_t (P_{t+δ} − P_t)/ψ_t, Q^1 best bid, Q^2 best ask, ε_t = +1 buy / −1 sell event sign, ψ_t = P^Ask_t − P^Bid_t. **Fig. 2a:** average (signed) imbalance before Limit / Cancel / Market events (y range −0.1 to 0.3): participants insert limit orders when imbalance is negative (execution likely), cancel when positive, send market orders when highly positive. **Fig. 2b:** imbalance density before liquidity provision vs consumption events: activity concentrated at extreme imbalances (high provision at very positive imbalance attributed to inside-spread insertions, footnote 4). **Fig. 2c:** average price move after δ = 2 min vs imbalance: strongly positively related (y range −0.2 to 0.4). Footnote 5 quotes Stoikov: "Imbalance is the least well hidden secret of high frequency trading."

### Model

**Order book (Sec. 2.2).** U_t = (Q^1_t, Q^2_t, P_t), best bid quantity, best ask quantity, midprice; spread ψ fixed (large tick). Regeneration: when a limit is depleted, the book is redrawn from d^1_u (bid depleted) or d^2_u (ask depleted), u the state just before; support (N*)² × R. Generator for q = (q^1,q^2), n ∈ N*, e_1 = (1,0), e_2 = (0,1):
Q_{(q,p),(q+n e_i,p)} = λ^{i,+}(u,n) + Σ_{i=1}^{2} Σ_{k≥q^i} λ^{i,−}(u,k) d^i_{(q,p);(q+n e_i,p)};
Q_{(q,p),(q−n e_i,p)} = λ^{i,−}(u,n) + Σ_i Σ_{k≥q^i} λ^{i,−}(u,k) d^i_{(q,p);(q−n e_i,p)} if q^i > n;
Q_{(q,p),(q',p')} = Σ_i Σ_{k≥q^i} λ^{i,−}(u,k) d^i_{(q,p);(q',p')} if p' ≠ p.
λ^{i,+}(u,n): arrival rate of limit orders of size n at side i; λ^{i,−}(u,n): consumption rate of size n. Symmetry (eq. 1): λ^{1,+}(u,n) = λ^{2,+}(u^sym,n), λ^{1,−}(u,n) = λ^{2,−}(u^sym,n), d^1_u(u') = d^2_{u^sym}(u'^sym), u^sym = (q^2, q^1, −p).
**Ergodicity (Sec. 2.3).** Assumption 1: ∃ C_bound, z_0 > 1, δ > 0 with Σ_{n≥0} (z_0^n − 1)(λ^{1,+}(u,n) − λ^{1,−}(u,n)/z_0^n) ≤ −δ for q^1 ≥ C_bound. Assumption 2: Σ_n λ^{1,+}(u,n) + λ^{1,−}(u,n) ≤ H. Assumption 3 (regeneration bound): E[Σ_{j=1}^{2} z_1^{|U^{Disc,i,u}_j − C^{Disc}|_+}] < L. Assumption 4 (jumps bound): Σ_n z_2^n λ^{i,+}(u,n) < L_J. **Theorem 1:** under Assumptions 1–4 and price-independent rates/regeneration, Q_t = (Q^1_t, Q^2_t) is ergodic with ||P^t_q(·) − π||_TV ≤ B(q) ρ^t, ρ < 1 (Lyapunov proof App. B with V(q) = Σ_i z^{|q^i − C'_bound|_+}, QV ≤ −(1/2)δ^{(3)} V + d).
**Controlled state (Sec. 3.1).** U^μ_t = (Q^{Bef,μ}_t, Q^{a,μ}_t, Q^{Aft,μ}_t, Q^{2,μ}_t, I^μ_t, P^μ_t, P^{Exec,μ}_t): volume ahead of the agent's order, agent's order size, volume behind, best ask, inventory (remaining quantity to buy), midprice, cumulative acquisition cost. Q^1 = Q^Bef + Q^a + Q^Aft. Market-order consumption rate λ^{1,−}_m consumes Q^Bef first; cancellation rate λ^{1,−}_c consumes Q^Aft first (conservative: delays execution). After a regeneration with bid depleted, Q^a = 0; agent position redrawn from ι^i_u (natural choice: Q^Aft = 0, Q^Bef = new best bid). Agent's orders always carry the whole inventory (no splitting); initial I_0 = q^a.
**Controls:** l (insert I at top of bid queue if not already in), c (cancel), m (market order); μ piecewise-constant càdlàg in {l, c, m}; initial control c if nothing is posted.
**Execution dynamics.** Market order of size q^m from another participant with q^m > Q^Bef_{t−}: Q^a_t = Q^a_{t−} − 1_{q^m > Q^Bef_{t−}} min(q^m − Q^Bef_{t−}, Q^a_{t−}); I_t = Q^a_t; P^Exec_t = P^Exec_{t−} − ΔQ^a_t (P_{t−} − ψ/2). Own market order (μ = m): Q^a_t = 0, I_t = 0, P^Exec_t = P^Exec_{t−} + I_{t−}(P_{t−} + ψ/2 + α (I_{t−} − Q^2_{t−})_+), α = linear temporary impact. Under c: Q^a = 0, I and P^Exec unchanged. Terminal: Q^a_T = 0, I_T = 0, P^Exec_T = P^Exec_{T−} + I_{T−}(P_{T−} + ψ/2 + α (I_{T−} − Q^2_{T−})_+).
**Objective:** V_T(0,u) = sup_μ E[ f( E[ΔP^μ_∞ | F_{T^μ_Exec}] ) − c q^a T^μ_Exec ], T^μ_Exec = inf{t ≥ 0: I^μ_t = 0} ∧ T, ΔP^μ_∞ = lim_{t→∞} P^μ_t − P^{Exec,μ}_{T_Exec}, f Lipschitz, c ≥ 0 waiting cost. Two regimes: decisions at fixed frequency Δ^{−1} (latency/moderate HFT) or at any time (ultra-high-frequency).
**Long-term price impact (Sec. 4.1).** Assumption 5: λ^{1,+}(u,n) = 0 when q^1 + n > Q^max, λ^{1,−}(u,n) = 0 when q^1 > Q^max. Assumption 6: P ∈ τ_0 Z, |P^{Disc}| ≤ P̃^max, regenerated queues ≤ Q̃^max. Split ΔP^μ_∞ = ΔP'_∞ + (P_{T_Exec} − P^Exec_{T_Exec}). Define q^{−}_{ii'} = P_{U_i}[t_1 < t_2, U_{t_1−} = U_{i'}], q^{+}_{ii'} analogously (t_1/t_2 first bid/ask depletion), α^±_i average price moves at depletion, d^1_{i,k}, d^2_{i,k} regeneration transitions, q_i = Σ_{i'} (q^+_{ii'} α^+_{i'} + q^−_{ii'} α^−_{i'}), p_{i,k} = Σ_{i'} (q^+_{ii'} d^2_{i',k} + q^−_{ii'} d^1_{i',k}). **Proposition 1:** D = (I − A)^{−1} F with A_{i,k} = (p_{i,k} − p_{i,k^sym})/(1 − (p_{i,i} − p_{i,i^sym})) for i ≠ k, A_{i,i} = 0, F_i = q_i/(1 − (p_{i,i} − p_{i,i^sym})); I − A invertible. **Lemma 1:** R = [R^−, R^+] solves Q̃* R̃ = −z^1, R = M R̃ (eqs. 12–13), Q̃* block-tridiagonal generator without regeneration, invertible; diagonalisable when queues independent; constant-intensity eigenvalues λ^{k,j}_{a,b,β} = a + 2b cos(kπ/(n+1)) + 2β cos(jπ/(n+1)) (App. D.3.2).
**Value function regularity (Sec. 4.2, App. E).** Existence of optimal strategy in both regimes; no a priori uniqueness; regularisation by ordering c < l < m (choose the "least risky" among optimal decisions). Theorem 5: E(||U^μ_t − U'^μ_t||_p)^p ≤ K_0 e^{C_0 T} (||U_0 − U'_0||_p)^p under Assumptions 7 (regeneration smoothness) and 8 (exit dynamics: λ^{i,−}(u) 1_{q^i ≤ q_ε} ≥ β^−/ε). Proposition 2: V Lipschitz in space |V_T(t,U_1) − V_T(t,U_2)| ≤ A e^{C_0(T−t)} ||U_1 − U_2|| and in time |V_T(t,U_1) − V_T(t',U_1)| ≤ L_0 |t' − t|, L_0 = c q^a + A e^{C_0(T−t)} C. Propositions 3–4: execution-time sensitivity E|T^{Opti}_{Exec,2} − T^{Opti}_{Exec,1}| ≤ Δ e^{C_1(T−t)} ||U_1 − U_2|| + Δ K_1 (T − t) (fixed frequency, K_1 = 2 Q^max β) and ≤ K_0' ||U_1 − U_2|| (any time).
**Theorem 2 (fixed frequency Δ^{−1}):** for i > 0, at decision times t = kΔ < T: V(kΔ,·) = max( V^l((kΔ)^+,·), V^c((kΔ)^+,·), g(·) ) (eq. 3) coordinate-wise, g(u) = f(E[E^m_u[ΔP_∞]]); between decisions 0 = −c q^a 1 + A V(t,·) with A = ∂_t + Q (eq. 4); V(t,u) = g(u) when i = 0; V(T,u) = g(u) (eq. 5). Explicit solution between decisions: V_t = e^{(T−t)Q} g + (T−t)(−c q^a 1 + g̃) (App. F.1). Without c and l it is a Bermudan-option problem.
**Theorem 3 (any time):** max( A V − c q^a 1, V^l − V, V^c − V, g − V ) = 0 in the viscosity sense and a.e. (eq. 6), V = g at i = 0 and at T (eq. 7); ∂_t V continuous except on ∂{V = g}. American-option analogue. Optimal stopping-type sequence (eq. 2): τ_{i+1} = inf{t > τ_i: V_T(t,U_{t−}) = H^{−υ_i} V_T(t,U_{t−})}, υ_{i+1} = argmax_{r≠υ_i} E[V_T(τ_{i+1},(U_{τ_{i+1}−})^r)].
**Numerical scheme (Sec. 4.4.2):** discrete chain with P = e^{ΔQ}; V^Δ(i,u) = max( Σ_{u'} P_{u^l,u'} V^Δ(i+1,u') − c q^a Δ ; Σ_{u'} P_{u^c,u'} V^Δ(i+1,u') − c q^a Δ ; g(u) ) (eq. 8), V^Δ(n_f,u) = g(u); parallelisable. **Theorem 4:** |Ṽ^Δ(t,u) − V(t,u)| ≤ R (T − t) Δ with R = 4 c q^a H (eq. 9); μ^{Opti,Δ} → μ^{Opti} a.s. (eq. 10); finite-difference P = I + QΔ adds C Δ² error.

### Numerical results (Sec. 5)
- **Fig. 4 (fixed frequency):** Δ = 10 seconds, T = 100 seconds, rates estimated on Bund data (App. A), regenerated new bid = 5 and new ask = 3 after bid depletion (and symmetrically), q^a = 1, c = 0, tick δ = 0.01, f = identity; grid bid/ask sizes 10–60. Gain of optimal strategy minus "join the bid" is always ≥ 0, colour scale 0 to 0.024 (i.e. up to 2.4 ticks). Being active (cancel or market) is more useful when imbalance is highly positive than negative, because of priority value.
- **Fig. 5 (any time, discrete approximation):** Δ = 1 second, 10 periods, constant rates λ^{1,+} = λ^{2,+} = 0.06, λ^{1,−} = λ^{2,−} = 0.12, new bid 5 / new ask 3, q^a = 1, c = 0.0085, δ = 0.01, f identity; initial Q^Bef = 0, Q^1 = 11 with Q^2 = 1..11, and Q^2 = 11 with Q^1 = 10..1. Gain per tick (y −0.5..0.5): highly negative imbalance → cancel (adverse selection); highly positive → market order or stay (priority valuable since Q^Bef = 0, printed as "fixed equal to 1"); near-zero imbalance → market order to save waiting cost. Optimal strategy significantly better than join-the-bid.
- **App. A, Fig. 6 (Bund, Q^1,Q^2 in AES units, grid 10–45):** λ^{1,+} colour scale 3.6–13.2, λ^{1,−} 3–24 (events per unit time, units not stated); growth ratios τ^{1,+} = λ^{1,+}/λ^{1,−} and τ^{2,+} scale 0.54–1.38; more insertions when imbalance negative (Q^2 ≫ Q^1), more cancellations when positive; bid queue grows when Q^1 ≪ Q^2 and shrinks when Q^1 ≫ Q^2.
- **Fig. 7 (quantities after depletion of bid, grid 25–55):** new bid Q^{New,1} scale 17.5–57.5 (depends mainly on Q^2), new ask Q^{New,2} scale 8–36 (depends on both), ratio r^+ = Q^{New,1}/Q^{New,2} scale 5–40 with maxima when bid low/ask high (mean reversion) and when both high (large consuming order).
- **Fig. 8:** E_{U_0}[ΔP_∞] via Proposition 1, scale −0.008 to 0.008 (tick 0.01): positive when imbalance positive; bid–ask symmetry respected.
- **Fig. 9:** empirical vs Monte Carlo distributions of Q^1, Q^2 after 20 events (the control's duration) are close.

### Data
Bund futures, Eurex Frankfurt, one week 1–5 September 2014, 8 a.m.–10 p.m. Frankfurt time, best-limit quantities and prices event by event with microsecond accuracy, event type/side/size; 3 407 574 events. Estimation as in Huang et al. (2015); regeneration laws from empirical post-depletion states.

### System requirements implied
Observables: best bid and ask quantities and sizes of all events, own order size and quantities ahead/behind it (Q^Bef, Q^Aft), own inventory, acquisition price; decision at fixed interval Δ or at every event. Parameters: λ^{i,±}(Q^1,Q^2,n) on a grid (in AES units), regeneration laws d^i_u and post-depletion price moves α^±, Q^max, waiting cost c, impact α, horizon T, f. Value function computed by backward induction over the 7-dimensional state (parallelisable); long-term impact by solving linear systems of Proposition 1/Lemma 1.

### Limitations stated by authors
Spread fixed constant (can be relaxed by enlarging state space, fn. 1); no splitting of the inventory (fn. 3); no limit orders above best limits; conservative execution convention (fn. 6); uniqueness of optimal strategy not guaranteed, needs regularisation; Assumption 5 (bounded queues) and 6 needed for computation; only best limits modelled to keep state space small.

---

## 5. Sergio Pulido, Mathieu Rosenbaum, Emmanouil Sfendourakis (2024). "Understanding the worst-kept secret of high-frequency trading." arXiv:2307.15599v2 [q-fin.TR], 23 Jul 2024 (manuscript dated July 24, 2024; v1 July 2023). Affiliations: Université Paris-Saclay/ENSIIE/Univ Evry LaMME; CMAP École polytechnique. Funding: chairs "Deep finance & Statistics" and "Machine Learning & systematic methods in finance" of École polytechnique. (Note: the task brief labels this paper "Lehalle et al. 2023"; the file's author list is Pulido, Rosenbaum, Sfendourakis.)

### Model (Sec. 3)

**Imbalance:** I = (q^b − q^a)/(q^b + q^a). Weighted mid P^w = ((I+1)/2) P^a + ((1−I)/2) P^b (Sec. 1, reconstructed from extraction). Viewpoint: imbalance as the market maker's optimal response to prices, not a predictor.
**Prices.** Efficient price S: dS_t = σ dW_t (Bachelier). Tick δ > 0; midprice P on the grid δ/2 + δZ. Model with uncertainty zones (Robert & Rosenbaum 2011), relative zone size η > 0: when S hits P_{t−} + δ(1/2 + η), P jumps up; when S = P_{t−} − δ(1/2 + η), P jumps down (printed jump "P_{t−} + 2δ" is the extraction of a fraction; the construction in App. A and P^{t,y,p}_s = p + δ Σ_{u≤s}(1_{ΔY_u<0} − 1_{ΔY_u>0}) give a jump of one tick δ — reconstructed). Size of uncertainty zone δη. η estimated by η̂ = N^c/(2N^a) (continuations over twice alternations). Signed distance Y = S − P ∈ 𝒴 := (−δ(η+1/2), δ(η+1/2)); after hitting b = δ(η+1/2) it restarts at b_0 = δ(η − 1/2); after a = −δ(η+1/2) at a_0 = δ(−η+1/2). Notation ȳ := δ(η+1/2), y_+ := δ(η−1/2), y_− := δ(−η+1/2). Fig. 1 sample path: σ = 0.002, δ = 0.01, η = 0.2, horizon [0,60].
**Market orders.** Marked Poisson processes N^a on [0,T] × 𝒬^{+,a}_n, N^b on [0,T] × 𝒬^{+,b}_n, marks = volumes with laws μ^a, μ^b (q̄^a, q̄^b in their supports). Under P^{t,y} (Doléans-Dade change of measure L^{t,y}), intensity kernels Λ^a(t,Y_t) μ^a(dz) dt and Λ^b(t,Y_t) μ^b(dz) dt; Λ^a, Λ^b ∈ C^α, positive, bounded by Λ*. Market orders depend on the efficient–mid distance and are not influenced by the market maker (rules out manipulation).
**Market maker.** Single liquidity provider, quotes only at P ± δ/2 (large-tick primary-market argument, Remark 4 excludes other placements). Inventory bounded |Q| ≤ Q̄. Discrete case n ∈ N*: volumes multiples of Q̄/n; 𝒬^{+,a}_n = {0, Q̄/n, ..., q̄^a}, 𝒬_n = {−Q̄, −Q̄+Q̄/n, ..., Q̄}; continuous case n = ∞: [0, q̄^a], [−Q̄, Q̄]. q̄^a, q̄^b ≤ 2Q̄. Inventory: Q^{t,Q,q}_s = Q + ∫_{(t,s∨t]×𝒬^{+,b}} (q^b_u ∧ z) N^b(du,dz) − ∫ (q^a_u ∧ z) N^a(du,dz) (if market order z exceeds quote q, the whole q is consumed, Remark 5). Admissible controls A_{t,Q}: predictable, q^a_s ≤ Q_{s−} + Q̄, q^b_s ≤ −Q_{s−} + Q̄.
**P&L** (liquidation at efficient price at T): PnL^{t,Q,y,q}_s = ∫ (q^a_u ∧ z)(δ/2 − Y_u) N^a(du,dz) + ∫ (q^b_u ∧ z)(δ/2 + Y_u) N^b(du,dz) + σ ∫_t^{s∨t} Q_u dW_u.
**Objective (eq. 1):** J(t,Q,y,q) = E^{t,y}[−exp(−γ (PnL_T − ℓ(Q_T)))], γ > 0 risk aversion, ℓ terminal inventory penalty (continuous if n = ∞); U(t,Q,y) = sup_{q∈A_{t,Q}} J.
**Hamiltonians (Def. 1):** H^a_n(φ,Q,y,μ^a) = sup_{q ∈ 𝒬^{+,a}_n ∩ [0,Q+Q̄]} ∫ e^{−γ(q∧z)(δ/2 − y)} φ(Q − z∧q) μ^a(dz); H^b_n(φ,Q,y,μ^b) = sup_{q ∈ 𝒬^{+,b}_n ∩ [0,−Q+Q̄]} ∫ e^{−γ(q∧z)(δ/2 + y)} φ(Q + z∧q) μ^b(dz).
**HJB (eq. 2):** 0 = ∂_t u^Q + (σ²/2) ∂²_yy u^Q − σ²γQ ∂_y u^Q + (σ²γ²Q²/2) u^Q − (Λ^a + Λ^b)(t,y) u^Q + Λ^a(t,y) H^a((u^R)_{R∈𝒬_n}, y, Q) + Λ^b(t,y) H^b((u^R)_R, y, Q), for (t,y) ∈ [0,T) × 𝒴, Q ∈ 𝒬_n.
**Boundary conditions (eq. 3):** u^Q(T,y) = −e^{γℓ(Q)}; u^Q(t,ȳ) = u^Q(t,y_+); u^Q(t,−ȳ) = u^Q(t,y_−) (nonlocal). Log-transform v^Q = −ln(−U): eq. (28) 0 = ∂_t v^Q + (σ²/2)∂²_yy v^Q − (σ²/2)(∂_y v^Q + γQ)² + (Λ^a+Λ^b) + Λ^a h^a(v, γ(δ/2 − y), Q) + Λ^b h^b(v, γ(δ/2 + y), Q), with log-Hamiltonians h^a(g,k,Q) = sup_q ∫ −e^{−k(q∧z) − g(Q−q∧z) + g(Q)} μ^a(dz) (eq. 27); v^Q(T,y) = −ℓ(Q).

### Main results
- **Theorem 1 (existence and convergence):** (i) there exist (u^Q)_{Q∈𝒬_n} continuous in (t,y,Q), u^Q ∈ C^{1,2}([0,T)×𝒴), sup_Q |u^Q|_{2+β} < ∞ for some β ∈ (0,1), solving (2)–(3); β depends only on α, T, Q̄, δ, γ, σ, η, Λ* and not on n, μ^a, μ^b, q̄^a, q̄^b. (ii) discrete-inventory solutions converge uniformly to the continuous one as n → ∞ (with μ^a_n, μ^b_n defined by binning, eq. C.1). Proof (Sec. 7): iterated linear problems (eq. 16) with Schauder estimates |u^Q_{k+1}|_{2+β} ≤ C_1(e^{γℓ*} + |f^Q_k|_β), contraction via Grönwall with g_k(t) := e^{ct} sup |u^R_{k+1} − u^R_k|, c := σ²γ²Q̄²/2 + 2Λ*, bound g_k(t) ≤ 3 C_1 e^{γℓ*} C^{k−1} (T−t)^{k−1}/(k−1)!; Krylov–Safonov estimates (App. B.4); Arzelà–Ascoli.
- **Theorem 2 (verification):** (i) measurable maximisers q̂^a, q̂^b : [0,T] × 𝒬_n × 𝒴̄ → [0,∞) with q̂^a ≤ Q + Q̄, q̂^b ≤ −Q + Q̄ attaining H^a, H^b; (ii) unique control q* with q*^a_s = q̂^a(s∨t, Q_{s−}, Y_s), q*^b_s = q̂^b(s∨t, Q_{s−}, Y_s) (eq. 4); (iii) u^Q(t,y) = U(t,Q,y) = J(t,Q,y,q*); (iv) any optimal control is a.e. in the argmax sets. Lemma 1: e^{−γ PnL_s} ≤ M with E^{t,y}[M^k] < ∞ for all k (M = exp(γδηN_T + 4γσQ̄ sup|W| + γσQ̄ Σ|W_{t_{i+1}} − W_{t_i}|)).
- **Proposition 1 (n = ∞):** U < 0; if ℓ convex, Q ↦ −ln(−U(t,Q,y)) is strictly concave on [0,T) × 𝒴̄ (proved by a Korevaar-type maximum principle on C(t,y,Q,Q',λ) = v^{(1−λ)Q+λQ'} − (1−λ)v^Q − λv^{Q'}, Sec. 8.1).
- **Theorem 3 (n = ∞, ℓ convex):** argmax over q of ∫ e^{−γ(q∧z)(δ/2−y)} U(t,Q−q∧z,y) μ^a(dz) equals argmax of e^{−γq(δ/2−y)} U(t,Q−q,y) and is a singleton (same on bid side); every optimal control equals q* ds⊗dP-a.e.; q̂^a, q̂^b are continuous on [0,T) × 𝒬_∞ × 𝒴̄.
- **Numerical (Sec. 5), implicit–explicit finite differences (implicit on linear part, explicit on Hamiltonians), n_t = 7500 time steps, n_y = 350 steps in 𝒴; base parameters n = 100, T = 3600, δ = 0.01, η = 0.2, Q̄ = 50; intensities Λ^a(y) = Ay + B, Λ^b(y) = −Ay + B (reconstructed assignment; the text states Λ^b: y ↦ −Ay + B and positivity condition |A| δ(η + 1/2) < B); q̄^a = q̄^b = 100; execution measure μ^a({q}) = μ^b({q}) = 0.9^q / Σ_{i=0}^{100} 0.9^i for q ∈ {0,…,100}; penalty ℓ(Q) = 0.001·Q².**
  - Fig. 2 (γ = 1, σ = 0.005, A = 10, B = 0.1; q̂^a vs time 0–3500 for y ∈ {−0.00467, −0.00233, 0.00000, 0.00233, 0.00467}, Q ∈ {−10, 0, 10}; y-axis 0–25): optimal quotes constant in t for most of the horizon; near T the MM steers inventory toward 0 because trade profit hardly compensates ℓ.
  - Fig. 3 (same parameters; Q ∈ {−15, −8, 0}; y from −0.006 to 0.006; quotes 0–35): q̂^a(t,Q,·) nonincreasing in y, q̂^b nondecreasing; for some y the MM quotes zero on a side (selling when y > δ/2 loses money; even y < δ/2 may not compensate inventory risk); negative inventory → buy more, sell less.
  - Fig. 4 (quoted imbalance (q^b − q^a)/(q^b + q^a) vs y for Q ∈ {−15, −10, 0, 10, 15}; panels: (γ=1, σ=0.005, A=10, B=0.1), (γ=0.5, σ=0.002, A=10, B=0.1), (γ=0.5, σ=0.005, A=15, B=0.2)): higher imbalance ↔ higher Y_t, i.e. the optimal imbalance is predictive of the next move; dependence on inventory Q (unknown to outside observers); for fixed Q and ignoring quoting bounds the relation is essentially affine in some cases.
  - Fig. 5 (σ = 0.005, A = 15, B = 0.2; γ ∈ {0.5, 1, 2}): larger γ → inventory kept closer to 0 (utility loss quadratic in γ, gain linear). Fig. 6 (γ = 0.5, A = 10, B = 0.1; σ ∈ {0.002, 0.005, 0.01}): larger σ → same effect. Fig. 7 (γ = 1, σ = 0.005; (B,A) ∈ {(0.1,10), (0.2,10), (1,10), (40,0)}): larger intensities → bigger quotes; with B = 40 the MM quotes even at an immediate loss q(y − δ/2), expecting to buy back quickly for net qδ − ε. Quote axes 0–60.
  - **Sec. 5.3 platform tick size.** Platform value W(t,Q,y) = E^{t,y}[∫ (q̂^a ∧ z) N^a + ∫ (q̂^b ∧ z) N^b] (eq. 5), PDE (6): 0 = ∂_t W + (σ²/2)∂²_yy W + Λ^a ∫ (W(t,Q − q̂^a∧z, y) − W + q̂^a∧z) μ^a(dz) + Λ^b ∫ (W(t,Q + q̂^b∧z,y) − W + q̂^b∧z) μ^b(dz), W(T,·) = 0, same nonlocal boundary conditions (7). Parameters: Λ^a(y) = A e^{(By)∧0}, Λ^b(y) = A e^{(−By)∧0}, A = 1.5, B = 200; T = 240; q̄^a = q̄^b = 100; same power-law μ; ℓ(Q) = 0.005·Q²; η = η_0 √(δ/δ_0) with η_0 = 0.2, δ_0 = 0.1 (Dayri–Rosenbaum 2015 eq. 5); only δ with η < 1/2. Fig. 8 (W(0,0,·) averaged over y vs δ ≈ 0.002–0.012 or to 0.020): optimal tick sizes 0.0032 (σ = 0.005), 0.0044 (σ = 0.0075), 0.0064 (σ = 0.01), 0.015 (σ = 0.015); W decreases with σ (plotted ≈25500–29500 for σ=0.005, ≈23000–27000 for 0.0075, ≈14000–24000 for 0.01, ≈4000–12000 for 0.015). Interpretation: too small a tick gives low profit per trade; too large a tick pushes quotes away from the efficient price and reduces market-order arrivals.

### Data
No market data. All results are theoretical or from numerical solution of the HJB system with the parameter sets listed above.

### System requirements implied
The market maker observes the efficient price S (equivalently Y = S − P) — in practice to be estimated from LOB, order flow, trades, or a primary market (Remark 1) — her inventory, and time; she controls only the volumes at P ± δ/2, updated continuously (Markovian feedback q̂(t,Q,Y)). Parameters: σ, δ, η (from continuation/alternation counts), Λ^a, Λ^b(y) (market-order intensity as function of efficient–mid distance), market-order size laws μ^a, μ^b, γ, ℓ, Q̄, q̄. Solution requires solving a coupled system of |𝒬_n| parabolic PDEs (101 inventory levels in the examples) on a 7500 × 350 grid.

### Limitations stated by authors
Efficient price assumed observable (Remark 1); quoting restricted to P ± δ/2, other placements would complicate the problem (Remark 4); posted volumes do not affect price moves or order arrivals; single market maker; whole quote consumed when z > q (Remark 5); uniqueness of optimal policy proved only for continuous inventory (n = ∞) and convex ℓ; liquidation at efficient price at T assumed; the price–imbalance relation depends on the MM's inventory, unobservable externally; negative A (more market orders when disadvantageous to takers) labelled unrealistic; time horizon plays a minimal role (Fig. 2), used to justify T = 240 in Sec. 5.3.
# Market-making papers using Hawkes processes: fact notes (part 4)

Source files: /Users/vm/book/sources/papers/lit/arxiv_2003.05958.txt, arxiv_2109.15110.txt, arxiv_2610.16524.txt, arxiv_2609.22785.txt. Formulas are transcribed from the text extraction; where the extraction was garbled the formula is rebuilt from context and marked "(reconstructed)".

---

## 1. Paul Jusselin (2020). "Optimal market making with persistent order flow." École Polytechnique, CMAP. arXiv:2003.05958v2 [q-fin.TR], 26 Oct 2020 (manuscript dated October 27, 2020). Venue not stated in the file; the reference list of arXiv:2609.22785 cites it as SIAM Journal on Financial Mathematics, 12(3), 1150–1200, 2021.

### Model (Section 1, Section 2)

- Market: one market maker controls the best bid and best ask; market takers send market orders of unit volume only. N^a_t = number of buy market orders in [0,t] (hit the ask), N^b_t = number of sell market orders. Inventory i_t = N^b_t - N^a_t, i_0 = 0.
- Controls: bid and ask spreads δ = (δ^a, δ^b). Best ask = P + δ^a, best bid = P - δ^b, P the fundamental price. Admissible set A = {δ = (δ^a, δ^b) ∈ R_+^2 s.t. δ is predictable} w.r.t. the natural filtration of (P, N^a, N^b) (Section 5.1).
- Hawkes specification: two separate one-dimensional processes (no cross-excitation), same kernel K for both sides, nonlinear link Φ:
  λ^{a,0}_t = Φ( ∫_0^t K(t-s) dN^a_s ),  λ^{b,0}_t = Φ( ∫_0^t K(t-s) dN^b_s ),
  Φ continuous, K a completely monotone L^1 function on R_+ (footnote 1; K extended by 0 on R_-^*, footnote 3).
- How quotes enter the intensity (Section 1): λ^{a,δ}_t = e^{-(k/σ) δ^a_t} λ^{a,0}_t,  λ^{b,δ}_t = e^{-(k/σ) δ^b_t} λ^{b,0}_t, with k > 0 a constant and σ the price volatility; motivated by the empirical result that trades per unit time decrease with spread/volatility ([8, 20, 26]). With zero spreads N^a, N^b are generalized Hawkes processes with kernel K.
- Price (Eq. 1): dP_t = d(t, P_t) dt + σ dW_t, d Lipschitz. No price impact of trades.
- Objective (Eq. 2): sup_{δ∈A} E^δ[ G(i_T, P_T) e^{-rT} + ∫_0^T e^{-rs} ( g(i_s, P_s) ds + δ^a_s dN^a_s + δ^b_s dN^b_s ) ], r > 0, g and G continuous with at most quadratic growth; typical choices G(x,y) = xy, g(x,y) = -x^2. Equivalent form (Eq. 3, Appendix B.3): sup_{δ∈A} E^δ[ G(i_T,P_T)e^{-rT} + ∫_0^T e^{-rs}( g(i_s,P_s) + δ^a_s λ^{a,δ}_s + δ^b_s λ^{b,δ}_s ) ds ].
- Markovian state (Section 1): X^K = (P, i, θ^{K,a}, θ^{K,b}) with θ^{K,a}_t(u) = ∫_0^t K(u-s) dN^a_s, θ^{K,b}_t(u) = ∫_0^t K(u-s) dN^b_s; these are random functions R_+ → R_+, so the state space is infinite-dimensional (footnote 2: in the exponential case (P, i, N^a, N^b, λ^b, λ^a) is Markovian). Domain: θ^{K,j}_t ∈ Θ^K_t = { Σ_{i=1}^n K(· - T_i), n ∈ N, T_1 ≤ ... ≤ T_n ≤ t } (Section 2.1); E^K = {(t,x) ∈ [0,T] × X^K_T s.t. x ∈ X^K_t}; norm ‖x‖ = sqrt(p^2 + i^2 + ‖θ^a‖_1^2 + ‖θ^b‖_1^2).
- Generators (Section 2.2): L_P φ = d(t,p) ∂_p φ + (1/2) σ^2 ∂^2_{pp} φ; D^K_a φ(t,x) = φ(t, p, i-1, θ^a + K(· - t), θ^b) - φ(t,p,i,θ^a,θ^b); D^K_b φ(t,x) = φ(t, p, i+1, θ^a, θ^b + K(· - t)) - φ(t,p,i,θ^a,θ^b).
- HJB (HJB)^K: F(x, U, ∇U, ∂^2_{pp}U, D^K U) = 0 on E^K, U(T,y) = G(i,p), where
  F(x,u,q,A,I) = r u - q_1 - d(t,p) q_2 - (1/2) σ^2 A - g(i,p) - sup_{δ∈R_+} Φ(θ^a(t)) e^{-(k/σ)δ} (δ + I_1) - sup_{δ∈R_+} Φ(θ^b(t)) e^{-(k/σ)δ} (δ + I_2).
- Maximizers (Eq. 4): δ^{*a} = (σ/k - I_1)^+, δ^{*b} = (σ/k - I_2)^+.

### Main results

- Theorem 2.1 (Section 2.4, proof Section 5.2): (i) unique viscosity solution U^K with polynomial growth to (HJB)^K; (ii) U^K(0) equals the value of problem (3); (iii) problem (2) admits an optimal feedback control δ^{K,*}_t = δ^K(t, X^K_t) with (Eq. 5) δ^K_a = (σ/k - D^K_a U^K)^+, δ^K_b = (σ/k - D^K_b U^K)^+. Implementing it "is equivalent to monitor the list of arrival times of buy and sell market orders." Proof steps: comparison result (Prop. 5.1 bounded; Prop. 5.2 polynomial growth, using w(t,x) = e^{M(T-t)}(1 + ‖x‖^{2k})), continuation utility U^K(t,x) = sup_δ J^K(t,x;δ) with |U^K| ≤ κ(1 + ‖x‖^2) (Eq. 15, Lemma B.1), dynamic programming principle (Theorem 5.1), verification (Prop. 5.3), adapted Crandall–Ishii lemma (Lemma D.1, Appendix D). Viscosity definitions via test functions (Def. 2.1) and semi-jets (Def. 2.2), shown equivalent in Appendix C.
- Proposition 3.1 (Section 3.1, proof 5.3): if continuous L^1 kernels K_n → K in L^1 and uniformly on [0,T], K completely monotone, then U^K(x) = lim_{(y,n)→(x,+∞)} U^{K_n}(y) (Eq. 6).
- Proposition 3.2: under the same hypotheses, almost surely lim_{n→∞} δ^{K_n,*}_t = δ^{K,*}_t for every t.
- Section 3.2, sum-of-exponentials case: K_{α,γ}(t) = Σ_{i=1}^n α_i e^{-γ_i t} 1_{R_+}(t), α, γ ∈ R^n_+. Auxiliary processes c^{j,i}_t = ∫_0^t α_i e^{-γ_i(t-s)} dN^j_s, with λ^{j,0}_t = Φ(Σ_{i=1}^n c^{j,i}_t) and dc^{j,i}_t = -γ_i c^{j,i}_t dt + α_i dN^j_t. State Y^{α,γ}_t = (t, P_t, i_t, (c^{a,i}_t)_{i≤n}, (c^{b,i}_t)_{i≤n}) is Markovian on E^n = [0,T] × R × Z × R^n_+ × R^n_+ (dimension 2n+2). Generators D^α_a U = U(t,p,i-1,c^a + α, c^b) - U, D^α_b U = U(t,p,i+1,c^a,c^b + α) - U. HJB (HJB)^{α,γ} with
  G_{α,γ}(x,u,q,h,A,I) = r u - h_1 - d(t,p) h_2 - (1/2)σ^2 A - ⟨γ, q_1⟩ - ⟨γ, q_2⟩ - g(i,p) - sup_δ Φ(Σ c^{a,i}) e^{-(k/σ)δ}(δ + I_1) - sup_δ Φ(Σ c^{b,i}) e^{-(k/σ)δ}(δ + I_2).
  Theorem 3.1: unique viscosity solution U^{α,γ}; optimal control δ^{α,γ}_a = (σ/k - D^α_a U^{α,γ})^+, δ^{α,γ}_b = (σ/k - D^α_b U^{α,γ})^+; (iv) U^{K_{α,γ}} = U^{α,γ} ∘ R_{α,γ}, R_{α,γ} built in Appendix E from derivatives θ^{a(j)}_t(T) = Σ_i c^{a,i}_t (-γ_i)^j e^{-γ_i(T-t)} (Eq. 25) via an invertible Vandermonde matrix A_{ij} = (-γ_i)^j.
- Lemma 3.1 (Section 3.3, Appendix F): any completely monotone K ∈ L^1 is a Laplace transform K(x) = ∫_0^∞ e^{-ux} m(du) (Eq. 7); there is a sequence (α_n, γ_n) with K_{α_n,γ_n} → K in L^1 and uniformly on compacts, with ‖K_{α_n,γ_n}‖_1 = ‖K‖_1 and K_{α_n,γ_n}(0) = K(0). Construction: A_n = √n, regular grid (a_i) of [0, A_n] with mesh 1/√n, K_n(t) = Σ_{i=0}^{n-1} e^{-a_{i+1} t} ∫_{a_i}^{a_{i+1}} m(du) ≤ K(t); error |K_n(t) - K(t)| ≤ (T/√n) ∫_0^∞ m(du) + ∫_{A_n}^∞ m(du); then corrected by adding α_n e^{-β_n ·} with α_n = K(0) - K_n(0), β_n = α_n/(‖K‖_1 - ‖K_n‖_1).
- Recipe (Section 3.4): (1) fix n and choose α, γ ∈ R^n_+ with K_{α,γ} closest to K; (2) approximate U^{α,γ} numerically, i.e. the feedback δ^{α,γ}; (3) monitor Y^{α,γ} and apply δ^{α,γ}(t, Y^{α,γ}). For n > 2 finite differences are "very unlikely" usable; the paper uses the branching-process probabilistic representation of semilinear PIDEs of Henry-Labordère et al. [13] (Appendix H), after approximating the HJB generator by a second-order polynomial f(U, D^α U) = f_0 + f_1 U + f^a_{2,1} D^α_a U + f^b_{2,1} D^α_b U + f^a_{2,2}(D^α_a U)^2 + f^b_{2,2}(D^α_b U)^2 and assuming the approximated PIDE has a strong solution. Particle jumps ∆^a = (-1, α, 0), ∆^b = (1, 0, α) (price variable dropped). Labels l drawn uniformly on T = {0, 1, (2, j, d, ε)}, d ∈ {0,1,2}, j ∈ {a,b}, ε ∈ {0,1}^d; D_j u^d = 2^d E[Π_{k=1}^d u(t, x + ∆_j ε_k)(-1)^{1-ε_k}] with ε_k i.i.d. Ber(1/2) (Appendix H.1). Feynman–Kac: U(t,x) = E[ f(U,D^α U)(τ, X̃^{t,x}_{t+τ}) 1_{t+τ<T} / ρ(τ) ] (Eq. 26), τ with density ρ.

### Numerical parameters and results (Section 4)

- Simplified problem (N): sup_{δ∈A} E^δ[ ∫_0^T δ^a_s dN^a_s + δ^b_s dN^b_s - μ i_s^2 ds ], i.e. G = 0, g(i,p) = -μ i^2. k/σ = 20, μ = 0.1 (the same symbol μ is used for the inventory penalty and for the Hawkes baseline). Price variable discarded from the PIDEs.
- Section 4.1: Φ(x) = μ + x, K(t) = (α_1 e^{-γ_1 t} + α_2 e^{-γ_2 t}) 1_{R_+}(t), so λ^{j,0}_t = μ + ∫_0^t K(t-s) dN^j_s. Three controls computed by finite differences:
  (a) δ^0: market maker believes Poisson flows with intensity μ^0 = 1.
  (b) δ^1: believes Hawkes with kernel K_1(t) = α^1 e^{-γ^1 t}, μ^1 = 0.1, γ^1 = 1, α^1 = 0.9 (branching ratio α^1/γ^1 = 0.9).
  (c) δ^2 = δ^{K,*}: μ = 0.1, γ^2 = (1, 1), α^2 = (0.45, 0.45).
  Result (Figure 1, initial condition c^a = (0,10), c^b = (0,10), i = -10): the exponential-kernel Hawkes strategy gives a 10% gain over the Poisson strategy; two exponentials give "another 10% gain." Figures 2 and 3: value-function differences δ^2 vs δ^1 and δ^2 vs δ^0 for c^a = (10, 0), c^{b,1} = 10.
- Section 4.2: K(t) = [λ/(λ + (t+ε)^α)] · [1/(t+ε)^β] 1_{R_+}(t), λ = 0.1, α = 0.7, β = 0.4, ε = 0.01 (shift for numerical purposes). Approximating sequence from Appendix G via Mittag-Leffler density f^{α,λ} with Laplace transform L[f^{α,λ}](t) = λ/(λ + t^α) and L[D^β f^{α,λ}](t) = λ/(λ + t^α) · 1/t^β; K_n(t) = Σ_{i=0}^{n-1} e^{-c_{i+1}ε} D^β f^{α,λ}(c_{i+1})(c_{i+1} - c_i) e^{-c_{i+1} t}, c_i = i/√n; the text states α^n_i = (i+1)/√n and γ^n_i = e^{-c_{i+1}ε} D^β f^{α,λ}(c_{i+1})(c_{i+1} - c_i), then rescales α^n to match the L^1 norm. Evaluation points x^n_0 = (0, 0, 5K_n, 0), x^n_1 = (0, 5, 5K_n, 0), x^n_2 = (0, -5, 5K_n, 0) and x_0 = (0,0,5K,0), x_1 = (0,5,5K,0), x_2 = (0,-5,5K,0). Figure 4: log relative difference between U^{K_n}(x^n_i) and U^K(x_i), T = 1, with a linear regression line in red; the convergence U^{K_n}(x^n_i) → U^K(x_i) is shown.

### Data and benchmarks

- No market data; all results are model-based numerics. Benchmarks are the misspecified strategies δ^0 (Poisson) and δ^1 (single exponential).

### Requirements on a trading system

- Observables: the arrival times of buy and sell market orders (equivalently θ^a, θ^b), the inventory, and the fundamental price; for the implementable version, the 2n auxiliary states c^{j,i}_t updated at each market order (jump by α_i) and decayed at rate γ_i between orders.
- Quotes δ^{α,γ}(t, Y^{α,γ}_t) are a feedback function of the current state, so they change at every market-order arrival and continuously in between (predictable control).
- Parameters to estimate: the kernel K (completely monotone), Φ, k/σ, then α, γ ∈ R^n_+ fitting K (Appendix F/G Riemann-sum construction).
- Compute: offline solution of a (2n+2)-dimensional PIDE (finite differences for n ≤ 2; branching Monte Carlo otherwise); online evaluation of the stored feedback map.
- Execution assumptions: market maker always at the best quotes; any market order on a side fills one unit with the maker with the thinned intensity e^{-(k/σ)δ}; no queue position, no latency, no cancellations, no order-size modelling.

### Limitations stated by the author

- The HJB domain is infinite-dimensional so classical numerics cannot be applied directly (Sections 1, 2.4).
- "The only flaw of this method is that the set E^n is a subset of a vector space of dimension 2n+2. Hence when n is larger than 2 it is very unlikely that simple finite differences methods can be used" (Section 3.4).
- The branching representation requires approximating the generator by a second-order polynomial and assuming the approximated PIDE has a strong solution (Appendix H), and that the number of descendants before T is a.s. finite.
- Unit market-order volume; market maker alone controls best quotes; order flows on the two sides are independent Hawkes processes with no cross-excitation and no price impact (Section 1 model statement).

---

## 2. Pankaj Kumar (2021). "Deep Hawkes Process for High-Frequency Market Making." Copenhagen Business School, Denmark. arXiv:2109.15110v1 [cs.CE], 30 Sep 2021. Venue not stated.

### Model

- Point-process background (Section 2.3): counting process N(t) = Σ_n I_{t_n ≤ t}, point process L(t) = Σ_n ℓ_n I_{t_n ≤ t} (Eq. 2.1). Conditional intensity λ(t|F) = lim_{h→0} E[(N(t+h) - N(t)) | H(t)]/h (Eq. 2.2). Hawkes: λ(t|F) = μ(t) + ∫_{-∞}^t φ(t-τ) dN(τ) (Eq. 2.3), ‖φ‖_1 = ∫_0^∞ φ < 1, exponential kernel φ(t) = α e^{-βt}. Multivariate (Eq. 2.4): λ_i(t|F) = μ_i + Σ_{j=1}^M ∫_0^t φ_{i,j}(t-τ) dN_j(τ). Marked (Eq. 2.5): λ_i(t,n|F) = μ_i + Σ_j ∫_0^t φ_{i,j}(t-τ) ψ_j(n) dN_j(τ × δ). Neural Hawkes (Mei and Eisner 2017), Eqs. 2.6–2.8: λ_k(t) = f_k(λ̃_k(t)), λ̃_k(t) = μ_k + Σ_{h: t_h < t} α_{k_h,k} exp(-β_{k_h,k}(t - t_h)), with μ_k < 0, α_{j,k} < 0 allowed for inertia and inhibition.
- Deep Hawkes Process (DHP), Section 4.3: events {t_n, κ_n, k_n}, k_n ∈ {1,...,K}. Intensity (Eq. 4.1): λ_k(t) = f_k(w_k^⊤ h(t)). Hidden state (Eq. 4.2): h(t) = o_n ⊙ φ(c(t)) for t ∈ (t_{n-1}, t_n]. Discrete update at each event (Eq. 4.3): i_{n+1} = σ(W_{xi} x_n + W_{hi} h(t_n) + W_{ci} c(t_n) + b_i); f_{n+1} = σ(W_{xf} x_n + W_{hf} h(t_n) + W_{cf} c(t_n) + b_f); c̃_{n+1} = φ(W_{xc} x_n + W_{hc} h(t_n) + b_c); c_{n+1} = f_{n+1} ⊙ c(t_n) + i_{n+1} ⊙ c̃_{n+1}; c̄_{n+1} = f̄_{n+1} ⊙ c̄(t_n) + ī_{n+1} ⊙ c̃_{n+1}; o_{n+1} = σ(W_{xo} x_n + W_{ho} h(t_n) + W_{co} c(t_n) + b_o); s̄_{n+1} = f(W_{xd} x_n + W_{hd} h(t_n) + W_{cd} c(t_n) + b_d) (reconstructed from a garbled block). x_n is a one-hot encoding of event type k_n; σ sigmoid, φ tanh; f(x) = s log(1 + exp(x/s)), s > 0, a scaled softplus; s̄ is the decay parameter. Memory cell between events (Eq. 4.4): c(t) = c̄_{n+1} + (c_{n+1} - c̄_{n+1}) (t - t_n)^{-s̄_{n+1}} for t ∈ (t_n, t_{n+1}] — "power-law" decay from c_{n+1} to c̄_{n+1} (reconstructed; the exponent symbol is garbled, printed as p̄_{n+1} in Eq. 4.4 and s̄ in Eq. 4.3). Stacked layers: h^b_t = σ(W_{h^{b-1}h^b} h^{b-1}_t + W_{h^b h^b} h^b_{t-1} + b_h), b = 1..N.
- Architecture (Section 4.2, Figure 3): DLSTM-SDAE, stacked denoising autoencoders (input x_t corrupted to x̃_t ~ S_D(x̃_t | x_t), encoder h = f_θ(x̃_t) = (W x̃_t + b), decoder z = g_{θ'}, squared loss L_2(x,z) = ‖x - z‖^2) feeding a stack of LSTMs.
- Feedback-loop regularisation (Eq. 4.5): L = min_{W_{xB}} L + λ_1 Σ_{B∈S} ‖W_{xB}‖_1 + λ_2 Σ_{B∈S} Σ_{b=1}^B ‖(W_{xB,b})^⊤‖_{2,1}, W_{xB} ∈ R^{N_N × KJ}, ‖W‖_{2,1} = Σ_i sqrt(Σ_j w_{i,j}^2); neurons partitioned into B blocks; optimised with Adam.
- Likelihood (Eq. 4.6): L = Σ_{n: t_n ≤ T} log λ_{k_n}(t_n) - ∫_0^T λ(t) dt, maximised with Adam and Monte Carlo (integral); thinning algorithm for sampling.
- Prediction (Section 5.2.1, Eqs. 5.1–5.2): λ(t)dt = P{(t_n, κ_n, k_n) | H_n, (t_n - t_{n-1})}; f_n(t) = λ(t) exp(-∫_{t_{n-1}}^t λ(τ)dτ); t̂_n = ∫_{t_{n-1}}^∞ t f_n(t) dt; k̂_n = argmax_k ∫_{t_{n-1}}^∞ (λ_k(t)/λ(t)) f_n(t) dt.
- Event types included: limit buy/sell, market buy/sell, partial/full cancellation; single security with mid price p_t.
- DHMM quoting (Eq. 5.3): p^{a,b}_t = p_t + Σ_{i=1}^δ i · J^{i,u}_t - Σ_{i=1}^δ i · J^{i,d}_t, where J^{i,u}, J^{i,d} are counts of upward/downward jumps of i ticks in [0,t], i = 1..δ, with intensities (Eq. 5.4) λ_{k,i}(t) = f_{k,i}(w_{k,i}^⊤ h(t)), k = u, d. Hence the market maker's quotes are a function of the DHP hidden state; the quotes do not feed back into the intensity formula.
- Order sizes: limit size (Eq. 5.5) ql^{a,b}_t = Γ(α,β) · (q_max/q_min) · (I_t ± Ī)/Ī (reconstructed; extraction stacks q_max over q_min), I_t inventory, Ī maximum inventory, q-Gamma Γ(α,β;q) = (1/Z)(q/α)^β [1 - (1-q) q/α]^{1/(1-q)}, Z = ∫_0^∞ (q/α)^β [1 - (1-q) q/α]^{1/(1-q)} dq. Cancellation size (Eq. 5.6) qc^{a,b}_t = P_c(q;Q) · (q_max/q_min) · (I_t ± Ī)/Ī (reconstructed), truncated geometric P_c(q;Q) = p^0_c (1-p^0_c)^{q-1} / (1 - (1-p^0_c)^Q) 1_{q≤Q}. Market size (Eq. 5.7) qm^{a,b}_t = P_m(q;Q) · (q_max/q_min) · (I_t ± Ī)/Ī (reconstructed), P_m(q;Q) = θ_0 p^0_m(1-p^0_m)^{q-1}/(1-(1-p^0_m)^Q) 1_{q≤Q} + Σ_{k=1}^{⌊(Q-1)/5⌋} θ_k 1_{q=5k+1} + θ_∞ 1_{q=Q, Q≠5n+1} (Lu and Abergel 2018); {p^0_c, p^0_m, θ_0, θ_k, θ_∞} by maximum likelihood. Market orders clear unexecuted inventory at end of trading.
- Reward (Section 5.3), instantaneous per step: PnL_{t;j} = q^a_{t;j}(p^a_{t;j} - p̄_t) + q^b_{t;j}(p̄_t - p^b_{t;j}) (Eq. 5.19); IC_{t;j} = I_{t;j}(p̄_t - p̄_{t-1}) (Eq. 5.20); TC_{t;j} = k (q^e_{t;j})^2, 0 < k < 1 (Eq. 5.21); R_{t;j} = PnL_{t;j} + IC_{t;j} - TC_{t;j} (Eq. 5.22).
- Other agents: PMM (Das 2005 Glosten–Milgrom learning market maker), Eq. 5.8 bid/ask from probability density over fundamental f_t with informed fraction ξ, uninformed buy/sell probability ζ, noisy-informed noise N_s(0, σ_n^2); PMM order/cancel size (Eq. 5.9) q^{a,b}_{t;o,c} = η_{o,c}(p̄_t - p̄_{t-1}) + N_s(0, σ^2_{o,c}). Fundamental traders: f_t = f_{t-1}(1+δ_f)(1+x_t), x_t ~ N(0,σ_x^2) (5.10); p_t = p̄_{t-1}(1+δ_f)(1+z_t) (5.11); q_{t;f} = η_f(f_t - p̄_{t-1}) + N_s(0,σ_f^2) (5.12); buy if q ≥ 0 (5.13). Chartists (Leal et al. 2016): p_t = p̄_{t-1}(1+δ_c)(1+z_t) (5.14); q_{t;c} = η_c(p̄_{t-1} - p̄_{t-2}) + N_s(0,σ_c^2) (5.15). Noise traders (Wah et al. 2017): f_t = max(0, η_n f̄ + η_n(1 - f_{t-1}) + y_t) (5.17), private value p_v = max(0, d_f), d_f ~ N(f_t, σ_v^2) (5.18), buy/sell with probability 1/2. Initial capital p(c_a) ∝ c_a^{-α_a}, α_a between 2 and 3 (Section 5.4).
- Simulator (Section 5.1): multi-asset, event-driven, agents connect through a kernel, FIX protocol messaging, price-time priority matching engines; execution reports per trading period.

### Main results

- Predictive performance (Section 7.1): at nanosecond resolution (Figure 5) "neither model is invariably better at predicting events or, in particular, time." At millisecond resolution (Figure 6) DHP's performance "has drastically increased" and time prediction is consistently better than NHP. Metrics: RMSE for time, error rate (ER) for event type; error bars = std over 10 experiments with different train-val-test samples.
- Trading performance (Section 7.2, Table 3, daily normalised PnL in units of 10^5 and mean absolute position in units): DHMM NPnL mean 2.1, std ±18.26, MAP mean 17, std ±20; NHMM NPnL 1.1 ± 4.09, MAP 4 ± 6; PMM NPnL -1.6 ± 79.55, MAP 41 ± 74. NPnL = total reward divided by weighted average market spread, computed every hour. Figure 7: training (900 episode-days), test (240 days), and a random day (10:00–15:00) curves; PMM profits early then "falls dramatically"; DHMM converges faster than NHMM.
- Cancellation effect (Section 7.3): removing the cancellation mechanism increases queue size and widens spreads, reducing profit (Figure 8). Order value V_t = E[(p^a - p_t) I_FILL - (p_τ - p_t) I_FILL | F_t] = FP_t (LSP_t - ASC_t) (Eq. 7.1, Moallemi and Yuan 2017) with FP_t = P(FILL|F_t), LSP_t = p^a - p_t, ASC_t = E[(p_τ - p_t) | F_t, FILL]. Table 4 (21-day averages): Simulated NC: TAR 2.53 /min, ATS 3467 shares, TSS 7664 shares, CAR 92.72 /min, ACS 5061 shares, PJR 1.26 /min, AJS 0.32 ticks, MI 10.91, AQS 16416 shares; Simulated AV (row 2): 2.04, 4037, 6901, 82.21, 4022, 1.01, 0.46, 8.76, 23554; Simulated WC: 5.26, 6329, 8083, 43.71, 1107, 3.75, 2.06, 11.92, 40191; Simulated AV (row 4): 4.07, 5463, 9147, 40.31, 1560, 3.01, 2.06, 13.02, 46815. (The table labels NC = "no cancellation mechanisms" and WC = "without cancellation mechanisms" in the text; the figure caption defines WC as agents able to cancel and NC as no cancellations.) Order value flattens when queue length is extremely large (Figure 8f).
- Sensitivity (Table 5, 3 LSTM layers fixed, DAE layers varied): hidden units (64, 128, 256, 512, 1024) → RMSE layer1 (4.6, 4.4, 4.1, 4.1, 4.0), layer2 (3.5, 3.0, 3.0, 2.5, 2.5), layer3 (2.0, 2.0, 2.0, 1.5, 1.5); ER layer1 (55.7, 55.7, 55.7, 50.4, 54.0), layer2 (47.2, 44.4, 44.1, 44.1, 44.1), layer3 (37.5, 37.0, 35.0, 35.0, 34.0). Gaussian noise (0.10, 0.20, 0.30, 0.40, 0.50) → RMSE layer1 (7.2, 5.9, 4.3, 5.4, 6.5), layer2 (4.1, 3.9, 3.0, 4.0, 4.6), layer3 (2.2, 2.2, 2.0, 2.1, 2.1); ER layer1 (60.2, 55.9, 50.1, 60.0, 63.5), layer2 (55.6, 52.2, 49.1, 55.3, 67.5), layer3 (37.2, 37.9, 37.3, 37.1, 37.2).
- Validation (Section 7.5, Figure 9, Δt = 1 minute): heavy-tailed return PDF; CDF tails follow a power law F_Δt ~ |r|^{-α} with fitted α = 2.8 (stated range 2 < α < 5); autocorrelation of returns decays to zero within a few lags.

### Numerical parameters (Table 2 unless noted)

- T_total 1300 days; T_train 1000 days; T_test 300 days; total traders ≈ 10^4; market makers 3; fundamental traders 3000; chartists 6000; noise traders 4000; initial capital c_a ~ p(2.3) × 10^4; min inventory ~ -p(2.3) × 10^5; max inventory ~ p(2.3) × 10^5; scale factor s_n = 1; LSTM weights W_n ~ N(0, 0.01); DHMM limit-order Γ(α,β) = Γ(0.07, 1.52); DHMM cancellation P_c(q;Q) parameter 0.60; ξ = 0.33; ζ = 0.33; η_{o,c} = 0.04; η_f = 0.04; η_c = 0.04; η_u = 0.04; transaction-cost penalty k = 0.06; layers (DAE/LSTM) 3/3; hidden units per layer N_H = 1024; pretraining learning rate α_LPT = 0.05; fine-tuning learning rate α_LFT = 0.10; pretraining epochs 100; additive isotropic Gaussian noise η_noise ~ N(0, 0.50).
- Training protocol (Section 6.4): trading day 9:30–16:00; 1000 training days; 200 days used for random-search hyperparameter tuning; DHP and NHP agents trained "for 100 trading days five times"; tested against the benchmark for 300 days; SDAE pre-trained greedily layer-wise then fine-tuned with SGD/Adam; early stopping on validation log-likelihood. NHP benchmark: single-layer LSTM, hidden size from (64, 128, 256, 512, 1024).
- Table 1 (one security, event tokens train/val/test and stream length min/mean/max): nanosecond ≈ 9210480 / 921000 / 2302620, stream length 26752 / 85874 / 116217; millisecond ≈ 432116 / 42252 / 108029, stream length 1167 / 3670 / 5216.
- Context figures quoted in the paper: algorithmic trading 85% of equity volume (Mukerji et al. 2019); Menkveld's HFT market maker with latency upper bound 1 millisecond participating in 14.4% of trades; limit orders modified or cancelled once every 50 milliseconds (Dahlström et al. 2018); cancellations ≈ 40% of submitted limit orders at Nasdaq Nordic.

### Data and benchmarks

- Data (Section 6.1): public Nasdaq TotalView-ITCH 5.0 sample feed (ftp://emi.nasdaq.com/ITCH/Nasdaq_ITCH/), order book reconstructed (Huang and Polak 2011, LOBSTER); nanosecond timestamps; 100 most liquid securities over eight days, "approximately a billion transaction records"; event types limit buy/sell, market buy/sell, partial/full cancellation. Figure 1: AAPL book at 11:21 on March 29, 2018. Also resampled at millisecond resolution.
- Benchmarks: PMM (Das 2005 probabilistic-estimate market maker, continuous-time adaptation) and NHMM (market maker using the Neural Hawkes Process of Mei and Eisner 2017 with their architecture and training).

### Requirements on a trading system

- Observables: the full event stream of order-book events (type, time, price, volume) at millisecond resolution; inventory I_t; mid price.
- Recomputation: DHP hidden state updated at every order-book event; quotes p^{a,b}_t given by the predicted tick-jump counts (Eq. 5.3) at each time step; sizes drawn from q-Gamma / truncated-geometric laws scaled by inventory.
- Parameters: DLSTM-SDAE weights by MLE (Eq. 4.6) with Adam, pre-training plus fine-tuning; size-distribution parameters by MLE (Lu and Abergel 2018); Γ(0.07, 1.52), P_c parameter 0.60.
- Compute per decision: forward pass of a 3-layer SDAE plus 3-layer LSTM with 1024 hidden units per layer, and Monte Carlo integration of f_n(t) for t̂_n and k̂_n.
- Queue/latency: price-time priority in the simulator; the strategy cancels and reposts; queue position is measured in Section 7.3 by reconstructing the simulated book; no explicit latency modelled.

### Limitations stated by the author

- At nanosecond resolution neither DHP nor NHP predicts well; "event dynamics at nanosecond timestamps need much more sophisticated models" (Section 7.1, Conclusion).
- "Our modelling approach is still far from inferring causality" (Section 8); "It is difficult to infer causal relationships between cancellations and market microstructure variables based on artificially created scenarios" (Section 7.3).
- Acknowledged differences between real and simulated data (Section 6.4).
- Only a subset of order-book event types included for tractability (Section 5.2.1).
- Future work listed: better preprocessing for nanosecond data; intensity-free Hawkes learning; embedding DHP in RL; deep RL with asynchronous marked Hawkes actions/rewards; extracting agent parameters from order-book data rather than seeds or literature (Section 8).

---

## 3. Fernando Acero (J.P. Morgan QTR AI Research), Philipp Plank (Imperial College London), Yufei Zhang (Imperial College London) (2026). "Reinforcement Learning with Hawkes-Structured Networks for Market Making." arXiv:2610.16524v1 [cs.LG], 12 Oct 2026. Venue not stated (all authors contributed equally).

### Model (Section 3.1)

- Two independent Hawkes processes M^+ and M^- (bid and ask market orders), intensities λ^c_t = λ^c_0(t) + ∫_{[0,t)} g^c(t-s) dM^c_s, c ∈ {+,-}, λ^c_0: [0,∞) → [0, Λ^c] measurable baseline, g^c: (0,∞) → R_{≥0} with Bernstein representation (Eq. 1) g^c(t) = ∫_0^∞ e^{-βt} ϑ^c(dβ), g^c ∈ L^2([0,T]), ‖g^c‖_{L^1([0,T])} < 1 (holds for all completely monotone kernels). Example 1: mixture of exponentials g(t) = Σ_{j=1}^{p_0} α_j e^{-β_j t} has ϑ = Σ α_j δ_{β_j}; shifted power law g(t) = γ (t + τ_0)^{-(1+α)} has ϑ(dβ) = γ β^α e^{-βτ_0} dβ / Γ(1+α). Footnote: [25] reports α ≈ 0.15 for the S&P futures contract.
- Midprice: S_t = S_0 + σ W_t + ε^+ M^+_t - ε^- M^-_t (permanent impact ε^± per market order; set to 0 in experiments).
- Controls: predictable spreads (δ^-_t, δ^+_t) ∈ [δ_low, δ̄]^2, bid S_{t-} - δ^-_t, ask S_{t-} + δ^+_t. Conditional on an arrival on side c the order executes with probability p^c_t = p^c(δ^c_t), p^c: [δ_low, δ̄] → [0,1]. N^± = executed counts. Q_t = q_0 + N^-_t - N^+_t; X_t = x_0 + ∫_0^t (S_{s-} + δ^+_s) dN^+_s - ∫_0^t (S_{s-} - δ^-_s) dN^-_s.
- Policy class Π: measurable (Φ^+_j, Φ^-_j)_{j≥0}, Φ^c_j: [0,T]^j × {+,-}^j × Z → [δ_low, δ̄], δ^c_t = Φ^c_j((τ_k, c_k)_{k≤j}, Q_{τ_j}) for t ∈ (τ_j, τ_{j+1}], δ^c_t = Φ^c_0(q_0) on [0, τ_1].
- Objective (Eq. 2): J^g(π) = E[R^g_π], R^g_π := X_T + Q_T (S_T - κ Q_T) - γ ∫_0^T Q_t^2 dt, κ, γ > 0.

### Main results

- Kernel truncation (Eq. 3, Section 3.2.1): ĝ^{K_1,K_2,p}(t) := Σ_{j=1}^p ϑ(I_j) e^{-β_j t}, I_j = [K_1 + (j-1)(K_2-K_1)/p, K_1 + j(K_2-K_1)/p), β_j ∈ I_j. Proposition 1: ‖g - ĝ^{K_1,K_2,p}‖_{L^2([0,T])} ≤ ε_l(K_1) + ε_u(K_2) + T^{3/2}(K_2 - K_1) ϑ([K_1,K_2)) / (√3 p), with ε_l(K_1) = ‖∫_0^{K_1} e^{-βt} ϑ(dβ)‖_{L^2}, ε_u(K_2) = ‖∫_{K_2}^∞ e^{-βt} ϑ(dβ)‖_{L^2}.
- Theorem 1 (regret, Section 3.2.2, proof Section 6): with π̂ ∈ argmax_π J^ĝ(π) and Reg(π̂) := sup_{π∈Π} J^g(π) - J^g(π̂), if ‖ĝ^{±,K_1,K_2,p}‖_{L^1([0,T])} ≤ ρ* < 1, then Reg(π̂) ≤ C ( Σ_{c∈{+,-}} [ ε^c_l(K_1) + ε^c_u(K_2) + T^{3/2}(K_2-K_1) ϑ^c([K_1,K_2)) / (√3 p) ] )^{1/2}, C depending on model parameters and ρ* but not on K_1, K_2, p. Lemma 1 (Section 6): sup_π |J^g(π) - J^ĝ(π)| ≤ Ĉ ( Σ_c Ĥ^c ‖g^c - ĝ^c‖_{L^2([0,T])} )^{1/2}, Ĥ^c = Λ^c T / ((1 - ‖g^c‖_{L^1})(1 - ‖ĝ^c‖_{L^1})), Ĉ = 2 √2 ‖R̂*‖_{L^2} T^{1/4}, R̂* = |x_0| + (S* + δ̄) C_{M,M̂} + Q* S* + (κ + γT)(Q*)^2 (Eq. 6), S* = |S_0| + σ sup_t |W_t| + max(ε^+, ε^-) C_{M,M̂}, C_{M,M̂} = M^+_T + M^-_T + M̂^+_T + M̂^-_T, Q* = |q_0| + C_{M,M̂}. Proof couples true and approximate Hawkes processes on common Poisson random measures and bounds P[paths differ] by E[D^c_M(T)] ≤ Λ^c T ‖g^c - ĝ^c‖_{L^1} / ((1-‖g^c‖_{L^1})(1-‖ĝ^c‖_{L^1})).
- Policy design (Section 3.2.3, Eq. 4): features h^c_j(t) = α^c_j Σ_{i: τ_i ≤ t, c_i = c} e^{-β^c_j (t - τ_i)}, j = 1..p; the truncated problem is Markovian in (ĥ^c_j) with α̂^c_j = ϑ^c(I_j), β̂^c_j = β_j. Sum restricted in practice to the most recent L events.
- Hawkes-Structured Network (Section 4.1, Eq. 5): for C = 2m channels (m assets), learnable C × p filter h^{c,l}_j(t) = α^{c,l}_j Σ_{i: τ^l_i ≤ t, c_i = c} exp(-β^{c,l}_j (t - τ^l_i)), (α,β) ∈ (0,∞)^2 learnable (positivity via softplus with numerical floor), over the last L events in the buffer. Filter outputs concatenated with (S_t, q_t, T - t), fed to an MLP, sigmoid to the admissible spread range; Gaussian policy π_θ(dδ | x) = N(δ; μ_θ(x), e^{2σ_a} I_C) dδ with learnable log-std σ_a. Policy and value nets share the feature extractor. Trained end-to-end with PPO [38]. Advantages claimed (Section 4.2): C p-dimensional features with p ≪ L versus C L for frame stacking; initialisation of β to cover fast and slow timescales and α small so the initial branching ratio Σ α_j/β_j is below criticality; interpretability as a feedback map under a learned p-exponential kernel.
- Trading results (Section 5.2.1, Table 1): HSN highest mean cumulative reward on the five intensity-sensitive configurations with gains +5–32% over the best baseline (p < 0.01 to p < 0.001, Welch's t-test, 30 seeds); tied with MLP+frame-stack on the two single-asset exponential controls; Simple MLP underperforms HSN by 36–57% on the five columns; HSN beats every architecture other than frame-stack by 45–90% on the exponential controls.
- Intensity representation (Section 5.2.2, Table 2): HSN + OLS held-out intensity MSE < 10^-6 on both kernels, "6-7 orders of magnitude below baselines"; HSN direct estimate λ̂^c = λ^c_0 + Σ_j h^c_j gives 0.20 ± .01 (exp β = 1.5) and 0.53 ± .02 (3-mode mixture).
- Implicit kernel learning (Section 5.2.3, Figure 2): L^2 kernel error and intensity MSE both decrease with p; exp1 small already at p = 1; sumexp3 floors at p ≥ 6; frac015 plateaus over p ∈ {4,6,8} at a larger residual.

### Numerical parameters and results

- Environment (Section 5.1): σ = 0.1, S_0 = 100, ε^± = 0, q_0 = 0, γ = 0.10, κ = 0.001, inventory cap |Q| ≤ 5, buffer L = 32 event timestamps, T = 0.5 (single-asset exponential, multi-asset, fractional), T = 1.0 (regime switching); actions (δ^+, δ^-) ∈ [0.005, 0.30]^2; fill probability p^±(δ^±) = exp(-10 δ^±) (as in [15]).
- PPO: clipping ε = 0.2, GAE λ = 0.95, discount 0.99, entropy coefficient 0.003, value-loss coefficient 0.5, Adam learning rate 3×10^-4, 100 updates of 1024 rollout steps, minibatch 256, gradient clipping norm 0.5; greedy policy evaluated over 100 episodes with fixed seeds; mean ± SEM over 30 random seeds.
- HSN: p = 2 modes per channel; single-asset exponential initialisation (β_1, β_2) = (6.0, 0.4), (α_1, α_2) = (1.5, 0.1) (initial branching ratio 0.5, neither decay equal to a true mode); other configurations (β_1, β_2) = (5.0, 0.3), (α_1, α_2) = (0.2, 0.4). Common two-hidden-layer MLP head. Baselines (parameter-matched): MLP+frame-stack (last 8 events, features (Δt, side), head hidden 64, ≈ 2.8k params); MLP+EMA (eight fixed EMAs of event deltas with β_EMA ∈ {0.1, 0.3, 0.7, 1.0, 2.0, 3.0, 5.0, 8.0}, head hidden 96, ≈ 2.6k); GRU (embed R^2 → R^8, hidden 16, head 32, ≈ 2.4k); LSTM (same embed, hidden 14, head 32, ≈ 2.3k); Transformer (single layer, d_model = 16, 2 heads, log-time positional features, head 32, ≈ 2.6k); Simple MLP (scalar state only, head hidden 240 single-asset / 160 multi-asset, ≈ 2.6k).
- Environment configurations: (1) single-asset mixture-of-exponentials g(t) = Σ_{j=1}^2 α_j e^{-β_j t}, (β_1, β_2) = (5.0, 0.3), α_j = (n/2) β_j, ‖g‖_{L^1} = n ∈ {0.75, 0.90}, λ^+_0 = 1.0, λ^-_0 = 0.7; (2) multi-asset two assets A, B, four channels, g_ij(t) = α_ij ((1/2) e^{-5.0t} + (1/2) e^{-0.3t}), cross-coupling A+ ↔ B+ and A- ↔ B-, self branching n(1-cs)/2 = 0.12, cross n·cs/2 = 0.28, spectral radius ρ(M) = n/2 = 0.40 with n = 0.80, cs = 0.7, λ^{A,±}_0 = 1.5, λ^{B,±}_0 = 1.2, S^A_0 = 100, S^B_0 = 50, four spreads posted; (3) shifted power law g(t) = c (t + τ_0)^{-(1+ε)}, τ_0 = 1, c = n ε τ_0^ε, n = 0.7, ε ∈ {0.50, 0.15}; (4) regime switching: continuous-time Markov chain over two states with branching ratios (n_low, n_high) = (0.50, 0.85), symmetric switch rate sr ∈ {2.0, 4.0} per unit time, regime unobserved.
- Table 1 (mean cumulative reward ± SEM, 30 seeds); columns n=0.75, n=0.90, cs=0.7, ε=0.50, ε=0.15, sr=2, sr=4:
  HSN 0.0171±.0007, 0.0208±.0004, 0.0548±.0007, 0.0217±.0002, 0.0216±.0004, 0.0561±.0009, 0.0451±.0006;
  Simple MLP 0.0090±.0000, 0.0144±.0000, 0.0349±.0003, 0.0125±.0000, 0.0093±.0000, 0.0339±.0002, 0.0286±.0001;
  MLP+EMA 0.0110±.0001, 0.0177±.0001, 0.0349±.0003, 0.0163±.0003, 0.0127±.0003, 0.0389±.0003, 0.0342±.0003;
  MLP+frame-stack 0.0184±.0006, 0.0211±.0004, 0.0470±.0006, 0.0206±.0003, 0.0163±.0002, 0.0505±.0004, 0.0428±.0005;
  GRU 0.0094±.0001, 0.0155±.0002, 0.0450±.0010, 0.0168±.0002, 0.0148±.0001, 0.0443±.0005, 0.0338±.0004;
  LSTM 0.0098±.0001, 0.0162±.0003, 0.0357±.0006, 0.0135±.0001, 0.0102±.0001, 0.0375±.0005, 0.0348±.0005;
  Transformer 0.0109±.0002, 0.0166±.0002, 0.0359±.0004, 0.0141±.0001, 0.0105±.0001, 0.0412±.0005, 0.0354±.0005;
  HSN vs best baseline: tie, tie, +16.6%***, +5.3%**, +32.5%***, +11.1%***, +5.4%**.
- Table 2 (intensity MSE, 400-sample held-out, n = 0.95, 10 seeds); columns Exp. (β=1.5), Mix-of-exp. (3-mode): HSN direct 0.20±.01, 0.53±.02; HSN+OLS <10^-6, <10^-6; Simple MLP+OLS 0.72±.03, 1.09±.03; MLP+EMA+OLS 0.38±.01, 0.60±.02; MLP+frame-stack+OLS 0.26±.04, 0.43±.03; GRU+OLS 1.00±.35, 1.39±.45; LSTM+OLS 0.21±.06, 0.31±.06; Transformer+OLS 0.32±.02, 0.40±.03. Probe setup: 2,000 samples from random-action rollouts, 1,600/400 fit/held-out split, OLS from penultimate features to (λ^+, λ^-); kernels single exponential β = 1.5 and three-exponential β = (0.2, 1.0, 5.0), α_j = (n/3)β_j; HSN p = 3 initialised β = (1.0, 2.0, 5.0), α = (0.2, 0.4, 0.5); 100 PPO updates.
- Figure 2 sweep: p ∈ {1,2,3,4,6,8}, n = 0.85, T = 10, 20 seeds per cell; kernels exp1 (β = 1.0), sumexp3 (β = (0.2, 1.0, 5.0)), frac015 (ε = 0.15, τ_0 = 0.1); initial β_j log-spaced over [0.1, 10], α_j = (n/p)β_j; amplitudes refit by NNLS on frozen β_j; 2,000-sample held-out set.

### Data and benchmarks

- Simulated Hawkes environments only (no market data). Benchmarks: six parameter-matched neural feature extractors listed above, all trained with the same PPO head.

### Requirements on a trading system

- Observables: timestamps and sides of the last L = 32 market-order events (per asset), current midprice, inventory, time to horizon.
- Decisions at each event: a pair (or 2m-vector) of continuous spreads; features h^{c,l}_j updated recursively (exponential decay between events, jump α at each event), so per-decision cost is a C × p filter update plus a two-hidden-layer MLP forward pass (≈ 2–3k parameters).
- No kernel or fill-probability estimation is required; (α, β) are learned by RL. Fill is a Bernoulli thinning p(δ) = exp(-10δ) on each market order; no queue position, no latency, no cancellations; inventory capped at |Q| ≤ 5.

### Limitations stated by the authors

- Multi-asset HSN models cross-asset interactions only implicitly through the MLP trunk; a C × C × p cross-channel filter is left for future work (Section 7).
- Open question how task-oriented representation learning relates to statistical recovery of the Hawkes process (Section 7).
- A fractional kernel cannot be represented exactly by a finite sum of exponentials; errors plateau (Section 5.2.3).
- The regret analysis applies to policies on filtered features only "up to RL training error" (Section 4); PPO tunes α to reward, not intensity MSE, leaving a residual amplitude-scaling error (Section 5.2.2).
- Experiments use ε^± = 0 (no trade impact on midprice).

---

## 4. Hao Yang (North China Institute of Computer System Engineering, Beijing; corresponding author) and Zhenguo Xu (University of Science and Technology of China, Hefei) (2026). "Robust Market Making with Hawkes Order Flow and Price Impact via Adversarial Reinforcement Learning." arXiv:2609.22785v1 [cs.LG], 19 Sep 2026. Venue not stated.

### Model (Section 2)

- Discrete time, single asset, one-unit bid and ask orders each step. State: mid-price Z_n, inventory H_n, cash X_n, bilateral Hawkes intensities λ^±_n.
- Mid-price with trade impact (Eq. 1): Z_{n+1} = Z_n + b_n Δt + σ_n W_n + ξ_n (ΔN^-_n - ΔN^+_n), W_n Gaussian mean zero variance Δt, ξ_n ≥ 0 impact per unit net execution (ΔN^+ = bid fills, which push price down).
- Quote depths (Eq. 2): δ^±_n = ±(Z_n - p^±_n) ≥ 0, p^+ bid, p^- ask. Spread ψ_n = δ^+_n + δ^-_n; reservation price p_n = (p^+_n + p^-_n)/2 = Z_n + (δ^-_n - δ^+_n)/2 (Eq. 3).
- Hawkes intensities, discrete-time one-dimensional per side (Eq. 4): λ^±_{n+1} = λ^±_n + κ_{H,n}(A_n - λ^±_n) Δt + γ_{H,n} ΔN^±_n, A_n > 0 baseline liquidity, κ_{H,n} > 0 mean-reversion speed, γ_{H,n} ≥ 0 self-excitation jump. Only the maker's own fills ΔN^± excite the intensity.
- How quotes enter (Eq. 5): effective execution intensity Λ^±_n = λ^±_n e^{-k^±_n δ^±_n}, k^±_n > 0. Poisson/Avellaneda–Stoikov recovered with γ_H = 0, λ^± ≡ A.
- Inventory (Eq. 6): H_{n+1} = H_n + ΔN^+_n - ΔN^-_n. Cash (Eq. 7): X_{n+1} = X_n + p^-_n ΔN^-_n - p^+_n ΔN^+_n = X_n + δ^-_n ΔN^-_n + δ^+_n ΔN^+_n - Z_n ΔH_n. Mark-to-market (Eq. 8): Π(X,H,Z) = X + HZ.
- Game (Definition 1): N-stage zero-sum game; market maker chooses δ^±, adversary chooses (b, A, k, κ_H, γ_H, ξ); maker's stage payoff E[ΔΠ], adversary gets its negative. Original ARLMM [6] adversary chose (b, A, k) only (Table 1 comparison).
- RL reward (Eq. 13): r^{MM}_t = ΔΠ_t - ζ H_t^2 - 1_{t=T} η H_T^2, ζ = 10^-4, η = 10^-2; R^{MM} = Σ_t r^{MM}_t, R^{Adv} = -R^{MM}.
- Observation: o^{MM}_t = (H_t, t) only; history window K = 40 observations O^{MM}_t = (o_{t-K+1}, ..., o_t); internal state (price, cash, intensities) not exposed. "Ours": Ô^{MM}_t = LSTM(O^{MM}_t), one-layer LSTM with 32 hidden units. Action a^{MM}_t = (δ^b_t, δ^a_t) continuous.

### Main results

- Single-stage payoff (Eq. 9, derived Appendix A): f(δ^±; b, λ^±, k^±, ξ) = Λ^+(δ^+ + b - ξ) + Λ^-(δ^- - b - ξ) + bH, Λ^± = λ^± e^{-k^± δ^±}, using E[ΔN^±] = Λ^± Δt, E[(ΔN^±)^2] = Λ^± Δt + o(Δt), E[ΔN^+ ΔN^-] = o(Δt), giving E[ΔΠ] = [Λ^+(δ^+ + b - ξ) + Λ^-(δ^- - b - ξ) + bH] Δt + o(Δt).
- Lemma 1: f concave in δ^+ on [0, 2/k^+ - b + ξ] and in δ^- on [0, 2/k^- + b + ξ] (Eq. 10); second derivatives ∂^2 f/∂(δ^+)^2 = λ^+ e^{-k^+ δ^+}[(k^+)^2(δ^+ + b - ξ) - 2k^+], similarly for δ^-; Hessian diagonal (Appendix B).
- Theorem 1 (fixed (λ^±, k^±, ξ), b ∈ [b_low, b_high]): pure-strategy Nash equilibrium exists (Sion's minimax theorem, Appendix C); interior best response (Eq. 11) δ^+ = 1/k^+ - b + ξ, δ^- = 1/k^- + b + ξ; adversary's b ∈ argmin_b f(δ^+(b), δ^-(b); b, λ^±, k^±, ξ) (Eq. 12).
- Theorem 2: with (b, λ^+, λ^-, ξ) over a product of bounded closed intervals and k^± > 0 fixed, a mixed-strategy Nash equilibrium exists (Glicksberg's theorem, Appendix D).
- Training environments (Section 4): Fixed (b, A, k, κ_H, γ_H, ξ) = (0, 140, 1.5, 60, 0, 0); Random: b ∈ [-5, 5], A ∈ [105, 175], k ∈ [1.125, 1.875], κ_H ∈ [35, 60], γ_H ∈ [0, 40], ξ ∈ [0, 1], each from a truncated normal centred at the standard environment, sampled per episode; ARLMM: learned adversary over (b_n, A_n, k_n) in the Random ranges; Ours: learned adversary over (b, A, k, κ_H, γ_H, ξ) plus LSTM encoder. Both agents use PPO with GAE.
- Robustness protocol (Section 5.1): primary metric CVaR_10%, secondary CVaR_30% [12]; one-sided bootstrap test of terminal-inventory mean shift D_obs = Ê_Ours[Q_T] - Ê_Ref[Q_T] (Eq. 14), H_0: D ≤ 0, B = 20,000 resamples, α = 0.05; p ≥ 0.05 read as no evidence of stronger directional bias.
- Findings (Section 5.2): RQ1 terminal-wealth KDE in G19 shows right-tail expansion for all methods (Figure 1). RQ2: ARLMM beats Random on CVaR_10% in 9 of 19 environments and is worse in 10; failures cluster in Hawkes-dominated (G6, G11, G19), high drift plus execution pressure (G10, G14, G16), and liquidity-structure (G1, G4, G5) regimes. RQ3/RQ4: Ours > ARLMM on CVaR_10% in 19/19; Ours > Random in 18/19 (exception G3_drift_down). Pooled inventory tests: Ours vs Random D_obs = -1.29968, p = 0.504425; Ours vs ARLMM D_obs = -0.379579, p = 0.500925. RQ5 (Figure 2 heatmap): Ours > ARLMM at all 25 (γ_H, ξ) grid points; largest gains near (γ_H, ξ) = (20, 0) and (30, 0.25), smallest near (20, 1.0). RQ6: approximate Nash equilibrium is treated as complementary evidence, not the definition of robustness.

### Numerical parameters (Section 5)

- Actor and critic: MLPs with one hidden layer of 64 units; learning rate 3 × 10^-4; discount 0.999; T = 1, Δt = 0.005, 200 steps per trajectory; 50 trajectories per episode; one episode per training chunk with 10 optimisation epochs; total 800,000 environment steps; σ = 2; initial price 100; inventory bound 50; seeds 701, 30, 90, 45, 78 (results averaged over five seeds); 19 test environments.
- Table 3 (complete results; columns: regime (b, A, k, κ_H, γ_H, ξ), method, terminal wealth ± std, Sharpe, CVaR_10%, CVaR_30%, terminal inventory ± std):
  G1_std (0,140,1.5,60,0,0): Fixed 14.9841±6.9313, 2.161794, 3.888963, 7.313555, -1.2930±0.7847; Random 20.9421±7.1667, 2.922123, 9.369169, 12.935652, -1.4750±0.7402; ARLMM 19.7519±6.9503, 2.841865, 8.172405, 11.832854, -0.5350±0.7612; Ours 27.0037±7.5168, 3.592460, 14.633210, 18.339891, -0.1490±1.0526.
  G2_drift_up (5,140,1.5,60,0,0): Fixed 9.8071±6.8781, 1.425851, -1.625236, 1.927832, -1.2750±0.7576; Random 15.2982±7.7047, 1.985568, 2.642664, 6.452767, -1.4040±0.7108; ARLMM 17.5741±7.1273, 2.465752, 5.673189, 9.582654, -0.5630±0.7407; Ours 26.9541±7.0864, 3.803657, 15.202469, 18.782662, -0.1970±1.0841.
  G3_drift_down (-5,140,1.5,60,0,0): Fixed 20.0805±6.9358, 2.895208, 8.966669, 12.130101, -1.3250±0.7681; Random 27.2630±7.1865, 3.793657, 15.246671, 19.060111, -1.4420±0.7545; ARLMM 22.1679±6.9766, 3.177482, 10.720030, 14.282200, -0.5970±0.7754; Ours 27.8852±8.0087, 3.481877, 14.185857, 18.773974, -0.1500±1.0605.
  G4_sparse_flow (0,105,1.875,60,0,0): Fixed 9.2223±5.3318, 1.729677, 0.731933, 3.274471, -1.2630±0.7928; Random 12.8024±5.4242, 2.360233, 3.987363, 6.652077, -1.4050±0.7180; ARLMM 11.8479±4.8907, 2.422547, 3.935737, 6.310026, -0.4710±0.7468; Ours 16.2780±5.5888, 2.912632, 7.087150, 9.911203, -0.1480±1.0655.
  G5_dense_flow (0,175,1.125,60,0,0): Fixed 24.4508±9.8275, 2.487981, 7.949146, 13.346800, -1.3130±0.7769; Random 35.2973±10.5594, 3.342749, 17.957651, 23.316411, -1.5010±0.6989; ARLMM 33.6512±10.1959, 3.300456, 17.311388, 22.396070, -0.5570±0.7452; Ours 45.8813±10.9520, 4.189295, 27.287987, 33.430723, -0.1720±1.0861.
  G6_hawkes_only (0,140,1.5,60,20,0): Fixed 21.0198±8.2750, 2.540161, 7.424113, 11.704850, -1.3000±0.8029; Random 29.9129±8.7390, 3.422921, 15.247651, 20.187225, -1.4360±0.7553; ARLMM 28.3563±8.0409, 3.526515, 15.146983, 19.310301, -0.5350±0.7506; Ours 39.1673±8.9248, 4.388613, 24.492749, 29.137957, -0.1790±1.0564.
  G7_impact_only (0,140,1.5,60,0,0.6): Fixed 12.3512±6.0300, 2.048286, 2.625264, 5.564356, -1.3290±0.8083; Random 16.7798±6.5637, 2.556461, 6.189049, 9.347660, -1.4480±0.6912; ARLMM 16.9432±6.1102, 2.772912, 6.821393, 10.019288, -0.5750±0.7463; Ours 22.5952±6.4368, 3.510317, 12.322769, 15.407537, -0.1960±1.0755.
  G8_complex (2.5,120,1.75,50,30,0.8): Fixed 10.6606±6.1853, 1.723535, 0.472063, 3.633379, -1.3470±0.8020; Random 15.4678±6.2851, 2.461025, 4.627163, 8.328559, -1.5150±0.7539; ARLMM 17.1137±5.8470, 2.926891, 7.983051, 10.830788, -0.5460±0.7619; Ours 25.0330±6.0675, 4.125736, 14.720953, 18.126400, -0.1300±1.0799.
  G9_extreme_sparse_drift_up (5,105,1.875,60,0,0): Fixed 4.1723±5.3492, 0.779980, -4.617788, -1.853162, -1.2480±0.7792; Random 7.0685±5.5814, 1.266424, -1.812889, 0.884344, -1.4490±0.7127; ARLMM 9.8539±5.4042, 1.823360, 1.012248, 3.787512, -0.5210±0.7747; Ours 16.3462±5.6440, 2.896186, 7.112391, 10.020768, -0.1890±1.0772.
  G10_extreme_dense_drift_down (-5,175,1.125,60,0,0): Fixed 30.4900±10.0853, 3.023201, 13.615354, 18.966228, -1.3130±0.7574; Random 41.0553±10.3707, 3.958785, 24.016479, 29.380691, -1.4700±0.7278; ARLMM 35.3678±10.3866, 3.405146, 18.383902, 23.958171, -0.5380±0.7856; Ours 46.0199±11.3091, 4.069274, 27.316544, 33.317858, -0.1590±1.0153.
  G11_extreme_hawkes (0,140,1.5,45,40,0): Fixed 20.8308±8.0542, 2.586322, 7.878976, 11.922838, -1.3530±0.7868; Random 29.7507±8.6316, 3.446706, 15.392203, 19.971002, -1.4620±0.7288; ARLMM 28.5050±8.0734, 3.530709, 14.882185, 19.137334, -0.5190±0.7240; Ours 39.0256±8.4942, 4.594403, 24.291729, 29.212230, -0.1470±1.0614.
  G12_extreme_impact (0,140,1.5,60,0,1.0): Fixed 10.1906±5.5647, 1.831311, 1.155301, 3.926978, -1.2790±0.8135; Random 14.3660±5.8078, 2.473573, 4.879368, 7.810048, -1.4500±0.7043; ARLMM 14.5531±5.2695, 2.761755, 5.914822, 8.581371, -0.5160±0.7696; Ours 19.4694±5.8655, 3.319296, 10.026529, 12.941124, -0.1020±1.1004.
  G13_extreme_combo_up (5,105,1.875,45,40,1.0): Fixed 5.1131±5.6062, 0.912035, -4.944478, -1.406936, -1.3640±0.8137; Random 9.1712±5.9797, 1.533708, -1.415885, 2.336459, -1.4730±0.7055; ARLMM 13.1582±5.1424, 2.558757, 4.465327, 7.335191, -0.5480±0.7670; Ours 20.0622±5.4765, 3.663299, 10.718706, 13.809110, -0.1660±1.0806.
  G14_extreme_combo_down (-5,175,1.125,45,40,1.0): Fixed 28.3216±9.3183, 3.039340, 13.800967, 18.080015, -1.3040±0.7799; Random 37.6318±9.7456, 3.861408, 21.875180, 26.418199, -1.4600±0.7204; ARLMM 33.2700±8.9068, 3.735368, 18.624493, 23.485897, -0.5580±0.7370; Ours 42.5229±9.7747, 4.350317, 26.418352, 31.491854, -0.1570±1.0543.
  G15_ultra_sparse_up_combo (5,105,1.875,40,40,1.0): Fixed 4.9811±5.6090, 0.888051, -5.059921, -1.410661, -1.3420±0.8073; Random 8.8287±5.5000, 1.605210, -0.633932, 2.510387, -1.4600±0.6935; ARLMM 13.1582±5.2736, 2.495132, 4.640487, 7.239850, -0.5570±0.7755; Ours 20.1793±5.5118, 3.661076, 11.580225, 14.082871, -0.1340±1.0494.
  G16_ultra_dense_down_combo (-5,175,1.125,40,40,1.0): Fixed 28.1113±9.2696, 3.032623, 12.908292, 17.753067, -1.3700±0.8208; Random 36.7359±9.6207, 3.818437, 21.562117, 26.214431, -1.4480±0.7320; ARLMM 33.3068±9.5280, 3.495672, 18.037395, 22.645817, -0.5340±0.7742; Ours 41.4953±9.7668, 4.248624, 24.779776, 30.295868, -0.1010±1.0927.
  G17_ultra_sparse_mid_full_stress (0,105,1.875,40,40,1.0): Fixed 11.0098±5.1733, 2.128202, 2.516506, 5.302143, -1.3120±0.8242; Random 15.1550±5.6037, 2.704441, 5.835442, 8.847402, -1.4900±0.7283; ARLMM 15.4633±4.9423, 3.128797, 7.008117, 9.779481, -0.5350±0.7585; Ours 20.7177±5.2625, 3.936819, 12.065109, 14.796100, -0.1890±1.0317.
  G18_ultra_dense_up_hawkes_only (5,175,1.125,40,40,0.0): Fixed 22.7404±10.8924, 2.087740, 5.022351, 10.469081, -1.3380±0.8237; Random 33.7389±11.6118, 2.905577, 13.687681, 20.467093, -1.4730±0.7126; ARLMM 36.0455±10.9279, 3.298473, 18.194456, 23.608191, -0.5490±0.7551; Ours 51.8173±12.0118, 4.313877, 31.800296, 38.182402, -0.1380±1.0441.
  G19_ultra_sparse_down_hawkes_only (-5,105,1.875,40,40,0.0): Fixed 21.8007±6.7038, 3.251980, 10.691281, 14.192523, -1.3260±0.7965; Random 29.8426±7.3310, 4.070738, 18.130170, 21.546057, -1.5080±0.7228; ARLMM 24.7564±6.9500, 3.562071, 13.496312, 16.927063, -0.5460±0.7697; Ours 31.6350±7.5567, 4.186356, 19.220036, 23.042527, -0.1490±1.0918.
- Branching-ratio note: the discrete recursion (Eq. 4) has no L^1 kernel norm stated; the stated Hawkes parameter ranges are κ_H ∈ [35, 60] and γ_H ∈ [0, 40] with Δt = 0.005.

### Data and benchmarks

- Simulated environment only (extended ARLMM / Avellaneda–Stoikov-style model; cites mbt-gym [10] as a model-based testbed but does not state using it). Benchmarks: Fixed, Random, ARLMM [6] (Spooner and Savani 2020) with the same PPO configuration; Ours differs by the enlarged adversary space and the LSTM encoder.

### Requirements on a trading system

- Observables exposed to the policy: only inventory H_t and time t, over a 40-step window; no price, intensity or book information is used by the policy.
- Decision each Δt = 0.005 (200 per episode of T = 1): forward pass of a one-layer 32-unit LSTM plus one-hidden-layer (64-unit) MLP actor, outputting continuous (δ^b, δ^a).
- Execution model: one-unit orders, fill intensity λ^± e^{-k δ}, no queue position, no latency; fills feed back into λ^± (Eq. 4) and into Z (Eq. 1); inventory bound 50.
- Parameters: none estimated from data; the adversary samples (b, A, k, κ_H, γ_H, ξ) within fixed ranges.

### Limitations stated by the authors

- The true Nash gap in a multi-stage continuous-action game is difficult to compute; empirical best-response analysis is only an approximate diagnostic, and low exploitability within the training game does not guarantee left-tail performance in unseen markets (RQ6).
- Enlarging the adversary's parameter space increases non-stationarity and can concentrate training on a few adverse regimes (Sections 1, 5.2).
- The incremental LSTM benefit shrinks at very high impact ξ = 1 (RQ5).
- Ours loses to Random in G3_drift_down (no Hawkes clustering, no impact) (RQ4).
- Future work: oligopolistic competition among multiple market makers; data-driven LOB environments and multi-asset market making; convergence guarantees for multi-stage adversarial games (Section 6).
# RL market-making fact notes, part 5 (seven papers)

Source files: /Users/vm/book/sources/papers/lit/{arxiv_1804.04216, gasperov_2021_survey, arxiv_2207.09951, arxiv_2502.17417, arxiv_2608.18195, arxiv_2509.12456, arxiv_2305.15821}.txt. All numbers are quoted as printed in the text extraction. "(reconstructed)" marks formulas rebuilt from garbled extraction.

---

## 1. Thomas Spooner, John Fearnley, Rahul Savani, Andreas Koukorinis (2018). "Market Making via Reinforcement Learning." Proc. of the 17th International Conference on Autonomous Agents and Multiagent Systems (AAMAS 2018), Stockholm, 10–15 July 2018. arXiv:1804.04216v1 [cs.AI], 11 Apr 2018.

Affiliations: University of Liverpool (Spooner, Fearnley, Savani); Stratagem Technologies Ltd and UCL (Koukorinis). Code: https://github.com/tspooner/rl_markets.

### Environment
- Simulator built by "direct reconstruction of the limit order book from historical data". Data: 10 securities from 4 sectors (the introduction says "a basket of 10 equities across 5 venues and a mixture of sectors"), 8 months of data (January–August 2010), comprising order-book depth (volume at each level) and the actual transactions. Time increments "on the order of milliseconds". Simulator tracks the top 5 price levels and lets the agent place orders within those levels.
- Tickers (from Tables 4–7): CRDI.MI, GASI.MI, GSK.L, HSBA.L, ING.AS, LGEN.L, LSE.L, NOK1V.HE, SAN.MC, VOD.L. PnL in figures for HSBA.L is in GBp.
- Impact: "since the market is reconstructed from historical data, simulated orders placed by an agent cannot impact the market." Justification: agent order sizes small relative to total traded volume so impact "would be negligible".
- Fill/queue rule: data are aggregate per level. Executions are identified from transaction data. Cancellations cannot be located in the queue, so the simulator "assume[s] that cancellations are distributed uniformly throughout the queue", i.e. probability that a cancelled order is ahead of the agent's order is proportional to volume ahead vs. volume behind.
- Time step: event-driven. The agent "acts on events as they occur in the LOB"; an event is "anything that constitutes an observable change in the state of the environment"; "the agent's actions are not spaced regularly in time." Episode = one trading day.
- Fees: none modelled (listed as future work).

### Agent
- Action space (Table 1): 10 discrete actions. IDs 0–8 are (θ^a, θ^b) pairs: (1,1), (2,2), (3,3), (4,4), (5,5), (1,3), (3,1), (2,5), (5,2). Action 9: market order with Size_m = −Inv(t_i) (in text: Size_m(t_i) = −α·Inv(t_i), α ∈ (0,1], restricted to a non-zero integer multiple of the minimum lot size). Quote prices: p^{a,b}(t_i) = Ref(t_i) + Dist^{a,b}(t_i) (Eq. 1), Dist^{a,b}(t_i) = θ^{a,b}(t_i)·Spread(t_i) (Eq. 2), Ref = mid-price, Spread(t_i) = moving average of market half-spread s(t_i)/2, a multiple of tick size. Limit orders have fixed non-zero integer volume; order size ω = 1000 (Table 2). One buy and one sell order at all times; when inventory limits are hit, only inventory-reducing orders allowed. Inventory limits −10000 / +10000 (Table 2).
- State features. Agent-state: inventory Inv(t_i); active quoting distances normalised by Spread(t_i) (the effective θ^a, θ^b after stepping). Market-state: (1) market bid-ask spread s, (2) mid-price move Δm, (3) book/queue imbalance, (4) signed volume, (5) volatility, (6) relative strength index. Three representations: agent-state (tile coding), full-state (agent + market, tile coding), LCTC = linear combination of tile codings: v̂(x) = Σ_{i=0}^{N−1} λ_i v̂_i(x) = Σ_i λ_i Σ_j b_ij(x) w_ij (Eq. 7), Σλ_i = 1; three independent tile codings over agent-, market-, full-state, each updated with the same TD error; weights λ = (0.6, 0.1, 0.3) for [agent, market, full].
- Reward. ψ^a(t_i) = Matched^a(t_i)·[p^a(t_i) − m(t_i)], ψ^b(t_i) = Matched^b(t_i)·[m(t_i) − p^b(t_i)]; incremental PnL Ψ(t_i) = ψ^a(t_i) + ψ^b(t_i) + Inv(t_i)Δm(t_i) (Eq. 3), Ψ(t_0) = 0. Three rewards: PnL r_i = Ψ(t_i) (Eq. 4); symmetrically dampened r_i = Ψ(t_i) − η·Inv(t_i)Δm(t_i) (Eq. 5); asymmetrically dampened r_i = Ψ(t_i) − max[0, η·Inv(t_i)Δm(t_i)] (Eq. 6). η = 0.6 used in Table 5; Fig. 2 sweeps η over 0.0, 0.01, …, 0.1, 0.2, …, 1.0.
- Algorithms: Q-learning, SARSA, R-learning, Double Q-learning, Expected SARSA, On-policy R-learning, Double R-learning; all with eligibility traces unless stated (Q(λ), SARSA(λ)). One-step QL/SARSA without traces "were unable to obtain useful results".
- Hyperparameters (Table 2): training episodes 1000 days; training sample size ∼120 days; testing sample size 40 days; memory size 10^7; number of tilings M = 32; LCTC weights (0.6, 0.1, 0.3); learning rate α = 0.001; R-learning step size β = 0.005; discount γ = 0.97; trace λ = 0.96; exploration ε = 0.7; ε floor 0.0001; ε_T = 1000; order size ω = 1000; min/max inventory ∓10000. Parameters chosen by "good practices" plus a genetic algorithm applied to state-variable selection, lookback parameters and LCTC weights. Separate validation sets for hyperparameters; test data chronologically after training data.
- Metrics: normalised daily PnL (ND-PnL) = total daily profit / average market spread ("the number of market spreads that would need to be captured to obtain that profit"), reported in units of 10^4; mean absolute position (MAP) in units. Uncertainties: std dev for ND-PnL, mean absolute deviation for MAP.

### Results
- Table 3 (HSBA.L, out-of-sample, benchmarks with inventory clearing): Fixed θ=1: ND-PnL −20.95 ± 17.52, MAP 3646 ± 2195; θ=2: 2.97 ± 13.12, 3373 ± 2181; θ=3: 0.42 ± 9.62, 2674 ± 1862; θ=4: 1.85 ± 10.80, 2580 ± 1820; θ=5: 2.80 ± 10.30, 2678 ± 1981; Random (over Table 1): −10.82 ± 5.63, 135 ± 234. Fixed strategies with θ > 1 "just profitable on average" with high volatility.
- Table 4 (basic agent: agent-state, non-dampened PnL, ND-PnL ×10^4; QL | SARSA): CRDI.MI 8.14 ± 21.75 | 4.25 ± 42.76; GASI.MI −4.06 ± 48.36 | 9.05 ± 37.81; GSK.L 4.00 ± 89.44 | 13.45 ± 29.91; HSBA.L −12.65 ± 124.26 | −12.45 ± 155.31; ING.AS −67.40 ± 261.91 | −11.01 ± 343.28; LGEN.L 5.13 ± 36.38 | 2.53 ± 37.24; LSE.L 4.40 ± 16.39 | 5.94 ± 18.55; NOK1V.HE −7.65 ± 34.70 | −10.08 ± 52.10; SAN.MC −4.98 ± 144.47 | 39.59 ± 255.68; VOD.L 15.70 ± 43.55 | 6.65 ± 37.26.
- Table 5 (extensions to basic agent, SARSA(λ) base; ND-PnL ×10^4; columns CRDI.MI, GASI.MI, GSK.L, HSBA.L, ING.AS, LGEN.L, LSE.L, NOK1V.HE, SAN.MC, VOD.L):
  - Double Q-learning: −5.04 ± 83.90, 5.46 ± 59.03, 6.22 ± 59.17, 5.59 ± 159.38, 58.75 ± 394.15, 2.26 ± 66.53, 16.49 ± 43.10, −2.68 ± 19.35, 5.65 ± 259.06, 7.50 ± 42.50.
  - Expected SARSA: 0.09 ± 0.58, 3.79 ± 35.64, −9.96 ± 102.85, 25.20 ± 209.33, 6.07 ± 432.89, 2.92 ± 37.01, 6.79 ± 27.46, −3.26 ± 25.60, 32.28 ± 272.88, 15.18 ± 84.86.
  - R-learning: 5.48 ± 25.73, −3.57 ± 54.79, 12.45 ± 33.95, −22.97 ± 211.88, −244.20 ± 306.05, −3.59 ± 137.44, 8.31 ± 23.50, −0.51 ± 3.22, 8.31 ± 273.47, 32.94 ± 109.84.
  - Double R-learning: 19.79 ± 85.46, −1.17 ± 29.49, 21.07 ± 112.17, −14.80 ± 108.74, 5.33 ± 209.34, −1.40 ± 55.59, 6.06 ± 25.19, 2.70 ± 15.40, 32.21 ± 238.29, 25.28 ± 92.46.
  - On-policy R-learning: 0.00 ± 0.00, 4.59 ± 17.27, 14.18 ± 32.30, 9.56 ± 30.40, 18.91 ± 84.43, −1.14 ± 40.68, 5.46 ± 12.54, 0.18 ± 5.52, 25.14 ± 143.25, 16.30 ± 32.69.
  - Symm. Damp. (η = 0.6): 12.41 ± 143.46, 9.07 ± 68.39, 30.04 ± 135.89, −11.80 ± 214.15, 90.05 ± 446.09, 5.54 ± 119.86, 8.62 ± 27.23, −4.40 ± 84.93, 27.38 ± 155.93, 8.87 ± 93.14.
  - Asymm. Damp. (η = 0.6): 0.08 ± 2.21, −0.10 ± 1.04, 9.59 ± 10.72, 13.88 ± 10.60, −6.74 ± 68.80, 4.08 ± 7.73, 1.23 ± 1.80, 0.52 ± 3.29, 5.79 ± 13.24, 9.63 ± 6.94.
  - Full-state: −31.29 ± 27.97, −35.83 ± 13.96, −31.29 ± 27.97, −84.78 ± 31.71, −189.81 ± 68.31, −14.39 ± 9.38, −6.76 ± 11.52, −9.30 ± 23.17, −144.70 ± 104.64, −21.76 ± 17.71.
  - LCTC-state: −5.32 ± 52.34, 5.92 ± 40.65, 5.45 ± 40.79, −0.79 ± 68.59, 9.00 ± 159.91, 6.73 ± 22.88, 3.04 ± 5.83, −2.72 ± 19.23, 52.55 ± 81.70, 7.02 ± 48.80.
  - Text: off-policy variants tended to perform worse than on-policy counterparts; none as consistent as SARSA. Fig. 2: from η ∼ 0.05 exposure falls; around η ∼ 0.1 policies change from "large, biased inventories towards small and neutral positions", PnL variance falls. Fig. 3: training reward std diverges for η = 0.0 and decreases for η ≥ 0.1. Full-state agent "regularly seen to degrade and even diverge (both in episodic reward and TD-error)"; Fig. 4 training curves on HSBA.L for Basic, Asymmetric dampening, Full-state, Consolidated.
- Table 6 (out-of-sample; MMMW benchmark [Abernethy & Kale] ND-PnL, MAP | Fixed θ=5 ND-PnL, MAP | Consolidated agent ND-PnL, MAP):
  - CRDI.MI: −1.44 ± 22.78, 7814 ± 1012 | −0.14 ± 1.63, 205 ± 351 | 0.15 ± 0.59, 1 ± 2
  - GASI.MI: −1.86 ± 9.22, 5743 ± 1333 | 0.01 ± 1.36, 352 ± 523 | 0.00 ± 1.01, 33 ± 65
  - GSK.L: −3.36 ± 13.75, 8181 ± 1041 | 0.95 ± 2.86, 1342 ± 1210 | 7.32 ± 7.23, 57 ± 105
  - HSBA.L: 1.66 ± 22.48, 7330 ± 1059 | 2.80 ± 10.30, 2678 ± 1981 | 15.43 ± 13.01, 104 ± 179
  - ING.AS: −6.53 ± 41.85, 7997 ± 1265 | 3.44 ± 23.24, 2508 ± 1915 | −3.21 ± 29.05, 10 ± 20
  - LGEN.L: −0.03 ± 11.42, 5386 ± 1297 | 0.84 ± 2.45, 986 ± 949 | 4.52 ± 8.29, 229 ± 361
  - LSE.L: −2.54 ± 4.50, 4684 ± 1507 | 0.20 ± 0.63, 382 ± 553 | 1.83 ± 3.32, 72 ± 139
  - NOK1V.HE: −0.97 ± 8.20, 5991 ± 1304 | −0.52 ± 4.16, 274 ± 497 | −5.28 ± 33.42, 31 ± 62
  - SAN.MC: −2.53 ± 26.51, 8865 ± 671 | 1.52 ± 11.64, 3021 ± 2194 | 5.67 ± 13.41, 4 ± 9
  - VOD.L: 1.80 ± 22.83, 7283 ± 1579 | 1.26 ± 4.60, 1906 ± 1553 | 5.02 ± 6.35, 46 ± 87
  - Consolidated agent = asymmetrically dampened reward + LCTC state + SARSA. Text: "slightly lower returns than the best individual variants, but had improved out-of-sample stability"; smaller inventories. Fig. 5: HSBA.L out-of-sample equity (GBp, y-range ±200000) and inventory (±10000) for basic vs consolidated over 40 days; basic "highly volatile", consolidated "stable", near-zero inventory.
- Table 7 (Appendix; follow-the-leader variant of [2]; ND-PnL ×10^4, MAP): CRDI.MI −14.93 ± 25.52, 5705 ± 1565; GASI.MI −8.50 ± 24.00, 6779 ± 1499; GSK.L −29.33 ± 95.39, 8183 ± 1272; HSBA.L −4.00 ± 35.84, 8875 ± 683; ING.AS −27.53 ± 114.97, 9206 ± 981; LGEN.L 0.29 ± 12.45, 5824 ± 1512; LSE.L −2.60 ± 4.49, 4776 ± 1615; NOK1V.HE −3.47 ± 8.81, 5662 ± 1533; SAN.MC −8.80 ± 50.00, 9273 ± 470; VOD.L −1.72 ± 25.11, 8031 ± 1610. MMMW outperformed FTL.
- The MMMW benchmark "present[s] less favourable performance than the original paper which found the strategy to be profitable over all dates and stocks"; attributed to original's less realistic simulation (no slippage, market orders filled entirely at posted price).

### What a trading system needs to run it
- Observables: 5-level depth on both sides, trade prints, derived spread, mid move, book imbalance, signed volume, volatility, RSI; own inventory and active quote distances.
- Decision frequency: every LOB event (millisecond-scale updates); two resting orders re-priced relative to mid each event, plus occasional market order.
- Compute per decision: table lookups in 32 tilings × 3 tile codings (linear value function); negligible.
- Latency: not modelled; the agent's quotes are assumed placed at the event time; latency listed as future work item (5) alongside rebates and fees.

### Limitations stated by authors
- No market impact from agent orders (replay); justified by small order size.
- Queue position under cancellations unknown; uniform-cancellation assumption. Future work (6): sequential Bayesian methods for better order-book reconstruction and queue estimation.
- Market-state variable choice "non-trivial"; full-state agent diverges; LCTC performance on some stocks (e.g. GSK.L) lower than basic agent, attributed to variable choice.
- Inventory term in Eq. 3 identified as "main source of instability"; suggests distributional value function as a remedy.
- Results vary across stocks; "each stock could be optimised individually".
- Future work: GreedyGQ, Q(σ), true-online methods; deep RL with RNNs; parametrised action spaces; multiple orders / variable sizes; frictions (rebates, fees, latency).

---

## 2. Bruno Gašperov, Stjepan Begušić, Petra Posedel Šimović, Zvonko Kostanjčar (2021). "Reinforcement Learning Approaches to Optimal Market Making." Mathematics 2021, 9(21), 2689. https://doi.org/10.3390/math9212689. Received 6 Oct 2021, accepted 18 Oct 2021, published 22 Oct 2021. (No arXiv id in text.)

Affiliations: Laboratory for Financial and Risk Analytics, FER, University of Zagreb (Gašperov, Begušić, Kostanjčar); Faculty of Agriculture, University of Zagreb (Posedel Šimović).

### Scope and literature collection (Section 3.1)
- Search on Elsevier Scopus, Google Scholar, Thomson Reuters Web of Science with "market making" AND "reinforcement learning". After de-duplication: 23 relevant references including grey literature (a doctoral thesis [24], arXiv preprints, accessed 2 September 2021). Master's theses [25–27] considered but not included. Reference [28] (Fernandez-Tapia 2015) included for theoretical significance but omitted from Section 3; the statistics in Section 4 are over 22 papers.
- Period 2001–2021; 20/23 (87%) from 2018 onward. 50 authors from 9 countries: UK 18/50 (36%), USA 14/50 (28%), France 6/50 (12%); also Argentina, Russia, Singapore, Croatia, Denmark, China (Figure 3). Figure 2: publications per year 2015–2020 (bar chart, max ≈ 8–9 in 2019–2020; exact bar values not in text).
- Citations (Figure 4): Chan & Shelton 2001 — 74; Kim et al. 2002 — 23; Ganesh et al. 2019 — 34; Guéant & Manziuk 2019 — 20; Spooner & Savani 2020 — 11. Spooner et al. 2018 influenced [34–36].

### Taxonomy (Section 3.2)
- Three strands by underlying MM model: (1) inventory-based (Ho & Stoll), (2) information-based (Glosten–Milgrom), (3) model-uncertainty-based (Cartea et al.). Survey adopts a four-way categorisation, "not mutually exclusive, but collectively exhaustive": (1) information-based approaches, (2) approaches stemming from analytical models, (3) nondeep approaches, (4) deep approaches.
- Information-based (3.3): Chan & Shelton [29] (first model-free RL MM; agent sets bid/ask in response to inventory, order imbalance, market quality; Glosten–Milgrom setting with monopolistic MM, informed and uninformed traders); Kim & Shelton [30] (input–output HMM order flow + book dynamics, likelihood-ratio RL on POMDP); Mani & Phelps [40] (risk-sensitive Mihatsch–Neuneier TD; Boltzmann softmax action selection "key"); Ganesh et al. [31] (multi-agent dealer market simulator with M market makers and N investors; PPO; agent learned competitor pricing and exploited drifts by skewing/building inventory).
- From analytical models (3.4): Selser et al. [42] (DQN beats AS approximations on Sharpe and CARA utility); Zhang & Chen [36] (Hamiltonian-guided value function approximation, AS model with rebate); both failed to benchmark against GLFT approximations [33]. Spooner & Savani [43] (AS model as discrete-time zero-sum game vs adversary; adversarial RL; Nash equilibria in special single-stage cases).
- Nondeep (3.5): Lim & Gorse [44] (tabular Q-learning, CARA utility, beats AS approximations and zero-tick-offset benchmark on cumulative profit and inventory); Spooner et al. [32] (LCTC + asymmetrically dampened PnL); Haider et al. [34] (market spread in reward), [35] (Gaussian-based nonlinear function approximators); Zhong et al. [45] (Q-learning with state aggregation, lookup table); Wang [24] (latency effects); Lokhacheva et al. [46] (technical indicators); Hart et al. [47] (echo state networks).
- DRL (3.6) — NNs with ≥ 2 hidden layers: Sadighian [48,49] (raw LOB + TFI/OFI state, PPO and A2C, cryptocurrencies); Patel [50] (macro-agent buy/sell/hold on minute data + micro-agent LOB placement); Kumar [51] (modified DRQN, beat Spooner et al. benchmark); Gašperov & Kostanjčar [52] (ARL + neuroevolution, interpretable controls, beats GLFT approximations); Guéant & Manziuk [53] (multi-asset OTC bonds, model-based actor-critic-like, 2/8/20 assets); Baldacci et al. [54] (lit + dark pool, high-dimensional PDE).

### Table 1 (overview; columns: DRL, Data, State Space, Action Space (dim.), Rewards, Function Approximator, Algorithm, Benchmarks, Multi-Agent RL, Fees, Strand, Model-Free, Evaluation Metrics)
- Chan & Shelton [29]: N; Simulated (agent-based); inventory, order imbalance, market quality; bid/ask price changes (<∞); PnL with inventory and quality penalty; —; Monte Carlo, SARSA, actor–critic; —; N; N; Inf; Y; inventory, PnL, spread, price deviation.
- Kim et al. [30]: N; Simulated (fitted on historical); difference between agent's bid/ask and best bid/ask, spread, bid/ask size, inventory, total sell/buy volume at/above/below agent's price; bid/ask price and size changes (81); PnL; FFNN; algorithm from [56]; —; N; N; —; Y; PnL.
- Spooner et al. [32]: N; Historical; agent and market state variables; bid/ask quote pairs and a market order (9); custom PnL with running inventory penalty; linear combination of tile codings; Q-learning, SARSA, R-learning variants; fixed offset and online learning [57]; N; N; Inv; Y; normalized PnL, MAP, mean reward.
- Lim & Gorse [44]: N; Simulated (LOB model from [58] = Cont–Stoikov–Talreja); inventory, time; bid/ask quote pairs (9); custom PnL with running inventory penalty and CARA terminal utility; —; Q-learning; fixed (zero-tick) offset, AS approximations, random; N; Partly; Inv; Y; PnL, inventory.
- Patel [50]: Y; Historical; agent 1: historical prices, indicators, asset list; agent 2: time, quantity remaining, market variables; agent 1: buy/sell/hold (3); agent 2: quote (101); custom PnL-based (clipped) / custom PnL; DQN / DDQN; DQN / DDQN; momentum, buy-and-hold; Y; N; —; Y; PnL.
- Mani et al. [40]: N; Simulated (agent-based); volume imbalance, agent's quoted spread; changes in quotes (9); PnL with running inventory and spread penalty; —; risk (in)sensitive (double) SARSA; different RL algorithms; N; N; Inf; Y; inventory, PnL, spread, price deviation.
- Wang [24]: N; Simulated (fitted on historical); spread, volume at best bid/ask, inventory, relative price, queue positions; cancel/post/do nothing/market orders (16); PnL; —; GPI based; heuristic policies using limit-order imbalance at best price; N; Y; Inv; Y; PnL.
- Haider et al. [34]: N; Historical; inventory, bid/ask level, book imbalance, strength volatility index, market sentiment; bid/ask quote pairs (6); custom PnL with running inventory (and market spread and volatility) penalty; tile coding; SARSA; Spooner et al. benchmark and variant with market vol.; N; N; Inv; Y; PnL.
- Gueant & Manziuk [53]: Y; Simulated (fitted on historical); inventories; bid/ask quotes (∞); PnL with running inventory penalty; FFNN; actor–critic-like; —; N; N; Inv; N (model-based); mean reward.
- Ganesh et al. [31]: Y; Simulated (fitted on historical); trades executed, inventory, midprice and spread curves, market share; spreads to stream, fraction of inventory to buy/sell (∞); PnL with inventory PnL variance penalty; FFNN; PPO clipped; random, persistent, adaptive MM agent; N; Y; Inv; Y; PnL, total reward, inventory, hedge cost.
- Sadighian [48]: Y; Historical; LOB, TFI, OFI snapshots, handcrafted risk/position indicators, latest action; bid/ask quote pairs, market order, no action (17); custom PnL-based (positional PnL and trade completion); FFNN; A2C, PPO; —; N; Y; —; Y; PnL, inventory.
- Baldacci et al. [54]: Y; Simulated; principal incentives, inventory; volumes on bid/ask side (∞); CARA-based; FFNN; actor–critic-like; —; N; Y; Inv; Y; —.
- Lokhacheva et al. [46]: N; Historical; EMA, RSI, ?; buy/sell, ? (2); PnL; —; Q-learning; —; N; N; —; Y; mean reward.
- Sadighian [49]: Y; Historical; as [48]; bid/ask quote pairs, market order, no action (17); custom PnL-based, risk-based, goal-based; FFNN; A2C, PPO; —; N; Y; —; Y; PnL, inventory.
- Kumar [51]: Y; Simulated (agent-based); agent and market state variables; buy, sell, hold, cancel (4); PnL; DRQN (with LSTM); DRQN with double Q-learning and prioritized experience replay; DQN, Spooner et al. benchmark; N; Y; Inf; Y; normalized PnL, MAP, mean reward.
- Zhang & Chen [36]: Y; Simulated (AS model); inventory, time; bid/ask quotes (∞); CARA terminal utility; FFNN; Hamiltonian-guided value function approximation (HVA); AS approximations; N; Y; Inv; N; PnL, rebate analysis.
- Spooner & Savani [43]: N; Simulated (AS model); inventory, time; bid/ask quotes relative to midprice (∞); PnL with running and terminal inventory penalty; RBF networks, linear approximators with 3rd-order polynomial bases; NAC-S(λ); RL agents trained against random and fixed adversaries; Y; N; Mod; Y; PnL, Sharpe, terminal inventory, mean spread.
- Zhong et al. [45]: N; Historical; inventory sign, cumulative PnL, sell-/buy-heaviness, midprice change magnitude and direction; add/cancel orders or do nothing (2–4); PnL; —; Q-learning; random, firm's strategy, fixed zero-tick offset; N; N; Inv; Y; PnL, Sharpe.
- Hart et al. [47]: N; Simulated; inventory; movement of bid/ask quotes (∞); PnL with running inventory penalty; ESN; RL algorithm supported by ESN; —; N; Y; Inv; Y; —.
- Selser et al. [42]: Y; Simulated (AS model); price, inventory, time; bid/ask quote pairs, ? (21); PnL with PnL variance penalty; DQN; DQN, Q-learning; symmetric strategy, AS approximations, Q-learning agent; N; N; —; Y; PnL, Sharpe, mean reward, utility.
- Gašperov & Kostanjčar [52]: Y; Historical; inventory, trend and realized price range forecasts; bid/ask quotes relative to best bid/ask (∞); custom PnL with running inventory penalty; FFNN; neuroevolution; fixed offset with inventory constraints, GLFT approximations; Y; N; Inv; Y; episode return, PnL, MAP, MDD, rolling PnL-to-MAP.
- Haider et al. [35]: N; Historical; volatility, RSI, book imbalance, inventory, bid/ask level; bid/ask quote pairs, a market order (8); custom PnL with running inventory penalty; GBNLFA; GBNLFA (TD-based); DQN and tile codings; N; N; Inv; Y; quoted spread, PnL, cumulative reward.

### Summary counts (Section 4, all over 22 papers)
- 4.2 Deep vs nondeep: 10/22 (45%) DRL. Most DRL uses two hidden layers; text as printed: "with all studies seemingly using architectures with five or more hidden layers" (sic; context implies "no studies").
- 4.3 Multi-asset: only [53] (2, 8, 20 assets); finite-difference methods "inviable for cases with >6 assets".
- 4.4 Data: 13/22 (59%) used simulators, primarily analytical-model-based; 3/22 (14%) agent-based models; 3/22 (14%) AS model; only 4/13 (31%) of simulator papers calibrated to historical data. Single-agent market replay of historical data: 9/22 (41%). Replay "can easily result in overfitting"; [52] proposed ARL techniques for generalization. Public MM-suitable datasets "quite rare" (need quotes and trades); cites [65] for a Chinese LOB benchmark. IABS (e.g. ABIDES [62]) "underutilized"; online learning "very seldom" tackled [28].
- 4.5 State space (Figure 5): inventory-based 20/22 (91%); bid/ask spread 8/22 (36%); queue imbalance 6/22 (27%); volatility 6/22 (27%); RSI 6/22 (27%); volume imbalance 5/22 (23%); active quoting distances 5/22 (23%); time-based 5; mid-price move 4; current price 4; PnL-based 3; historical LOB data 3; past prices 2; signed volume 2; previous action 2; order completion ratio 2; reward 2; order flow imbalances 2; historical notional imbalance 2; cumulative notional value 2. End-to-end raw LOB → quotes only in [48,49]; lag features in [48–50].
- 4.6 Action space: discrete 15/22 (68%); of those 11/15 (73%) have < 20 actions. Continuous action spaces used with AC algorithms in 3/7 (43%). Actions mostly offsets from midprice or best bid/ask or predetermined pairs; market orders allowed in [24,32,48,49].
- 4.7 Rewards: all PnL-based; with inventory penalization 11/22 (50%), without 11/22 (50%); of penalized, running penalty 9/11 (82%). Also market spread, volatility, quality, inventory-PnL-variance penalties. CARA utility 3/22 (14%), mostly terminal. Differential Sharpe ratio only in [49]. Dense rewards preferred. Risk aversion typically studied at a single parameter value.
- 4.8 Function approximation: 16/22 (73%) used FA; 6/22 (27%) tabular only. NNs 12/16 (75%); within NN papers FFNN 7/12 (58%), DQN 2/12 (17%), DDQN, DRQN, ESN each 1/12 (8%). Other approximators: (LC of) tile codings, RBF networks, 3rd-order polynomial linear approximators, Gaussian-based nonlinear approximators.
- 4.9 Algorithms: Q-learning 5/22 (23%); SARSA variants 4/22 (18%); DQN variants 4/22 (18%); PPO 3/22 (14%); general actor–critic 3/22 (14%). One paper [40] uses risk-sensitive RL.
- 4.10 Benchmarks/metrics: fixed-offset 4/22 (18%); AS/GLFT approximations 4/22 (18%); random strategies 2/22 (9%); Spooner et al. benchmark 2/22 (9%). Metrics: PnL-based 18/22 (82%); inventory-based 10/22 (45%); MAP 3/22 (14%); Sharpe 3/22 (14%). All 22 report positive results; side-by-side comparison "daunting" due to dataset/setup diversity and DRL reproducibility crisis [70].
- 4.11 Model-free 20/22 (91%).
- 4.12 Inventory-based strand 14/22 (64%). MARL rare: adversaries [43] or sub-agents [50]. 13/22 (59%) "completely neglect trading fees and other market frictions".

### Stated limitations / research directions (Sections 4–5)
- Analytical models rely on strong assumptions (driftless diffusion reference price, fill intensity depending only on distance, independence of arrivals and price) and inconsistent LOB models [2].
- Simulators may not reproduce stylized facts [63]; calibration issues without large datasets; replay overfits out-of-time.
- State representations "arbitrarily selected"; calls for state representation learning (autoencoders, slow-feature analysis); Böhmer criteria (Markovian, value-representing, generalizing, low-dimensional).
- Risk management: recommends risk-sensitive, safe, distributional RL; mapping from risk preferences to quotes missing.
- "Virtually all current approaches assume stationarity"; non-stationarity unaddressed; suggests adaptive agents, nowcasting of order/trade flow imbalance, online learning.
- Model-based RL not to be disregarded. Explainability of policies poorly explored despite regulator requirements [68].
- Results "do not match those achieved in some other domains"; majority still rely on simplified microstructure and absence of trading costs.

---

## 3. Bruno Gašperov, Zvonko Kostanjčar (2022). "Deep Reinforcement Learning for Market Making Under a Hawkes Process-Based Limit Order Book Model." IEEE Control Systems Letters 6 (2022): 2485–2490, DOI 10.1109/LCSYS.2022.3166446. arXiv:2207.09951v1 [q-fin.GN], 20 Jul 2022.

Affiliation: Laboratory for Financial and Risk Analytics, FER, University of Zagreb. Code: github.com/BGasperov/drlformm (Stable Baselines).

### Environment
- Synthetic: weakly consistent (following Law & Viens [16]) reduced-form LOB model driven by an 8-variate marked linear Hawkes process with exponential kernels, λ_k(t) = μ_k + Σ_l ∫_0^{t−} α_{k,l} e^{−β_{k,l}(t−s)} dN_l(s) (Eq. 2). Simulated with Ogata's modified thinning algorithm.
- Event types (Biais categorisation, 12 types, 8 retained): E_all = {M^a_b, M^a_s, L^a_b, L^a_s, C^a_b, C^a_s, M^n_b, M^n_s} (aggressive market buy/sell, aggressive limit buy/sell, aggressive cancel buy/sell, non-aggressive market buy/sell). Non-aggressive limit orders and cancellations (types 9–12) ignored. Mid-price P_t = P_0 + (Σ_{e∈E_inc} J_e − Σ_{e∈E_dec} J_e)·δ/2 (Eq. 6), E_inc = {M^a_b, L^a_b, C^a_s}, E_dec = {M^a_s, L^a_s, C^a_b}; jump sizes J_e i.i.d., independent of times; exponential distribution (location μ, scale β) for aggressive-event jump sizes, truncated exponential for aggressive limit orders and cancellations.
- Interactive: MM's controls "affect the order arrival intensities". MM market orders are aggressive with probability Z_1; MM cancellations aggressive with probability Z_2.
- Fill rule: on arrival of a non-aggressive market order, the MM's limit order standing at best bid/ask is executed with fixed probability Z_3, all-or-nothing. (Eq. 8: dN^b_t = dN_{M^a_s} 1_{fill,M^a_s} + dN_{M^n_s} 1_{fill,M^n_s}; analogously for asks.) Bid at/above best ask (ask at/below best bid) treated as a market order, executed immediately. Executed limit orders cannot be replaced until next time step.
- Cash: dX_t = Q^a_t dN^a_t − Q^b_t dN^b_t − (P^a_t + ε_t) dN^{mb}_t + (P^b_t − ε_t) dN^{ms}_t (Eq. 9; ε_t = fees and market impact). Inventory dI_t = dN^b_t − dN^a_t + dN^{mb}_t − dN^{ms}_t (Eq. 7).
- Time step: fixed Δt = 1; T = 100 steps per episode. At each step: cancel outstanding orders, observe S_t, choose A_t, process LOB events sequentially, receive reward.
- Parameters (Appendix): δ = 0.01 (tick); c = 3 (inventory constraint); μ = 0.01; Z_1 = 8/30; Z_2 = 0.25; Z_3 = 0.25; β = 0.08; market maker fee 0%; market taker fee 0.2%.

### Agent
- State S_t = (I_t, Δ_t, α_t) (Eq. 10): inventory I_t ∈ {−c,…,c} (2c+1 = 7 states), min-max normalized; bid-ask spread Δ_t in ticks; trend α_t = λ_{M^a_b}(t) + λ_{M^n_b}(t) − λ_{M^a_s}(t) − λ_{M^n_s}(t) (difference of buy- and sell-side market-order intensities). Δ_t and α_t z-score normalized using means/variances from a 100,000-step random-policy trajectory.
- Action A_t = (Q^a_t − P^a_t, P^b_t − Q^b_t) (Eq. 11): continuous pair of offsets from best ask/bid, rounded to tick multiples; any price allowed; negative quoted spread → action ignored; unit-size orders. If |I_t| = c, order on that side ignored.
- Objective E_π[W_T − φ ∫_0^T |I_t| dt] (Eq. 12), W_t = I_t P_t + X_t; absolute (not quadratic) inventory penalty for VaR interpretation. Reward R_{t+Δt} = ΔW_{t+Δt} − φ ∫_t^{t+Δt} |I_s| ds (Eq. 13); φ = 0.01.
- Algorithm: Soft Actor-Critic; policy network 2 fully connected hidden layers of 64 ReLU neurons. DQN "suffers from severe instability", TD3 "inferior performance". Training steps 10^6. Hyperparameters: γ = 1; batch size 512; buffer 10^5; learning rate 0.0003; learning starts 100; entropy coef "auto"; target update interval 1; gradient steps 1; train freq 1; τ = 0.005.
- Benchmarks: SYM (always quote at best bid and best ask); LIN (best-performing strategy among those linear in inventory with inventory constraints; class includes GLFT approximations). AS approximations excluded as "ill-suited" (ignore spread and discreteness).
- Metrics: PnL distribution statistics; MAP = (1/N) Σ_k |I_{kΔt}| (Eq. 14); Sharpe SR = μ_{W_T}/σ_{W_T} (Eq. 15); (Mean PnL)/MAP. 10^3 Monte Carlo backtests.

### Results (Table I: DRL | SYM | LIN)
- Mean episode return 13.3378 | 8.3913 | 7.6772. Mean PnL 13.7567 | 9.8686 | 8.2105. Std PnL 8.4952 | 8.2443 | 5.7884. Kurtosis PnL 4.2083 | 6.0552 | 10.5585. Skew PnL 1.5870 | 1.6375 | 2.3863. Jarque-Bera PnL 578.8301 | 987.3005 | 2797.0786 (p-value 0 for all). 10th pct PnL 4.9445 | 1.6775 | 2.7400. 20th pct 7.0480 | 3.6220 | 3.9800. 80th pct 19.0340 | 15.0000 | 11.4360. 90th pct 24.4310 | 19.6150 | 14.7170. Sharpe 1.6193 | 1.1970 | 1.4184. Abs. mean terminal inv. 0.454 | 1.46 | 0.56. Mean terminal inv. −0.122 | −0.028 | −0.028. Std terminal inv. 0.7477 | 1.7650 | 0.8070. Kurtosis inv. 1.6838 | −1.0332 | 0.0277. Skew inv. 0.3742 | 0.0032 | 0.1879. Jarque-Bera inv. 70.7342 | 22.2388 | 2.9569 (p 0 | 0 | 0.2280). 10th pct inv. −1 | −2 | −1; 20th −1 | −2 | −1; 80th 0 | 2 | 1; 90th 1 | 2 | 1. MAP 0.4232 | 1.4659 | 0.5478. (Mean PnL)/MAP 32.5064 | 6.7321 | 14.9881.
- Fig. 2: PnL and terminal inventory distributions with Gaussian KDE. Fig. 3: DRL mean PnL grows "(seemingly) linearly in time" with confidence intervals.
- Sensitivity (Table II, Gaussian noise on background intensities, variance 0.1/0.2/0.3 = DRL-N-0.1/0.2/0.3): Mean PnL 13.2050 | 13.2553 | 15.5077; Std PnL 9.5922 | 13.0264 | 17.9523; Kurtosis 4.5894 | 15.2773 | 12.0886; Skew 1.6481 | 3.0457 | 2.9768; Jarque-Bera 665.14 | 5635.43 | 3782.90 (p 0); 10th pct 3.7090 | 2.3745 | 1.9472; 20th 5.4676 | 4.4940 | 3.6387; 80th 19.0860 | 19.7860 | 22.2980; 90th 24.7940 | 26.3665 | 34.6055; Sharpe 1.3766 | 1.0175 | 0.8638; MAP 0.4443 | 0.5038 | 0.5486.
- Fees (Fig. 4, Sharpe vs limit-order fee rate): DRL tolerates limit order fees up to ≈ 0.6%; LIN negative profits already at 0.4%; SYM "extremely low tolerance", even at 0.2%. Retraining under limit-order fee 0%, 0.2%, 0.4%, 0.6%: mean number of transactions 24.54, 15.0, 11.28, 7.85.

### What a trading system needs
- Observables: own inventory, current spread in ticks, and estimates of the four market-order intensities (the trend feature requires a fitted Hawkes intensity or an equivalent real-time proxy).
- Decision frequency: one decision per fixed time step (Δt = 1 model unit; 100 steps/episode); cancel-and-replace both quotes each step.
- Compute: one forward pass of a 2×64 MLP per step.
- Latency: not modelled; orders assumed placed at step start and live for the step.

### Limitations stated by authors
- Reduced-form LOB (no full book) with "a number of additional simplifying assumptions about microstructural dynamics"; jump sizes i.i.d. and independent of timing.
- Constant fill probability Z_3 for non-aggressive market orders; unit order sizes; all-or-nothing fills.
- Exponential kernels only; future work: full LOB models, power-law/polynomial kernels, robust adversarial RL for model uncertainty.
- Sharpe degrades with intensity perturbations (1.6193 → 0.8638 at variance 0.3).

---

## 4. Luca Lalor, Anatoliy Swishchuk (2025). "Event-Based Limit Order Book Simulation under a Neural Hawkes Process: Application in Market-Making." University of Calgary, Department of Mathematics and Statistics. arXiv:2502.17417v1 [q-fin.CP], 24 Feb 2025 (dated February 25, 2025 in text). Venue not stated.

### Environment
- Real data: LOBSTER free sample, one day, June 21, 2012, full trading day (text says 9:30 AM–4:30 PM EST), 10 LOB levels plus message feed, NASDAQ stocks AAPL, AMZN, GOOG, INTC, MSFT.
- 12 LOB event types: aggressive limit buy LB+, aggressive limit sell LS−, aggressive market buy MB+, aggressive market sell MS−, aggressive buy cancel BC−, aggressive sell cancel SC+, and non-aggressive LB0, LS0, MB0, MS0, BC0, SC0. Table 1 counts (AAPL, AMZN, GOOG, INTC, MSFT; probability): LB+ 16,805, 6,611, 6,496, 739, 951; 0.01497. LS− 17,474, 6,993, 6,381, 869, 1,078; 0.01554. MB+ 5,876, 1,871, 1,748, 725, 931; 0.00528. MS− 6,227, 2,368, 2,111, 695, 888; 0.00582. BC− 8,969, 5,013, 3,904, 95, 104; 0.00857. SC+ 8,999, 4,701, 3,444, 94, 108; 0.00822. LB0 65,714, 56,792, 27,626, 162,421, 153,972; 0.22101. LS0 91,021, 61,588, 30,755, 140,761, 173,565; 0.23577. MB0 12,385, 3,644, 4,121, 17,939, 15,784; 0.02552. MS0 10,502, 3,535, 3,697, 13,123, 15,811; 0.02211. BC0 65,830, 56,413, 27,839, 153,903, 144,480; 0.21245. SC0 90,588, 60,248, 29,793, 132,675, 161,092; 0.22474.
- Generative model: nonlinear multivariate Hawkes process λ_i(t) = φ_i(λ̄_i + ∫ Σ_j α_ij e^{−β_ij(t−s)} dN_j(s)) (Eq. 2), approximated by a Neural Hawkes process (Mei & Eisner 2017; Shi & Cartlidge 2022 variant with m = 12 stacked continuous-time LSTM units). Input: one-hot event type plus categorical market state x ∈ {0,1,2} from best-level volume imbalance I = (v^{b(1)} − v^{a(1)})/(v^{b(1)} + v^{a(1)}) (Eq. 5) with θ = 0.4 (Eq. 6 as printed: x = 0 if I ∈ [−1, θ], 1 if I ∈ [−θ, θ], 2 if I ∈ [−θ, 1]; intended thresholds −θ/θ (reconstructed)). LSTM update Eqs. 7a–7g (continuous-time decay c_t = g_t + (c_{t−1} − g_t)⊙exp{−δ_t Δt}); intensity λ_i(t) = softplus(h_i(t)) = ln(1 + e^{h_i(t)}) (Eq. 7). Loss: negative log-likelihood L = Σ_j Σ_i log λ_i(t_{j+1}) − ∫ λ_i(s) ds (Eq. 8). Training: 20 epochs, batch 256, sequence length 100, RMSprop, learning rate 0.002; split 60/20/20 train/val/test.
- Table 2 (NHP fit; AAPL, AMZN, GOOG, INTC, MSFT): training loss 1.7739, 1.6952, 2.6181, −0.4972, −0.6151; training accuracy 0.4588, 0.4401, 0.3778, 0.5675, 0.5489; testing loss 1.5426, 1.5662, 2.76, −0.2038, −0.5639; testing accuracy 0.4054, 0.3904, 0.3153, 0.4969, 0.5124.
- Simulation: Ogata thinning; Δt ∼ Exp(Λ_t), Λ_t = Σ_i λ_i(t); event type chosen with probability λ_i/Λ (Eq. 9); 200 simulations per batch. Table 3 simulated counts over 200 simulations (AAPL, AMZN, GOOG, INTC, MSFT): LB+ 2,790, 1,984, 2,781, 1,884, 2,290; LS− 3,092, 1,640, 2,841, 1,836, 2,239; MB+ 3,111, 1,764, 2,625, 1,937, 2,534; MS− 2,469, 1,572, 2,639, 1,966, 2,211; BC− 2,265, 1,532, 2,675, 1,852, 2,241; SC+ 2,451, 1,773, 2,430, 1,917, 2,314; LB0 4,417, 7,953, 8,324, 7,998, 5,917; LS0 7,653, 11,008, 7,235, 8,788, 8,336; MB0 4,173, 1,954, 2,866, 1,878, 5,783; MS0 2,806, 1,488, 3,543, 4,694, 2,359; BC0 3,663, 5,711, 5,925, 6,474, 8,380; SC0 12,310, 12,821, 7,316, 9,976, 6,587. Authors: simulation "still exhibits a higher proportion of aggressive events relative to non-aggressive events compared to the real data".
- Mid-price: V(t+Δt) = V(t) + (Δ/2)[Σ_{k∈O_u} I_k(t) a(X_k) − Σ_{l∈O_d} I_l(t) b(X_l)] (Eq. 3); O_u = {MB+, LB+, SC+}, O_d = {MS−, LS−, BC−}; jump sizes sampled from an empirical discrete distribution (Eq. 11). Table 4 (AAPL, AMZN, GOOG, INTC, MSFT): number of jump sizes n 50, 47, 91, 2, 3; volatility real 0.00005, 0.0001, 0.00011, 0.00018, 0.00016; sim 0.00005, 0.0001, 0.0002, 0.0001, 0.0002; abs skewness real 0.0685, 0.1276, 0.0267, 0.1014, 0.0908; sim 0.1688, 0.3134, 1.6717, 0.0144, 0.0555; excess kurtosis real 6.6918, 17.7054, 35.396, −1.9814, −1.9156; sim 6.0606, 13.3366, 33.8665, −1.9896, −1.9413; Hurst real 0.3929, 0.3428, 0.3415, 0.1874, 0.2846; sim 0.5759, 0.6521, 0.5707, 0.3274, 0.5583.
- Fill rule in the MM application: agent posts at best bid/ask only. Fills split into adverse and non-adverse counting processes. Non-adverse: NFA_t = Σ A^+_{t_i} 1{MB0_{t_i} ≠ ∅}·p, NFB_t = Σ A^−_{t_i} 1{MS0_{t_i} ≠ ∅}·p (Eqs. 14–15), p = non-adverse fill probability (Eq. 16), set to 0.2 (from CME futures evidence in Lalor & Swishchuk 2024b). Adverse: AFA_t = Σ A^+_{t_i} 1{MB+_{t_i} ≠ ∅}, AFB_t = Σ A^−_{t_i} 1{MS−_{t_i} ≠ ∅} (Eqs. 17–18) — guaranteed fill when an aggressive market order arrives. Queue position not tracked explicitly; p stands in for time priority. No impact of agent orders on the simulator.
- Time step: event-driven (non-uniform inter-arrival times).

### Agent
- State S_t = (V_t, Q_t) (Eq. 12): mid-price and inventory Q_t = N^−_t − N^+_t (Eq. 13).
- Action A_t ∈ {−1, 0, 1} when −q < Q_t < q; {0, 1} when Q_t = −q; {−1, 0} when Q_t = q (Eq. 19): whether to post limit orders at the best bid/ask subject to inventory constraint q.
- Objective E_π[W_T − ψ ∫_0^T |Q_t| dt] (Eq. 20), W_t = Q_t V_t + C_t.
- Algorithm: Soft Actor-Critic via Stable Baselines3 (two Q-networks, stochastic policy, automatic entropy tuning); network sizes not stated. Table 5 parameters: q = 5; dQ = ±1; p = 0.2; ψ = 0.001; X_train = first 5,000 samples; X_test = subsequent 2,500 samples (same split for simulated and real data). Trained separately per asset; 100 testing episodes.

### Results
- Figures 6 and 7 (histograms of terminal cumulative reward, 100 test episodes, simulated and real): "cumulative rewards are mostly negative for both sets of data"; numerical values not tabulated. Authors: "a simple strategy, such as one purely focused on finding optimal times to post limit orders on the best bid/ask, is unlikely to be profitable on its own."
- Figures 8 and 9: fills come predominantly from aggressive market orders in both simulated and real data.
- Table 6 (ratio adverse/non-adverse fills; AAPL, AMZN, GOOG, INTC, MSFT): real 3.2093, 3.4203, 3.2342, 2.0004, 1.9510; simulated 3.0871, 3.4626, 3.4151, 1.9708, 1.6075.

### What a trading system needs
- Observables: classified event stream (12 types), best-level volumes for the imbalance state, own inventory, mid-price.
- Decision frequency: per LOB event (state updated at each event; action is post/not-post at best).
- Compute: SAC policy forward pass per event; NHP LSTM only needed for simulation, not for live decisions.
- Latency: not modelled.

### Limitations stated by authors
- Simulated data match volatility and excess kurtosis but not absolute skewness or Hurst exponent ("less accurately in finer details ... distinguishing between trending and mean-reverting market behavior").
- Simulation over-represents aggressive events relative to real data; NHP accuracy 0.3153–0.5124 on test.
- Jump sizes above observed maxima ignored; recommend stress-testing with higher-volatility data.
- Fixed non-adverse fill probability; adverse fills dominate and "effectively mitigating them remains a significant challenge".
- Only one day of data; mid-price-only model (no full book reconstruction).
- Future: more event types, better aggressive/non-aggressive discrimination.

---

## 5. Patrick Cheridito, Moritz Weiss (2026). "Multi-Level Market Making with Reinforcement Learning." Department of Mathematics, ETH Zurich. arXiv:2608.18195v1 [q-fin.TR], 18 Aug 2026. JEL C45, C61, C63, G17. Swiss NSF Grant 10003723. Venue not stated.

### Environment
- Fully synthetic multi-agent Poisson order-flow simulator (Cont, Stoikov & Talreja 2010; Cheridito & Weiss 2026) with three trader types; full LOB with queues; depth D = 30 levels; prices on tick grid; quantities in lots.
- Noise traders: market buy/sell intensity λ^M = 0.1237; limit orders k ticks inside opposite best with intensity λ^{L,k}; cancellations k ticks with intensity λ^{C,k} v^{b,k−j+1} (spread j ticks). Table 6 (k: λ^{L,k}, 10λ^{C,k}): 1: 0.2842, 0.8636; 2: 0.5255, 0.4635; 3: 0.2971, 0.1487; 4: 0.2307, 0.1096; 5: 0.0826, 0.0402; 6: 0.0682, 0.0341; 7: 0.0631, 0.0311; 8: 0.0481, 0.0237; 9: 0.0462, 0.0233; 10: 0.0321, 0.0178; 11: 0.0178, 0.0127; 12: 0.0015, 0.0012; 13: 0.0001, 0.0001; 14–30: 0. Taken from Abergel & Jedidi (2013) with cancellation intensities ×100.
- Tactical traders: exponentially weighted volumes V^b_t = Σ_k v^{b,k} e^{−c(k−1)}, imbalance I_t = (V^b − V^a)/(V^b + V^a) (Eqs. 15–16), c = 0.65; market buys intensity d^M I^+_t, sells d^M I^−_t; limit/cancel intensities d^{L,k} I^±, d^{C,k} I^∓ v; d^M = d^{L,k} = d^{C,k} = 4. Noise intensities reduced 30% in this market.
- Strategic traders: smoothed signal Ī_t = e^{−β(t+Δt)} I_{−Δt} + β ∫ e^{−β(t−s)} I_s ds (Eq. 17), β = 0.1; z^M = z^{L,k} = z^{C,k} = 2; noise intensities reduced 40%.
- Order sizes half-normal: 1 + δ|Z|, δ = 2 for all types; rounded to integers. Traders cancel highest-queue-position orders first.
- Initial book: p^b = 1000, p^a = 1001 at −Δt = −30 s, volumes set to long-run average shape (Figure 8; average queue sizes < 100). Simulation [−30 s, 600 s].
- Fill rule: exact FIFO queue matching including partial fills; the agent's orders sit in queues with tracked (level, queue position, size); agent's orders change the book and other agents' (tactical/strategic) intensities respond to the resulting imbalance, i.e. impact and feedback are endogenous.
- Time step: fixed Δt = 30 s, T = 600 s, N = 20 decisions per episode. Terminal liquidation by market order walking the book (ν = 0 main experiments; ν = 0.5 in Appendix C.3).

### Agent
- Market state: best bid/ask p^b_n, p^a_n; first K entries of both volume vectors; mid-price drift Δp_n = p_n − p_{n−1}; market order flow Δ^M_n (buy − sell volume over (t_{n−1}, t_n]); limit order flow Δ^L_n; cancellation flow Δ^C_n. Private state: time t_n; inventory Q_n; counts m^b_n, m^a_n of resting orders; for each resting order (level l, queue position q, size w) (Eq. 3); κ_n ∈ [0,1]^{2(K+1)} = fractions of M lots resting at each level (Eq. 4). Normalisation (App. A.2): price returns 100×(p−p_0)/p_0; volumes /100; flows divided by total volume of that type in the interval; mid return 100×(p_n − p_{n−1})/p_{n−1}; t_n/T; Q_n/M; (q/100, w/M).
- Action: a_n ∈ simplex S^{2(K+1)}, K = 3 (9 components): a^0 fraction of M lots unplaced; a^1 market buy; a^2, a^3, a^4 limit buy at 0, 1, 2 ticks below best bid; a^5 market sell; a^6, a^7, a^8 limit sell at 0, 1, 2 ticks above best ask. Integer rounding via Hamilton apportionment. Resting orders cancelled/reallocated "only when necessary", cancelling lower priority first. M = 2 or M = 20 lots.
- Reward r(s_n, a_n) = (1/M)(r̄(s_n, a_n) + (Q_{n+1} p_{n+1} − Q_n p_n) − γ|Q_{n+1}|) (Eq. 5), r̄ = cash flows from fills in (t_n, t_{n+1}]; mark-to-mid term is potential-based shaping (Ng et al. 1999). Terminal g(s_N) = (1/M)(p_N (Q_{N+} − Q_N) + MO_ν(s_N)) (Eq. 6); Q_{N+} = sign(Q_N) min(|Q_N|, ⌈νM⌉). γ = 0.01.
- Algorithm: on-policy actor–critic (REINFORCE-style with returns-to-go advantage, Eq. 11) with logistic-normal policy over the simplex (mean from network f^m_θm, state-independent diagonal covariance Σ = Diag(exp θ^v), Eq. 8); deep-set encoder f^o_φ over (q, w) pairs averaged per level (Section 4.1). Combined loss (Eq. 14) with c_V = 0.5. Table 4: gradient steps H = 800; trajectories per step τ = 1,280; Adam lr η = 0.0005; critic f^V_ϑ 2 hidden layers × 128 tanh; mean network 2 × 128 tanh, output 2(K+1); encoder 1 layer, 2 nodes, ReLU; output-layer bias b = (1,…,1) with orthogonal init gain 1e−5; other layers orthogonal gain √2; θ^v init 0. Hardware: 128 CPUs, one NVIDIA GeForce RTX GPU with 24 GB VRAM.
- Benchmarks: TOP1 (M/2 lots at best bid and ask each step); TOP2 (M/2 lots one tick outside best bid/ask); INV (best prices, sizes skewed: Q̄_n = max(min(αQ_n/M, 1), −1), α = 1.0; (M/2)(1 − Q̄_n) at bid, (M/2)(1 + Q̄_n) at ask). Benchmarks also liquidate at T and retain queue positions.
- Evaluation metric: normalised cash flow (1/M)(Σ r̄ + Q_{N+} p_N + MO_ν) (Eq. 20), excluding the running penalty; 10,000 out-of-sample test episodes.

### Results
- Table 1 (markouts at Δt = 30 s, 10,000 fills; E, σ for TOP1 | TOP2): noise M=2: 0.33, 1.17 | 0.68, 1.21; noise M=20: 0.45, 0.75 | 0.90, 1.07; noise&tactical M=2: 0.36, 1.03 | 0.78, 0.92; M=20: 0.26, 0.99 | 0.88, 0.86; noise&tactical&strategic M=2: 0.23, 1.18 | 0.60, 1.05; M=20: −0.06, 1.27 | 0.59, 1.00. Spread usually one tick so stable-market markout ≈ 0.5 tick.
- Table 2 (normalised cash flow; E[TOP1], σ, E[TOP2], σ, E[INV], σ, E[LN], σ):
  - noise, 2 lots: 4.40, 3.87, 2.91, 3.69, 4.83, 2.40, 6.03, 2.81
  - noise, 20 lots: 3.84, 2.62, 1.48, 2.82, 4.26, 1.59, 4.66, 1.41
  - noise & tactical, 2: 5.47, 2.38, 4.31, 2.42, 5.11, 2.20, 9.11, 2.20
  - noise & tactical, 20: 2.88, 2.21, 2.55, 1.82, 1.22, 1.92, 5.68, 1.03
  - noise & tactical & strategic, 2: 3.95, 2.76, 3.83, 2.35, 3.24, 2.32, 8.55, 2.40
  - noise & tactical & strategic, 20: 0.73, 2.73, 2.05, 1.95, −1.44, 2.12, 4.99, 1.07
- Table 3 (LN behaviour; fill rate %, fills by insertion level L1/L2/L3 %; cancel rate %, L1/L2/L3 %; market order share %): noise 2: 74.65, 99.71/0.29/0.01; 25.35, 97.96/1.80/0.24; 2.67. noise 20: 59.65, 74.64/25.36/0.00; 40.35, 49.29/50.68/0.04; 2.10. noise&tactical 2: 63.93, 91.76/8.24/0.00; 36.07, 88.76/10.76/0.48; 2.73. noise&tactical 20: 52.88, 65.35/32.55/2.10; 47.12, 49.15/45.20/5.65; 2.60. all three 2: 59.16, 73.39/26.59/0.02; 40.84, 75.10/24.03/0.87; 2.74. all three 20: 43.99, 61.80/29.89/8.30; 56.01, 42.15/35.33/22.52; 1.90. Market orders 1.90–2.74% of placed volume, almost entirely the terminal liquidation.
- Figure 5: allocations to a^0, a^1, a^5 negligible; noise M=2 almost all at best; deeper levels used more as tactical/strategic traders added. Figure 6 (conditional on Q_n ≥ M/2): for M=2 most volume to sell side (a^6, a^7). Figure 7: mean inventory ≈ 0 throughout; std band within ≈ 1 lot (M=2) and ≈ 6 lots (M=20); bands contract at T.
- Table 7 (Dirichlet vs logistic-normal; E[DR], σ[DR], E[LN], σ[LN]): noise 2: 4.87, 2.20, 6.03, 2.81; noise 20: 3.99, 1.33, 4.66, 1.41; n&t 2: 6.72, 2.27, 9.11, 2.20; n&t 20: 1.63, 1.88, 5.68, 1.03; n&t&s 2: 4.87, 1.77, 8.55, 2.40; n&t&s 20: −6.18, 1.60, 4.99, 1.07. Figure 9: LN converges faster and more stably over 800 gradient steps.
- Table 8 (γ = 0.01 vs γ = 0.0; E, σ): noise 2: 6.03, 2.81 vs 7.95, 8.20; noise 20: 4.66, 1.41 vs 5.35, 2.39; n&t 2: 9.11, 2.20 vs 9.55, 3.05; n&t 20: 5.68, 1.03 vs 5.72, 1.28; n&t&s 2: 8.55, 2.40 vs 9.05, 3.55; n&t&s 20: 4.99, 1.07 vs 5.16, 1.35.
- Table 9 (γ = 0; ν = 0.0 vs ν = 0.5; E, σ): noise 2: 7.95, 8.20 vs 8.36, 8.36; noise 20: 5.35, 2.39 vs 5.67, 2.59; n&t 2: 9.55, 3.05 vs 9.94, 3.06; n&t 20: 5.72, 1.28 vs 6.23, 1.29; n&t&s 2: 9.05, 3.55 vs 9.65, 3.73; n&t&s 20: 5.16, 1.35 vs 5.73, 1.37.

### What a trading system needs
- Observables: full book to K = 3 levels both sides (simulator tracks 30), best quotes, per-interval aggregated market/limit/cancel flows by side, own resting orders with exact queue positions and sizes, inventory, clock.
- Decision frequency: every 30 s; bulk cancel/replace of up to M lots across 3 levels per side plus market orders; FIFO priority retained where allocation unchanged.
- Compute: deep-set encoder (1 layer × 2 nodes per resting order) + two 2×128 MLPs per decision; negligible.
- Latency: none modelled; actions applied instantaneously at t_n.

### Limitations stated by authors
- Entirely simulated environment; "the algorithm can be trained on any market simulator" but no real-data test.
- Static inventory penalty "not effective in controlling inventory" when trade intensities are state-dependent (Appendix C.2); suggests state-dependent risk parameter.
- Historical-data backtesting criticised for requiring artificial fill injection and missing feedback loops (motivation, Section 1).
- Cancellation intensities scaled ×100 vs. Abergel & Jedidi to keep queues small "which makes the simulation more efficient".

---

## 6. Rafael Zimmer, Oswaldo L. V. Costa (2025/2026). "Reinforcement Learning-Based Market Making as a Stochastic Control on Non-Stationary Limit Order Book Dynamics." Institute of Mathematics and Computer Sciences / School of Polytechnic Engineering, University of São Paulo. arXiv:2509.12456v2 [q-fin.TR], 14 Feb 2026. FAPESP grant 2023/16028-3. Venue not stated.

### Mini literature review (Section 2)
- Web of Science search, last 5 years, ("reinforcement learning" OR "optimal control" OR "control theory" OR "machine learning") AND ("market making" OR "market maker"). 59 references selected, 23 used, 5 added later. Data types (Figure 1): historical data most common, then agent-based simulations, then stationary processes (GBM, Poisson), some Hawkes. Table 1 algorithms: closed-form expression 8; Deep (Double) Q-Learning 6; PPO 2; Q-learning 2; SARSA 1; vanilla policy gradient 1; SAC 1. State spaces mostly top-of-book and N-depth levels plus inventory; action spaces mostly one quote pair; rewards intraday/daily PnL with running liquidation and/or inventory penalties; "only 1 reference did not add quantities as part of the action space".

### Environment
- Fully synthetic LOB simulator (red-black tree book). Event times: univariate Hawkes λ(t) = μ + Σ_{t_i<t} α e^{−β(t−t_i)}; μ = 1 (λ = 1 per market minute), α = 0.1, β = 0.1 ("yearly volume of about 100.000 orders"). New order bid/ask prices: two GBMs dX^{ask}_t = (μ_t + s_t) X^{mid}_t dt + σ dW_t, dX^{bid}_t = (μ_t − s_t) X^{mid}_t dt + σ dW_t. Drift μ_t Ornstein–Uhlenbeck dμ_t = κ(μ̄ − μ_t)dt + η dW_t; mean spread s_t CIR ds_t = κ_s(s̄ − s_t)dt + σ_s √s_t dW_t (Feller condition 2κ_s σ_s² > 1 as printed); volatility GARCH(1,1) σ²_t = ω + α ε²_{t−1} + β σ²_{t−1} (Eq. 3) with ω = 0.5, α = 0.1, β = 0.1; order quantities q ∼ Poisson(λ_q). Parameters: s̄ = 0.1 (10 ticks of 1 cent), annualized drift μ̄ = −0.02 (−2%), initial mid 100; 390 warm-up samples before each episode. Mid = (X^{ask} + X^{bid})/2 of top of book; else last traded price, else initial value.
- Impact: agent's orders are inserted into the book and "might move the observed midprice"; market orders walk the book. Fill rule: matching against the simulated book (not detailed further). Queue position: not discussed.
- Time step: one event per market minute on average; 390 observations per episode (one trading day); 10,000 training episodes.

### Agent
- State s_t = (RSI_t, OI_t, MP_t, Inventory_t, MA_{10,t}, MA_{15,t}, MA_{30,t}, (δ^{d,ask}_t, Q^{d,ask}_t)_{d=1}^D, (δ^{d,bid}_t, Q^{d,bid}_t)_{d=1}^D): RSI = 100 − 100/(1 + AvgGain/AvgLoss) over 5-minute windows (Eq. 1); OI = (Q^{bid} − Q^{ask})/(Q^{bid} + Q^{ask}) ∈ [−1,1]; micro-price P_micro = (P^{ask} Q^{bid} + P^{bid} Q^{ask})/(Q^{bid} + Q^{ask}); MA_n = moving average of returns over n steps; D LOB levels of (half-spread distance, resting quantity) per side. Network input shapes (Figure 4): LOB tensor 40×1152, features 8×1152 (reconstructed from figure labels).
- Action A = {(δ^{ask}, δ^{bid}, Q^{ask}, Q^{bid}), δ ∈ R+, Q ∈ Z}: continuous spreads and integer quantities for one quote pair.
- Reward: Running PnL_t = δ^{ask}_t q^{ask}_t − δ^{bid}_t q^{bid}_t + I_t·ΔM_t; Penalty_t = η(Inventory_t·ΔM_t)^+; PnL_t = Running PnL_t − Penalty_t; R_t = U(PnL_t) = −e^{−γ·PnL_t} (CARA). (q = realised executed quantity, stochastic.) η and γ_CARA values not stated.
- Algorithm: PPO (clipped surrogate, GAE), distributed-parallel learners "similar to IMPALA" without V-trace. Actor: 6× self-attention blocks with 8 heads (dim 480) over LOB levels, concatenated with dense features, dense head; critic: FFNN with two hidden layers of 128 and 64 units. Adam lr 3×10^−4 (both nets); 64 epochs per trajectory; γ = 0.9; GAE λ = 0.85; clip ε = 0.25; entropy coef 1.2×10^−3; batch 256 samples per episode/update; grid-searched. Hardware: NVIDIA RTX 3090 24 GB, AMD Ryzen 9 5950X, 32 GB RAM.
- Benchmark: Avellaneda–Stoikov closed form as given in Eq. 4: δ* = (σ/√2) erf^{−1}(½(1 + μ/σ)) (reconstructed), p^{bid} = μ − δ*, p^{ask} = μ + δ*, fixed quantity 1; plus a long-only strategy.

### Results
- Table 2 (Test; RL-Agent | Stoikov | Long-Only): mean return 5.203×10^−5 | 3.038×10^−5 | −2.207×10^−5 (text: 3.037×10^−5 and −2.206×10^−5; annualized ≈ +1.31%, +0.76%, −0.56%); volatility 1.178×10^−4 | 1.714×10^−4 | 2.396×10^−3; Sortino 0.7497 | 0.4271 | −0.0079. Averaged over 102 trajectories (Figure 6 caption says 100).
- Table 3 (Training): training time 112 740 000 ms (text: about 3 h 8 min); time per episode 845.8 ± 104.4 ms; actor processing time 2.90 ± 1.0 ms; critic 0.21 ± 0.03 ms (text also says 0.21×10^−4 s per episode). Figure 5: EMA of training reward increasing with linear trend.
- Authors call RL return "almost neutral" and "stable around zero" under "fabricated adverse market conditions".

### What a trading system needs
- Observables: D-level book with quantities, best quotes, trades for RSI/returns, own inventory.
- Decision frequency: once per simulated minute (event-driven at ~1 event/min).
- Compute: transformer actor forward pass 2.90 ms (reported per "episode"; authors characterise as "within the acceptable range for medium- and low-frequency trading").
- Latency: not modelled beyond the inference-time measurement.

### Limitations stated by authors
- Simulator built from parametric stochastic processes, "may not capture the full complexity of real market dynamics"; no real-data test.
- AS benchmark derived from a simpler model (normal non-mean-reverting spreads, constant order size, exponential event times) so expected to under-perform in their environment.
- Results "already considered satisfactory"; further training possible. Future: hybrid world models combining model-based and model-free RL with historical observations.

---

## 7. Hong Guo, Jianwu Lin, Fanlin Huang (2023). "Market Making with Deep Reinforcement Learning from Limit Order Books." Shenzhen International Graduate School, Tsinghua University (Guo, Lin); Microsoft, Beijing (Huang). arXiv:2305.15821v1 [q-fin.CP], 25 May 2023. Venue not stated in text (Cheridito & Weiss 2026 cite it as IJCNN 2023). Code: https://github.com/imTurkey/Market-Making-with-Deep-Reinforcement-Learning-from-Limit-Order-Books.

### Environment
- Historical replay: Shenzhen Stock Exchange orders and trades, November 2019, 21 trading days; event-by-event updates. Three stocks: Ping An Bank (SZ.000001), Wuliangye Yibin (SZ.000858), Hikvision (SZ.002415). Reconstructed LOBs, "about 5,000,000 samples". Split: first half of month (10 days) train, second half (11 days) test; 20% of training for validation. Only 10:00–11:30 and 13:00–14:30 used.
- Fill rule: "the simulator executes the agent's order only when the real historical order arrives. When the agent's bid price is higher than the lowest market ask price, or the agent's ask price is lower than the highest market bid price, the order gets executed" — i.e. fill requires the agent's quote to cross the historical opposite best (no queue position modelling). Market orders to close execute "at the counterparty's price". Transaction cost 0; negative cash/inventory allowed; "we ignore the impact of these orders on the market."
- Time step: event-driven; episode = 2000 events ≈ 3–5 minutes; average inter-event interval 60–150 ms. At episode end positions closed by market order; episode PnL = final value. Value initialised to 0 each episode.
- Inventory cap: |inventory| ≤ ω·(minimum trade unit), ω = 10, unit = 100 shares (China A-share lot).

### Agent
- State. (1) Order-book state: LOB_t = {P^{ask}_{i,t}, V^{ask}_{i,t}, P^{bid}_{i,t}, V^{bid}_{i,t}}_{i=1}^n (Eq. 1), rolling window T = 50, n = 10 levels (input 50 × 40); normalisation per [18] then z-norm for prices, max-norm for volumes. (2) Dynamic market state: Order Strength Index OSI_v = (ΣV_buy − ΣV_sell)/(ΣV_buy + ΣV_sell) (Eq. 2) for three event categories (new market orders, new limit orders, cancellations) × volume and count × windows 10 s, 60 s, 300 s = 18 features; realized volatility RV = sqrt(Σ(log p_t − log p_{t−1})²) (Eq. 3) over 5, 10, 30 min = 3 features; RSI = ΣGain/(ΣGain + ΣLoss) (Eq. 4) over 5, 10, 30 min = 3 features. (3) Agent state: inventory, remaining time t/T.
- Feature extractor Attn-LOB (Figure 1): Conv2D 32@1×2 stride 1×2 → 32@1×5 stride 1×5 → 32@1×4; Inception module (64@1×1; 64@1×1→64@3×1; 64@1×1→64@5×1; MaxPool 3×1→64@1×1), concatenated to 192; multi-head self-attention; 64-dim output; concatenated with agent and dynamic states → MLP → action. Pre-trained on mid-price direction classification (labels per Eqs. 5–7 with horizon k = 10 events, threshold α = 1e−5, window T = 50). Table I (pre-training, Ping An Bank; Precision, Recall, F1, Params, Input): FC-LOB 0.6315, 0.5419, 0.5660, 256,064, 4000×1; Conv-LOB 0.5851, 0.5230, 0.4984, 172,320, 1024×40; DeepLOB 0.7856, 0.6699, 0.7118, 139,168, 100×40; Attn-LOB 0.7663, 0.7019, 0.7284, 176,320, 50×40. Pre-training hardware: Intel Xeon E5-2650 v4, 48 GB DRAM, Ubuntu 20.04.
- Action spaces. Discrete: 8 actions, "Action 0-7 is to quote a pair of orders with a particular spread and bias, and action 7 is to close position with market orders" (as printed), similar to Spooner et al. and Sadighian; each order = minimum trade unit (100 shares). Continuous: A1, A2 ∈ [0,1]; δ = A1·max_bias (Eq. 8); reservation price p_r = p_m − Sign(Inventory)·δ (Eq. 9); spread = A2·max_spread (Eq. 10); p^{a,b} = p_r ± spread/2 (Eq. 11); max_bias = 0.05, max_spread = 0.1.
- Reward: ΔPnL_t = value_t − value_{t−Δt} (Eq. 12); dampened PnL DP_t = ΔPnL_t − max(0, η·ΔPnL_t) (Eq. 13); trading PnL TP_t = X_{t,v}·(p_{m,t} − X_{t,p}) (Eq. 14; X_{t,v} > 0 for buys); inventory punishment IP_t = ζ·Inv_t² (Eq. 15); hybrid R_t = DP_t + TP_t − IP_t (Eq. 16). η = 0.5, ζ = 0.01.
- Algorithms: Dueling DQN for discrete space (D-DQN); PPO for continuous (C-PPO). Other hyperparameters not given.
- Baselines: Inventory-based RL (Lim & Gorse; state = inventory, remaining time); LOB-based RL (Zhong et al.; bidSpeed, askSpeed, avgmidChangeFrac, invSign, cumPnL); Avellaneda–Stoikov r = s − qγσ²(T−t), δ^a + δ^b = γσ²(T−t) + (2/γ)ln(1 + γ/κ) (Eqs. 17–18); Random (random quotes within five levels); Fixed 1/2/3 (constant quoting at level 1, 2, 3).
- Metrics: ND-PnL (PnL / average spread, ×10^5); PnLMAP (PnL / MAP); Profit Ratio PR = PnL / total traded volume (×10^−4); Sharpe.

### Results (Table II; ND-PnL ×10^5, PnLMAP, PR ×10^−4, Sharpe)
- Ping An Bank: C-PPO 9.3±0.7, 117.2±3.8, 5.0±0.1, 12.3±0.8; D-DQN 7.0±1.7, 8.6±2.2, 3.5±0.2, 1.3±0.7; Inv-RL 0.3±0.1, 24.7±4.2, 4.3±0.9, 1.3±0.3; LOB-RL 1.1±0.5, 1.3±0.5, 2.8±1.4, 0.2±0.3; AS 0.49, 4.75, 4.22, 0.74; Random 0.39, 0.81, 0.93, −0.19; Fixed 1 2.63, 4.70, 1.28, −0.01; Fixed 2 0.97, 2.03, 9.97, 0.21; Fixed 3 0.25, 1.41, 21.58, 0.31.
- Wuliangye: C-PPO 19.8±1.8, 630.6±85.5, 2.8±0.5, 2.2±0.7; D-DQN 11.0±3.7, 28.4±12.8, 0.9±0.1, −0.5±0.1; Inv-RL 3.8±0.4, 70.2±23.0, 0.7±0.1, −1.3±0.2; LOB-RL 1.8±1.1, 6.8±5.0, 0.2±0.1, −0.7±0.3; AS 3.14, 19.61, 3.93, 0.17; Random 0.86, 3.33, 0.15, −0.81; Fixed 1 −3.12, −10.72, −0.12, −4.88; Fixed 2 7.66, 26.57, 2.36, 0.55; Fixed 3 3.84, 13.36, 3.89, 0.36.
- Hikvision: C-PPO 16.0±3.3, 313.6±25.9, 3.8±0.6, 7.1±0.5; D-DQN 11.7±6.8, 65.2±10.0, 10.1±3.3, 0.4±0.1; Inv-RL 1.4±0.1, 52.7±16.6, 2.4±0.4, 1.0±0.4; LOB-RL 1.9±0.9, 5.9±3.9, 0.7±0.4, −0.2±0.4; AS 1.57, 16.39, 8.10, 0.65; Random 2.76, 6.73, 1.75, 0.27; Fixed 1 1.43, 3.71, 0.24, −1.69; Fixed 2 4.49, 10.55, 6.38, 1.02; Fixed 3 1.62, 4.60, 10.53, 0.48.
- Observations in text: only C-PPO and AS keep positive Sharpe across all three stocks; best Fixed level differs by stock (level 1 for Ping An, level 2 for others); tighter quoting lowers PR but raises profitability.
- Table III (runtime ms per time step): Random 10.0; Fixed 10.9; AS 19.7; D-DQN infer 46.7, train 77.5; C-PPO infer 47.5, train 75.7. Average inter-event interval 60–150 ms.
- Latency experiment (Figure 2, Ping An): AS, Random, Fixed "suffer from latencies"; C-PPO and D-DQN "perform better"; best around latency ≈ 10 events (equal to pre-training horizon). Numerical values not in text.
- Table IV (ablation, Ping An; ND-PnL ×10^5, PnLMAP, PR ×10^−4, Sharpe): C-PPO 9.34, 117.18, 5.01, 12.34; w/o LOB state 0.15, 17.13, 10.66, 1.20; w/o Attn-LOB 0.58, 22.18, 11.15, 1.43; w/o Dynamic state 9.12, 112.52, 5.05, 13.32. D-DQN 6.98, 8.65, 3.54, 1.25; w/o LOB state 4.52, 6.60, 1.70, 2.71; w/o Attn-LOB 6.96, 7.83, 3.46, 1.31; w/o Dynamic state 6.38, 7.90, 3.95, 1.11.
- Figure 3: attention concentrates on most recent events; in fast markets also earlier events. Figure 4: C-PPO skews bid near mid when short; widens quotes in sharp sell-off.

### What a trading system needs
- Observables: 10-level book snapshots at every event (50-event window), event-classified order flow (market/limit/cancel, by side, volume and count) over 10 s/60 s/300 s, mid history for 5/10/30-minute RV and RSI, inventory, clock.
- Decision frequency: every LOB event (60–150 ms average spacing); quotes re-priced each event.
- Compute: Attn-LOB + MLP inference 46.7–47.5 ms per step on a Xeon E5-2650 v4 CPU (per Table III), i.e. a large fraction of the inter-event interval.
- Latency: robustness tested by delaying actions by a number of events; exchange/network latency otherwise not modelled.

### Limitations stated by authors
- Fills only when the historical opposite side crosses the agent's price (optimistic/pessimistic queue handling not modelled); zero transaction cost; agent impact ignored.
- Baselines "have a huge advantage in running time"; agent compute called "acceptable" relative to event spacing.
- Only three stocks, one month; pre-training on a single stock (noted to transfer out of sample but not quantified).
- Dynamic state contributes "not so much" in ablation.
