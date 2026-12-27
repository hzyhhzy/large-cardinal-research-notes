# Simultaneous extension to arbitrarily high ranks

> Working draft · [Series index](README.md) · [Results and scope](../README.md)

This note uses the family action of [06](06-action-and-obstructions.md). The finite-mark argument is adapted from [the earlier working note on unselected tails](../../2026-12-25/main/85-unselected-tails.zh-CN.md). We give the single-mark proof in full. The underlying axiom is still hypothetical.

## Main conditional consequence

Suppose $\mathsf L(\theta)$. Let $A\subseteq V_\theta$ be arbitrary and write $E_A$ for the set of elementary self-maps of $(V_\theta,\in,A)$, allowing the identity. There exists $u\in E_A$ such that **the entire collection**

$$
 \{u\cdot t:t\in E_A\}
$$

has joint extensions at arbitrarily high limit ranks $V_\gamma$. At each such height there is a single injective operation $t\mapsto t^*$ satisfying

$$
 \begin{aligned}
 t^*&: V_\gamma\longrightarrow V_\gamma\quad\text{elementary},\\
 t^*(\theta)&=\theta,\qquad t^*(A)=A,\qquad
                t^*\restriction V_\theta=u\cdot t,\\
 (s\circ t)^*&=s^*\circ t^*,\qquad (s\cdot t)^*=s^*\cdot t^* .
 \end{aligned}
$$

For closure under application one can argue inside a closed rank as follows. Each bounded restriction of $s\cdot t$ to height $s(\xi)$ equals $s(t\restriction V_\xi)$. For any fixed formula and subformulas take $\xi$ in the reflection club for $A$ with $t(\xi)=\xi$, available cofinally by alternating club closure and $t$-closure at an $\omega$-limit. The restriction of $t$ at $\xi$ is elementary there by relativization. Hence the corresponding restriction of $s\cdot t$ at $s(\xi)$ is elementary too. Since $s$ preserves $A$, the reflected formulas at $\xi$ also reflect at $s(\xi)$. This gives elementarity for the full domain. Preservation of composition and application by left action is checked on bounded restrictions using $(v\cdot t)\circ v=v\circ t$.

In particular one common critical point occurs with first jumps cofinal in $\theta$ among the jointly extended maps. Indeed if $\nu$ is a common critical point for a cofinal-jump family of $E_A$, the new critical point is $u(\nu)$ and the first jumps are $u(t(\nu))$. These are cofinal. The joint operation on the family does not supply a selection of an embedding for each jump.

## The finite-composition argument

Take one high witness of note 05 for $A$ and consider the set $\mathcal E=\{\widehat t:t\in E_A\}$ on $V_\gamma$. We choose the target above $\theta+\omega\cdot 3$. For $q\in\mathcal E$ set

$$
 a=\theta+1,\qquad S_q=\{\xi<a:q(\xi)>\xi\},\qquad
 F_q(X)=q(X)\cap a\quad(X\subseteq a).
$$

Let $H$ be the set of pairs $(F_q,S_q)$. For a finite nonempty word $w=(h_0,\ldots,h_m)$ in these pairs put

$$
 E(w)=F_0(F_1(\cdots F_{m-1}(S_m)\cdots)).
$$

If $q_i$ realizes $h_i$ and $v=q_0\circ\cdots\circ q_{m-1}$, then $E(w)$ is the set of ordinals below $a$ moved by $v\cdot q_m$. At each stage truncation is harmless because $q(Y\cap a)\cap a=q(Y)\cap a$ for any needed set of ordinals $Y$.

For arbitrary such $a,H$ let $D(a,H)$ consist of $\xi<a$ supporting a tree of finite words on $H$ with the empty word, closed under initial segments, having no terminal node and satisfying $\xi\in E(w)$ for every nonempty node. This definition only quantifies over sets of bounded excess rank, and so is accurate in $V_\gamma$ for the present $a,H$. Suppose it contains a least ordinal $\xi$. Choose a witnessing tree, a first letter from that tree, and a single $q$ realizing this letter. Then $q(\xi)>\xi$. Map the suffix tree following that letter by sending each word $w$ to $q(w)$. This gives a tree on $q(H)$ with no terminal node. It belongs to $V_\gamma$, since its rank has the same finite or countable padding above $q(a)$ supplied by elementarity. For each nonempty such $w$ the condition on the longer word implies

$$
      \xi\in q(E(w))=E(q(w))
$$

in the new parameters $q(a),q(H)$. Thus $\xi\in D(q(a),q(H))$ in $V_\gamma$, but elementarity gives least member $q(\xi)>\xi$. This is impossible. No choice along an infinite path is used.

It follows that some finite composition $v'$ of members of $\mathcal E$ makes $(v'\cdot q)(\theta)=\theta$ for all $q\in\mathcal E$. Otherwise all the words whose successive final moves affect $\theta$ would form a tree just ruled out. Taking finitely many preimages gives $v'=\widehat v$ with $v\in E_A$. Set

$$
       t^*=\widehat{\,v\cdot t\,},\qquad u=j\circ v .
$$

The theorem now follows by note 06. In particular the image preserves $\widehat A$ as a predicate, and fixes $\theta$, so it fixes the actual set $A=\widehat A\cap V_\theta$. Injectivity follows by testing the actions on actual image points. The same $u$ works at unboundedly many heights, since otherwise Replacement over the set $E_A$ would bound all the successful target heights.

## A restriction on the possible moving patterns

Take the original sample colour to code both $A$ and the diagram of $(V_{\theta+1},\in,\theta,A)$ on all parameters in $V_\theta$. The self-embedding $j$ preserves these data. Write $C_A$ for the critical points of nonidentity members of $E_A$. Its membership and the relation “$c$ is isolated from below in $C_A$” are expressible over this diagram. In particular one can describe elementarity by a coded satisfaction relation for $(V_\theta,\in,A)$, a subset of $V_\theta$. Let isolated mean $\sup(C_A\cap c)<c$, including the first point.

If $t\in E_A$ has isolated critical point $c$, then $\widehat t(\theta)>\theta$. Indeed otherwise $\widehat t$ fixes $\theta,A$ and restricts to an elementary map of the displayed high structure. Its critical point is $j(c)$, isolated in $C_A$ by preservation of the diagram. Let $\zeta=\sup(C_A\cap j(c))$. This $\zeta$ is fixed because it is below the critical point. But $j(c)$ is then the least member of $C_A$ strictly above $\zeta$, a contradiction.

In the preceding finite-composition proof one may still use $\mathcal E=\{\widehat t:t\in E_A\}$ with this stronger initial colour. Consequently $v[C_A]$ consists entirely of nonisolated points of $C_A$. In particular $v$ cannot be the identity and its critical point is the least member of $C_A$. This is a restriction on $v$, without an assumption that $v$ itself preserves the diagram. It would be erroneous to grant the latter preservation merely because $j$ preserves the diagram.
