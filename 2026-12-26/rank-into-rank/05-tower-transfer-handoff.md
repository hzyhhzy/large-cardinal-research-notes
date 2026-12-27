# Tower transfer and remaining obstacles

> Working draft · [Series index](README.md) · [Results and scope](../README.md)

These are exploratory reductions for the [seed-cut test](04-seed-cuts.md). They do not refute I1.

## 1. A stronger cylinder test

Use $Z^\eta(b,x,U)$ from the preceding note. Write $M_U$ for the transitive ultrapower and $r_n=k_n\circ j_U$ for any witnesses for all the tests with common $U$. Write

$$
 H_U=M_U\cap\mathcal P(\mathcal P(V_b)).
$$

Assume the seed $x$ includes $b$. Then $b$ is in the range of each $k_n$, with a common preimage. Each $k_n$ fixes $b$ and all of $V_b$. It also fixes every subset of $V_b$, as $A=j_U(A)\cap V_b$ for such a subset. Consequently each $k_n$ fixes $H_U$ pointwise. Each of the $k_n$ identifies the structure on $H_U$ with an elementary substructure of the one on $\mathcal P^2(V_b)$. For any given finite list of predicates $Z^\eta_i(b,x,\cdot)$, a sufficiently large $n$ also preserves every predicate in the list. Thus the elementary-substructure assertion works for the countable language with these separate predicates. Their simultaneous intersection in $M_U$ is exactly the restriction of the external intersection to $H_U$. One cannot infer elementarity in the language with the intersection predicate included.

For a true trace the situation is stronger. The same $r$ transfers every $Z_i$, so the intersection predicate can also be included. In particular, since $U$ itself satisfies $Z^\eta$, some $W\in H_U$ does too. For each $W\in H_U$ the low ultrapower $H_W$ is computed correctly in $M_U$, since all functions $V_b\to V_b$ are in $M_U$ and these suffice to compute the transitive collapse below $j_W(b)$. Iterating the inference would require the stronger correctness at $W$. Mere common-seed membership in $Z^\eta$ has not supplied that.

There is a counting obstruction to the natural diagonal strategy. For $F_b$ an arbitrary low table with values in $\mathcal P^2(V_a)$ at lower starts $a<b$, the value $d_U=r_n(F_b)(b,x)$ is independent of $n$. In fact it lies in $H_U$. Choosing $F_\eta(b,x)$ different from every $d_U$ would contradict the true-trace transfer if the table were uniformly transported. The obvious count gives $2^{2^b}$ many possible values and the same upper bound on the number of measures. A missing member of the union of the $H_U$ cannot be presumed by a general argument. Compare [Habič and Honzík on local capturing](https://www1.cuni.cz/~honzikr/papers/capturing.pdf), especially pp. 2–5.

## 2. A tower over one cut

At an opening height $\eta$ with starting point $b$ and challenge cut $\chi<\eta$, fix an initial seed $x_0$ encoding $b,\chi$ and the countable set of all data needed through $\chi$ as in the preceding note. Include the lower $Z_i^b$ arrays themselves. Define larger seeds by

$$
 x_{i+1}=(x_i,U_i).
$$

The builder chooses $U_i$ with $Z^\eta(b,x_i,U_i)$ projecting to $U_{i-1}$ by the tuple projection when $i>0$. The true trace $r$ provides a coherent tower for each $\chi$. Its direct limit is well-founded because it factors into the common target via the actual seeds.

More generally suppose a builder has made these choices through stage $m$. Any $r_n$ realizing $U_m$ correctly identifies all earlier tests for $U_i$ in its image of the lower data. Indeed the parameters $x_i,U_i$ are available as projections of $x_m$, which is checked against each sufficiently elementary witness separately. The tests at each finite index have the same truth value throughout the family by the common measure. All actual previous candidates are therefore present in the internally computed tower tree. The final $U_m$ need not be there. Every $U_i$ for $i<m$ belongs to $H_{U_m}$. In particular the projection sequence is Mitchell increasing.

One hope was to require an infinite branch in the tower tree and to use internal tree ranks to force an image to recognize an infinite branch. The ranks along an actual branch decrease after applying the relevant direct-system embeddings if each image tree is well-founded. Nothing in the bare rule justifies well-foundedness of that limit. Requiring coherent assignments of actual ordinals to the represented ranks runs into a problem with the size of the alphabet. If the labels range below $\tau$, the enlarged tree can have rank above $\tau$. If a displayed label measures the **preceding** node, a descending chain bounds the root by $\tau$, including equality. Adding a special label for equality may reproduce the issue at the next node. Encoding an entire seed hull by smaller ordinal labels $z_i$ that must occur in the next seed is dangerous. If some real $\beta$ in a hull satisfies $z_i(\beta)<\beta$ and the next hull contains that smaller ordinal, iteration produces a real descending sequence.

For a finite analogue let $F_\eta$ be a natural upper bound on allowed finite certificate lengths if bounded and 0 otherwise. Demand a certificate of length $m$ longer than $r(F_b)(b,\chi)+1$, whose natural value is determined by the first seed projection. A true trace can supply arbitrarily long such certificates. In the image at the last seed one sees only the first $m-1$ steps. They may fail the same strict length test by one.

## 3. A two-player version

A live alternative replaces the rank labels by an adversary trying to exhibit an ill-founded limit. At stage $i$ the builder chooses $U_i$ as above. The adversary plays a code $g_i$ of small rank. When the next $U_{i+1}$ is available this code must evaluate to some $f_i:V_b\to b$ such that the classes $[f_i]_{U_i}$ strictly descend along the projection embeddings. The builder loses if stuck or if the adversary supplies a legal infinite descent. Otherwise the builder wins. A genuine trace wins by the common factor. For fixed $b,\eta,\chi$ the open game is determined.

The intended transfer supposes every attempted image sees a winning adversary. Combine the internal adversary strategies by lower parameters into one table. Use the current $U_{i+1}$ to read in its ultrapower the internal answer after the previous $U_i$. The required input is present because $x_{i+1}$ contains $U_i$. The answers should stabilize when further projections are used, provided codes are at most members of $\mathcal P^2(V_b)$. As in the [bounded game](02-bounded-tail-game.md), the most recent raw answer need not yet satisfy its check. At later stages the preceding answers do. One may attempt to add one pointwise to each raw answer and clip it, in the relevant ultrapower order, at the transported predecessor of the preceding actual answer.

The critical open problem is the first cap and possible cycles of the interpreter. Unbounded pointwise successor on $b$ cannot simply be assigned a fixed point. Adding the endpoint $b$ causes ordinal equality at the top. Demanding well-founded code calls instead needs a uniform bound on the call budgets of all possible internal strategies. The previous upper-cap difficulty has changed scale but remains. A second issue is that the strategy table for all lower challenge cuts may need an additional rank bound or a local parameter. These details are not established.

An alternative to this section is to use the unmodified tower and require well-foundedness only on the ordinal rank functions needed in the transfer. The difficulty is to ensure that this more restrictive property itself transfers when the image only knows the preceding seeds.
