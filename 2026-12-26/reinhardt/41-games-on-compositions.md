# 41. Games on finite strings of root actions

> Working draft · [Series index](README.md) · [Results and scope](../README.md)

Assume ZFR. Use [36](36-locally-checked-prefix-tree.md), [37](37-pruning-and-simultaneous-reflection.md) and [40](40-transporting-the-hod-codes.md). As before $M=\mathrm{HOD}_{q,s}$, $H=\mathrm{HOD}_A$, $a=A|\mu$, $U$ is the locally checked tree and $L=L(U)$ its final pruning by arbitrarily long extensions.

We construct a further tree $G\in M$, with all true nodes and arbitrarily long extensions at each of its nodes. For $t\in G$ and each sufficiently high witness $B_t$ we have

$$
\begin{split}
       B_t(L)|r_t&=A(L)|r_t,\\
       B_t(a)\cap(r_t\times r_t)&\subseteq A(G).
\end{split}                                                        \tag{1}
$$

Here a graph is identified with its set of pairs. In particular the first input with an alternative below the true value in $G$ is **strictly later** than the corresponding input in $L$. The first line of (1) concerns $L$. We do not have it for $G$ itself.

## Local actions at successive levels

Use superscript $[i]$ for ordinary $A^i$-images of sets, and $A_i$ for the $i$-th self-application shift, so $A_0=A,\ A_1=q$. We have at level $i$ the family $W^{[i]}$, the tree $T^{[i]}$ of all its nodes, the square $A_{i+1}$, and the sets $\mathcal C_k^{[i]}$ of finite-arity relations from the corresponding model of 40. If $v$ is a node of $T^{[i]}$, use the level $i$ version of $r_v$ and of the local operation $Z\mapsto B_v(Z)|r_v$ from 36, with the coding tables there taken for all finite arities. These operations are defined even on the original tree $T^{[i]}$, before imposing the local equality test defining $U^{[i]}$.

For $b\in W^{[i]}$ this local operation on the graph of $b$ is well-defined independently of the witness at $v$. Indeed every bounded piece of that graph has an ordinal definition with the low tag at this level, using the endpoint $b(\rho)$ to recover the whole prefix through $\rho$ by the partial surjections. Thus (2) in 36 applies to $b\cap\rho^2$, even if the full graph is outside the indicated inner model. Every sufficiently high witness at $v$ sends $b$ to a member of $W^{[i+1]}$, by 33. In particular, every pair in the local image is a legitimate next-level node. All these local readings are preserved on extensions when restricted to the old bound. For a binary relation on ordinals in $\mathcal C_2^{[i]}$ we have the same local reading property.

The necessary sequence of parameters for all these operations is definable from $q,s$ and ordinals. The data at level zero were so defined in 36 and 40. Each finite list of the level-one images is definable with $q$, by expanded-language transport of their definitions with $A$, allowing ordinal parameters. Higher images of these same sets are obtained by ordinary iteration of $q$, since $q\circ A=A\circ A$. The local operations can be implemented by their coding tables, without choosing high witnesses as part of the game.

## The games

Start at a node $t$ of an allowed subtree $Y\subseteq L$. Fix in advance a natural number $n$, a finite tuple

$$
              b_i\in W^{[i]}\quad(i<n)
$$

and a wellordering $R\in\mathcal C_{2k}^{[n]}$ of a subset of the finite Cartesian power $\mu^k$, $1\le k<\omega$. Only the relation in the last parameter must be a wellordering. No general assumption of wellorderability of the families $W^{[i]}$ is made.

At the current board node $v=v_0$, the challenger may present a tuple $x$ by supplying a finite list of nodes $v_1,\ldots,v_n$ such that

$$
 v_{i+1}\in B_{v_i}(b_i)|r_{v_i}\quad(i<n),\qquad
 x\in (r_{v_n})^k.
$$

For comparisons we use the relation $B_{v_n}(R)|r_{v_n}$. Equivalently one may code wellordered domains by reflexive orders and use strict comparison between distinct elements. Require $x$ to belong to the coded domain. For $n=0$ there are no additional nodes.

After an initial presentation, play proceeds as follows.

1. The challenger requests an arbitrary input bound below $\mu$. The responder extends the board in $Y$ through that bound.
2. A second such request and response are made, with the bound chosen after the first response.
3. The challenger has to present a strictly smaller tuple **in the displayed transported order**, using a list extending the preceding list coordinate by coordinate. The board is now the last response.

Repetitions of nodes are allowed for extensions if the bound permits them. Play then repeats these three steps. The responder wins when the challenger cannot continue. A missed response is a loss for the responder. The responder is required to have a strategy with a well-founded tree of complete rounds, allowing all legal challenger moves. This formulation avoids any appeal to determinacy or to dependent choice. For fixed parameters the finite moves are coded by ordinals, so an infinite play consistent with the strategy in particular precludes well-foundedness.

Let $F(Y)$ consist of the nodes of $Y$ admitting arbitrarily long extensions in $Y$ and satisfying the following requirement at every prefix of the node, including itself. For every choice of the parameters and every legal initial presentation at that prefix, the responder has a winning strategy in $Y$. The separate extension requirement is also imposed at all those prefixes. Then $F$ is monotone and returns a subtree. A strategy allowed in a smaller board is still valid in a larger one since the board is extended by the responder alone.

