# Internal I0 with determinacy, relative to the stated inputs

> Working draft · [Series index](README.md) · [Results and scope](../README.md)
>
> The model input from *A canonical model of set theory* is conditional. See [the separate check](../cross-checks/i0/01-audit.md).

Assume ZFC and I0 at a limit $\lambda$ which is the supremum of the critical sequence. Use the basic model $K_0=L(B)$ of [10](10-canonical-transfer.md). No additional large cardinals above $\lambda$ are required for this argument. It uses the manuscript on the canonical model, Cramer's reflection and Schlutzenberg's theorem in the versions specified here. This is a conditional result, not a separate verification of the manuscript.

## Claim

There is an inner model $D$ with

$$
 D\models \mathrm{ZF}+\mathrm{DC}+\mathrm{AD}_{\mathbb R}
         +\mathrm{I0}(\lambda)
         +\exists k:V_{\lambda+2}\longrightarrow V_{\lambda+2}
           \text{ elementary, }\operatorname{crit}(k)<\lambda.
$$

The set map $k$ is the corresponding initial segment of a proper I0 witness in $D$. All ranks in this display are computed in $D$. Nothing asserts the existence of such a map on the full ambient rank in ZFC.

## Verification

1. Write $j=J|K_0$. The construction of $B$ is first-order over $M=L(V_{\lambda+1})$ from $\lambda$. Hence $j$ is an external elementary map on $K_0$ with the original critical point below $\lambda$. By [10](10-canonical-transfer.md), $V_{\lambda+1}^{K_0}=B$ and $j|V_\lambda^{K_0}\in B$.
2. These are exactly the requirements of a relevant triple $(K_0,\lambda,j)$ in [Schlutzenberg, Definition 2.5](https://arxiv.org/pdf/2006.01077#page=7). In particular there is no requirement that $V_{\lambda+1}^{K_0}=V_{\lambda+1}$ of the surrounding universe. By Proposition 3.5 replace $j$ by the proper part $j_0$, agreeing on the indicated low ranks. Set $k=j_0|V_{\lambda+2}^{K_0}$.
3. [Theorem 4.2 and Corollary 4.3(1)](https://arxiv.org/pdf/2006.01077#page=20) give $D=K_0[k]$ with $V_{\lambda+2}^{D}=V_{\lambda+2}^{K_0}$, the internal proper I0 witness and the internal elementary self-map $k$. All plays, payoff sets and strategies for games on the reals still lie in the unchanged lower part. Thus $\mathrm{AD}_{\mathbb R}$ is preserved.
4. For DC we **do not** appeal to Corollary 4.3(2), whose extra hypothesis on the ambient rank would fail here. Each countable sequence of elements of $B$ from the outer universe belongs to $K_0$ by the coding in [10](10-canonical-transfer.md). In $D$ each nonempty set is a surjective image of $\gamma\times B$ for some ordinal $\gamma$. Indeed the hierarchy is built from the transitive base $B$ and a single predicate $k$ on constructible objects. Equivalently use $K_0[j_0|\Theta_B]$ with a set of ordinals as predicate, as in the proof of Theorem 4.2. Evaluate the finite definition codes with the ordinal indices and finite tuples from $B$, using a default for non-codes. For a set of outputs a common ordinal bound suffices. Given a total relation on a nonempty set, pull it back to these coordinates. In the outer universe construct a sequence of related pairs, at each stage requiring the least ordinal coordinate permitting some next pair. The sequence of second coordinates is in $D$. With it as parameter the first coordinates are recovered by recursion in $D$ using the same least-ordinal rule, which is absolute since $B$ and the relation are unchanged. This proves DC.

One may now invoke the reverse consistency implication stated in [Goldberg, Theorem 6.20](https://arxiv.org/pdf/2006.01084#page=55). Its premise already follows by forgetting determinacy and the proper class witness, retaining $\mathrm{ZF}+\mathrm{DC}$ and the internal rank self-map. With that published comparison as an input the displayed theory is equiconsistent with ZFC + I0. The source gives a proof sketch for the reverse implication. The forward argument above is independent of that reverse implication.

This claim does not give a proper elementary self-map of $D$ into itself. The I0 embedding acts on the inner model $L(V_{\lambda+1}^D)$, and the set embedding acts on a rank. The transfer of a measure on countable subsets of $W$ to $D$ would require more than the preservation of the reals. The auxiliary model $K$ with the club predicate in [10](10-canonical-transfer.md) was not used in steps 1–4.
