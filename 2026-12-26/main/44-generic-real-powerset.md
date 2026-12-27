# 44. Generic elementary maps for the entire real powerset under regularity of Θ

> Working draft · [Series index](README.md) · [Results and scope](../README.md)

Working note. The single-parameter problem is the conjecture at the end of [Larson–Sargsyan–Wilson, Remark 9.6](https://arxiv.org/pdf/2502.20510#page=35). See [74](../determinacy/74-ground-real-transfer.md) and [75](../determinacy/75-generic-embedding.md) in the determinacy series for the one-real-set construction with the original assumptions. Here we consider the full powerset at once, with extra hypotheses. This is a candidate result for further audit.

## Statement

Let $W\models\mathrm{ZF}+\mathrm{DC}+\mathrm{AD}_{\mathbb R}$. Assume all its sets of reals are universally Baire in the sense of ordinal auxiliary trees for arbitrary set forcing, and $\Theta$ is regular. Write $R=\mathbb R^W,\ \Gamma=\mathcal P(R)^W$, and $M=L(\Gamma,R)^W$. For any set forcing extension $U$ of $W$, put

$$
 R_U=\mathbb R^U,\qquad
 \Gamma_U=\{(B^U)_x:B\in\mathcal P(R^2)^W,\ x\in R_U\},
 \qquad M_U=L(\Gamma_U,R_U).
$$

A subscript on a binary relation denotes a vertical section. The superscript $U$ uses its universally Baire interpretation. The definition of $\Gamma_U$ permits **new section parameters**. It is not assumed that it contains every real set in the extension.

For $W\subseteq U\subseteq U'$ given by two successive set forcings, there is in $U'$ an elementary map

$$
          j_{U,U'}: M_U\longrightarrow M_{U'}
$$

which sends $\Gamma_U$ to $\Gamma_{U'}$, fixes every real of $U$, and sends $(B^U)_x$ to $(B^{U'})_x$. The maps compose along any further forcing. They are classes defined with set parameters. Moreover

$$
             \mathcal P(R_U)^{M_U}=\Gamma_U.
$$

The last equality is an assertion about the inner model, including the new sections. It does not assert that all forcing extensions satisfy determinacy.

## Choice for families of sets indexed by reals in M

Every element of $M$ has a code consisting of an ordinal, finitely many reals, and finitely many elements of $\Gamma$. This follows from the usual finite definition trees for relative constructibility with transitive base. Finite real and real-set codes can be packed in a single real set. We have in $M$ a definable class surjection $d:\mathrm{Ord}\times\Gamma\to M$, with fixed default on invalid codes. The ground and $M$ have exactly the same reals and real sets. In particular real pairs, continuous reductions, strategies in games on reals and uniformizing functions between sets of reals are available in $M$.

