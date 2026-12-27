# Lifting every infinite subsequence to the expanded models

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

Use [26](26-independent-roots.md) and the sparse embeddings of [迭代 05](../iterations/05-sparse-iteration.md). Write $S=\langle v_i:i<\omega\rangle$. For infinite $A\subseteq\omega$, let $f$ enumerate $A$ increasingly, $\vec x_A=\langle x_{f(i)}:i<\omega\rangle$, $S_A=\langle v_{f(i)}:i<\omega\rangle$ and

$$
      M_A=G[\vec x_A]=L(X_A),\qquad Q_A=L(X_A,S_A),
      \qquad D_A=L(X,S_A).
$$

The two models adjoining $S_A$ have **different** bases. They should not be identified.

**Theorem.** There is an elementary map

$$
             \widehat\Pi_f:N\to Q_A
$$

restricting to $\Pi_f:M\to M_A$ and sending $S$ to $S_A$. It has the same ordinal action as $\Pi_f$, preserves $\lambda,\Theta,X_*$ and $k|\Theta$, and satisfies $\widehat\Pi_f\circ\widehat\Pi_g=\widehat\Pi_{f\circ g}$. Inside $Q_A$ the original generator has an image that acts on $L_\Theta(X_A)$. In particular $Q_A$ is the expanded witness model over $M_A$. Its witnesses need not extend to all of $L_\Theta(X)$.

## 1. Finite deletions

For a finite set of positions to omit apply the maps $h_j$ of 26 in increasing order of the skipped positions (smallest first). At each step restrict to the current model. The effect on the generator sequence is simply deletion of the appropriately indexed term, and the restriction on $M$ is the corresponding composition of the $J_j$.

Let $B_n=A\cup[n,\omega)$, so $B_0=\omega$. The actual stage at time $n$ is $D_{B_n}$. From stage $n$ to $n+1$ take the identity when $n\in A$ and otherwise $h_n|D_{B_n}$. By relativization to $X,S_{B_n}$ these are elementary maps into the specified next stages. In the latter case all omissions so far are below $n$, and $\sigma_n[B_n]=B_{n+1}$. The restrictions on $M$ are precisely the sparse system of iterate 05. All these finite maps are uniformly available in $N$, using the mixed ultrapowers.

## 2. The limit

Form the direct limit of the stages. The ordinal system is exactly the one for the direct limit of the ground models, well-founded by [迭代 05 §4](../iterations/05-sparse-iteration.md). This suffices for well-foundedness of the whole system by the rank function. The limit is set-like since the predecessors of any one representative can be taken from the countable union of its later images' elements. For a set parameter or an initial section of the resulting limit map this computation can be done in $N$ by taking the restricted systems on sufficiently large rank segments and collapsing. Equivalently, for the predecessors of one representative use the transitive closures of its successive images, with that image included. These form a set system whose quotient is downward closed in the full direct limit.

The transitive collapse restricted to the ground part is just the ground direct limit. Indeed every ground part is transitive and the embeddings preserve $M$, so the limit of the ground parts is predecessor closed. In particular the image of $X$ is $X_A$, and the image of $\vec x$ is $\vec x_A$. We used here that $A$ is infinite. The step using the ground direct limit would differ for finite $A$.

Inside the collapse, the image of $S$ is a sequence of elementary maps on $H_*$ with low codes $\vec x_A$, since $X_*$ and $\Theta$ have not moved. The relevant set-theoretic test of elementarity agrees with $N$ and all these graphs belong to $N$. The uniqueness in 26 §1 now gives exactly $S_A$. Since the collapse is transitive, has every ordinal and satisfies that it is constructible over these parameters, it equals $Q_A$. This proves the asserted lift, including the statement about the image of the proper witness by elementarity.

For composition, $\widehat\Pi_f$ acts on $X$ and on all its elements as $\Pi_f$, and it acts on $v_i$ by $v_i\mapsto v_{f(i)}$. It fixes all reals. Any two such compositions with the same final reindexing therefore agree on the ordinals, the base and the sequence of graphs. This suffices for the whole model, since the remaining parameters in the transitive closure of the graphs are in $P\subseteq M$. The composition law for the ground maps is in iterate 05.

## 3. Separation

If $A$ is coinfinite, $X_A\ne X$ by [迭代 05 §5](../iterations/05-sparse-iteration.md) and $Q_A\subsetneq D_A$. To see the strictness, $N$ has the same $V_{\lambda+1}$ as $M$, so the limit has $(V_{\lambda+1})^{Q_A}=X_A$ by elementarity. Also $M\cap Q_A$ contains $M_A$. This alone does not give the reverse inclusion. In particular the missing low codes and the missing higher graphs are two separate issues.