Take $G$ to be the largest postfixed subtree of $L$ for $F$. This exists by union of all postfixed subtrees, a set construction. Everything in the definition can be evaluated in the ambient universe with the parameters just described. In particular $G$ is an ordinal relation definable from $q,s$ and ordinals, so $G\in M$. We did not evaluate a quantifier over full elements of $W$ in $M$.

The true branch itself is postfixed. At every request answer along it. For each fixed tuple of challenger parameters, the first auxiliary node is always on the **same** graph $A(b_0)$. Every subsequent auxiliary node likewise lies on a single graph throughout the play. To justify this recursively, choose a sufficiently high witness for that full graph at its level, use 33 to send the next parameter to a full graph at the next level, and use 36 for the independence of all the bounded readings. There are just finitely many choices for the given tuple. At the last level the order used is a restriction of one fixed actual wellordering, so the successive strict decreases certify well-foundedness of the response tree. This proves $a\subseteq G$.

## A reverse comparison by a challenge with no auxiliary nodes

For $t\in G$, the forward inclusion for $L$ in (1) follows from 37. Suppose the reverse fails at a node $x\in A(L)|r_t$. By 36 the node belongs to $B_t(U)$, and by assumption it is discarded by the pruning there.

In $M$ order the discarded nodes of $U$ by their discard indices, breaking ties by a fixed ordinal ordering of pairs. This is an order $R\in\mathcal C_4$. Its domain consists of pairs, so no closure assumption on $r_t$ for a pairing function is needed.

The challenger starts with $x$, with $n=0$. At every current board $v$ the current $x$ lies in $A(L)|r_v$ and in the discarded part of $B_v(U)$. For all discarded nodes of $U$ bounded by $r_v$, bound their least killing inputs by one $m<\mu$ in $M$, as in 37. The challenger requests an extension through $m+1$. After the response the killing input for $x$ in the transported table is within the new bound. The assertion of discard and the graph of the killing-input function are both stable on bounded coordinates by 36.

Now take in $A(L)$ an extension $x'$ of $x$ through the frozen killing input. Use the second request to cover both coordinates of $x'$. By 36 the node $x'$ belongs to the transported $U$. By the killing-input property it is discarded at a strictly lower index. The challenger decreases to $x'$ and repeats. All choices of ordinal tuples may be made least in a fixed wellordering. This contradicts the required well-foundedness. Hence the first line of (1) holds.

## Moving a whole game one level down the tuple

Let $Z$ be the union over $t\in G$ of the relations $B_t(a)|r_t$. It is a subtree of $A(L)$, since $a\subseteq L$, the local readings are stable on extensions and 37 gives the forward inclusion. We show that it is postfixed for the target game operator. That suffices since $A(G)$ is the largest such subtree.

Take $w=(\gamma,z)\in B_t(a)|r_t$. It has arbitrarily long extensions in $Z$. Indeed, given $\xi>\gamma$, extend $t$ in $G$ to a node $v$ through an input greater than $\xi,A(\xi)$. Then

$$
        B_v(a)(\xi)\le B_v(a)(B_v(\xi))=B_v(A(\xi))<r_v.
$$

This gives the required extension on the graph $B_v(a)$. Prefixes of $w$ are also available in the same local graph.

Fix any target challenge at $w$. In the source game at $t$, prepend **the single fixed parameter** $a\in W$ to the tuple of roots. Prepend $w$ to the initial list of auxiliary nodes. The order parameter, the remaining auxiliary nodes and the tuple being tested are unchanged. This is a legal source challenge.

Use the winning source strategy. For a target request at $\xi$, raise that bound if necessary past the input of the current target node, and ask the source strategy for a response above both $\xi$ and $A(\xi)$. The displayed calculation produces a target response in $Z$ at the requested input or above it. Each response extends the previous one by local consistency. Use this procedure separately for each of the two requests in a round. When the target challenger gives the new comparison, prepend the latest target board node to the list, making a legal comparison in the source game. Every complete target round has thus given one complete source round. The source strategy's well-foundedness transfers to the simulated strategy by this extension-preserving map on histories. This argument works separately for every fixed choice of the challenge parameters. It proves $Z\subseteq A(G)$, as required.

## A strict change of the first lower alternative

Let $\delta_Y$ be the first input with a lower alternative to $a$ in $Y$, for $Y=L,G$. Both exist by [03](03-one-step-obstruction.md). The minimum calculation in 37 gives $m=A(\delta_L)$ as the least larger output of a disagreement in $L$. Assume $\delta_G=\delta_L=\delta$, and let $p=(\delta,K)$ be the lower node in $G$ there. It agrees with $a$ below $\delta$.

Extend $p$ through $m$ in $G$ to a node $v$. Then $B_v(a)$ agrees with $q|\mu$ below $K$ and at $K$ takes the value $B_v(m)>q(K)$, visible below $r_v$. By the second line of (1) this first higher alternative belongs to $A(G)$. By elementarity there is a first higher alternative $w=(\xi,y)$ to $a$ in $G$ at $\xi<\delta$. Its output satisfies $y>q(m)$ by the minimum and orbit-separation calculation in 36. Since $a$ is minimal below $\delta$ in $L$, $B_w(a)$ is minimal below $y=B_w(\xi)$ in $B_w(L)$. There it agrees with $q|\mu$. This contradicts the first line of (1), because $A(L)$ has an alternative below $q(m)$ at $m<y$. Thus

$$
                           \delta_L<\delta_G.
$$

The argument gives a strict change even after the ordinary pruning has stabilized. It has not given equality on $G$ in place of $L$, nor a contradiction from ZFR.