Suppose $F\in M$ is a family of nonempty sets with domain $R$. In $M$ form the least ordinal $e(r)$ for which $d(e(r),B)\in F(r)$ for some $B\in\Gamma$. For this ordinal take the least Wadge rank $w(r)$ of such a $B$. We use the usual AD Wadge wellordering modulo duality, of length $\Theta$, and the strict rank comparison by continuous reduction. See [Caicedo et al., §2, Remark 2.1](https://arxiv.org/pdf/1205.4275#page=6) for the rank convention and the existence of sets of the requisite ranks. Wadge rank is absolute here since all real sets and reduction codes are the same.

The range of $w$ is bounded below $\Theta$. Otherwise its increasing enumeration would have order type $\Theta$, by regularity, and its inverse composed with $w$ would map $R$ onto $\Theta$. Fix $D\in\Gamma$ of strictly greater rank than all $w(r)$. Whenever $B$ has rank $w(r)$ it is a continuous preimage of $D$, by the Wadge lemma. Now the relation

$$
 (r,t)\quad\longmapsto\quad
 \text{$t$ codes a total continuous $h_t$ and }
 d(e(r),h_t^{-1}(D))\in F(r)
$$

is a real relation with nonempty sections. Uniformize it by real determinacy. The uniformizer, coded by a set of reals, belongs to $M$. This produces a choice function for $F$ in $M$. By fixed real pairing the same holds with any nonzero finite power of $R$ as domain.

This is the only use of regularity of $\Theta$ in the argument. Without it one cannot take the indicated bound for granted.

In fact the exact condition used is regularity in $M$. Both models compute the same $\Theta$, since a surjection from $R$ onto a nonempty ordinal is equivalent to a real prewellordering of that length. In $M$, choice for families of nonempty sets indexed by $R$ also implies that $\Theta$ is regular. Otherwise take a cofinal $w:R\to\Theta$, using a surjection onto $\operatorname{cf}(\Theta)$. Choose for each $r$ a real set of Wadge rank $w(r)$. These sections make up one binary real relation. Every section continuously reduces to that one relation, contradicting their unbounded ranks.

## A ground rank for an arbitrarily indexed mixed search tree

For every ground set $I$ and table $E_{ij}\subseteq R^2$, let the ground relation on $I\times R$ use $E_{ij}$ at the ordered pair of indices $(i,j)$. Suppose this relation is well-founded. It remains well-founded on $I\times R_U$ when we use $E_{ij}^U$ instead.

Indeed, in $W$ collect for each pair all minimum-rank pairs of trees witnessing the required universal Baire property for this forcing. This gives a set of possible labels without requiring a simultaneous choice. Form the tree seeking an infinite descending chain, recording each ground index as one full symbol and for every required comparison one such **entire pair of trees** as another symbol. Record in addition successive finite prefixes of all the real coordinates and of the positive branch certificates in the chosen trees. At depth $n$ use $n$ indices, $n-1$ comparison labels and prefixes of length $n$ for the real names and their certificates. Use synchronized finite prefixes for real pairs. The individual labels, once present, cannot change.

There is no branch in $W$ by the assumed well-foundedness. Ground DC gives a rank function for this tree on an arbitrary set of symbols. In $U$, if there were a nonempty subset of the mixed domain with no minimal member, take the tree of the displayed finite approximations obtained from actual finite descending sequences in that subset, with actual branch certificates for their comparisons. It is nonempty and has no terminal node. For any one approximation choose finite witnesses to its membership, extend by one predecessor in the subset, and use any one good ground tree pair for that last comparison. Its positive tree has the required certificate by the definition of the interpretation. This contradicts the rank function, without DC in $U$.

## The term model

Use as terms all $(f,x)$ with $f\in M$ a function on $R$, and $x\in R_U$. For any fixed formula $\varphi$ and ground functions $f_i$ define

$$
 D_{\varphi,\vec f}
   =\{\vec r\in R^k:M\models\varphi(f_0(r_0),\ldots,f_{k-1}(r_{k-1}))\}.
$$

This is in $M$, formula by formula. Give terms equality and membership by the interpretations in $U$ of the corresponding atomic real relations. As in [74 §2](../determinacy/74-ground-real-transfer.md), interpretation preserves all finite Boolean operations, coordinate substitutions and real projection. Briefly, ground real-valued functions remain total functions by using their coordinate partitions, coded by a single real relation and preserved by tree interpretation. A real existential quantifier is then handled by a ground real-valued uniformizer. In particular term equality is a congruence.

For each formula the resulting quotient satisfies exactly

$$
      \varphi([\vec f,\vec x])\quad\Longleftrightarrow\quad
                      \vec x\in D_{\varphi,\vec f}^U.              \tag{1}
$$

The only extra point is existential quantification over $M$. For each ground tuple where an existential instance holds, take the set of witnesses of least possible rank. Use $\{\varnothing\}$ elsewhere. By Replacement and the choice argument above, there is a single $h\in M$ picking a witness for every such tuple. The ground implication with that witness transfers to the new tuple by the real interpretation of the two truth sets, with the tuple encoded as one real argument of $h$. Conversely any witnessing term gives a ground implication from its truth set to the existential truth set with a dummy real coordinate. That implication also transfers. This proves (1) without any internal satisfaction predicate for $M$.

## Collapse and computation of the image

For any sufficiently large ordinal $\alpha$, restrict to the set $I_\alpha$ of functions of $M$ with domain $R$ and range in $V_\alpha^M$. The ground membership relation for these indices is well-founded, as witnessed by the ranks of the actual values. The mixed search lemma gives well-foundedness for these terms in $U$, hence also for their equality quotient by taking preimages of sets. Each such quotient is downward closed in the full quotient. Indeed, whenever $[g,y]\in[f,x]$ with $f\in I_\alpha$, replace $g$ by $g_0$ that takes value $\varnothing$ wherever $g$'s value is outside $V_\alpha^M$. The ground implication

$$
                 g(t)\in f(r)\ \Rightarrow\ g_0(t)=g(t)
$$

transfers to the new reals. Thus $[g_0,y]=[g,y]$ and $g_0\in I_\alpha$. By (1) the full quotient has extensionality, and the downward closed pieces are extensional too. Their transitive collapses therefore agree on overlaps.

The union $N_U$ is a transitive class and contains every ordinal, since the constant terms give an elementary map from $M$ into $N_U$. Old $\omega$ has its usual image and the term for the identity real function at $x$ is exactly $x$, as is seen by reading individual digits. Thus the constant term for $R$ collapses to $R_U$.

For each $B\subseteq R^2$ in the ground the function $r\mapsto B_r$ belongs to $M$. Its term at $x$ collapses to $(B^U)_x$ by testing membership on the identity terms. Conversely any term belonging to the image of $\Gamma$ can be represented by a function into $\Gamma$, changing its other values to $\varnothing$ as before. Such a function is coded by one ground binary real relation. Hence the image of $\Gamma$ is precisely $\Gamma_U$. Since $M$ satisfies $V=L(\Gamma,R)$ and $\Gamma=\mathcal P(R)$, elementarity and absoluteness of relative constructibility for transitive classes of full ordinal height give

$$
              N_U=L(\Gamma_U,R_U),\qquad
              \Gamma_U=\mathcal P(R_U)^{N_U}.
$$

For two extensions use the same ground indices and send every term in the earlier model to the very same term in the later one. Equation (1) and the coherence of the real interpretations at old arguments give well-definedness, elementarity and composition. Definability uses the ground sets $R,\Gamma$, the earlier and later real domains and their two real interpretation tables (sets by 74 §1). The old $M$ itself is recovered by relative constructibility from its old generators, with the same ordinal height. Each earlier set-sized collapse is absolute in the later extension. There is no need to define the original universe as a ground class.
