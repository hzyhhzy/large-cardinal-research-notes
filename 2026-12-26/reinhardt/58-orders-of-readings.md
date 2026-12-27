# 58. The ordinal order coded by a single trace

> Working draft · [Series index](README.md) · [Results and scope](../README.md)

Use the paired family of [49](49-paired-seeds-and-true-tables.md) in the pure version of [51](51-independent-descriptions.md). Fix $x,y,\mathcal W,\eta,\Pi$ and $c=m(x)$. Write $D=\mathrm{OD}_{\mathcal F}$. The prediction in 49 (1) includes all the dictionaries below, fixed $D$-sets independent of the chosen witness. Take an actual high witness $e$ with these predictions, $C=e(c)>\eta+\omega$, and $H=H_e$. No contradiction is claimed.

## 1. Functions have labels too

For $a\in V_C$ let

$$
 N(a)=\{e(f)(x,a): f\in D,\ f:x\times V_\lambda\to\lambda,\
                                      e(f)(x,a)<C\}.
$$

This set of ordinals includes every $\xi<\eta$ by 49 (2), and $\eta$ itself by the prediction. Use the graph test

$$
 G_f=\{(v,(s,t))\in Y:(v,s)\in Y,\ t=f(v,s)\}.
$$

For each label $\xi<\eta$ of such a graph select the first function $f_\xi$ in the $D$-order whose graph has that label. Write $J\subseteq\eta$ for their indices. If $e(f)(x,a)=b<C$, the seed $(x,(a,b))$ is permitted in 49. A graph with the same label as $G_f$ passes at this seed and hence gives the very same $b$. Consequently

$$
     N(a)=\{e(f_\xi)(x,a):\xi\in J,\ e(f_\xi)(x,a)<C\}.
     \tag{1}
$$

For each $\xi,\zeta\in J$ record the indices in $\Pi$ of the labels of

$$
 \{(v,s):f_\xi(v,s)<c\},\qquad
 \{(v,s):f_\xi(v,s)<f_\zeta(v,s)\}.
 \tag{2}
$$

Predict the resulting dictionaries and $J,\eta$. From $T=H(a)$ and these dictionaries recover a set $J_T\subseteq J$ and a strict comparison on it. At this $T$ the comparison orders the values in (1), restricted to the indices giving values below $C$. The quotient by equality of values is well-ordered. Thus one can recover

$$
                         \delta(T)=\operatorname{otp}N(a)
$$

and the order index of each representative, even though the actual range $N(a)$ need not be recovered. Use a default outside well-ordered quotients.

In particular $\delta(T)<\theta=|\eta|^+$, where the successor is computed in the ambient universe. The quotient has canonical representatives by least ordinal index. Also $\theta<C$: the critical point $C$ of $e(d)$ cannot be the surjective image of any $V_\gamma$ with $\gamma<C$, by 49 §4. Code well-orders on subsets of $\eta$ in $V_{\eta+\omega}$.

## 2. Adding the trace as a seed raises the order type

At the new seed $T=H(a)$, the entire order of §1 can be calculated from the prediction and $T$. Substitute at the source the relevant components of $F_x(v)$ for the dictionaries and their parameters, taking zero on malformed data or outputs outside $\lambda$. In addition to the whole order type one can read off the order index of **each** representative, using its own reading from 49 (2). Therefore

$$
             \delta(H(a))+1\subseteq N(H(a)),\qquad
             \delta(H(H(a)))>\delta(H(a)).
             \tag{3}
$$

An ordinal denotes its set of predecessors here. No simultaneous availability of the reading functions at their original indices is used.

For a tuple $(a,H(a))$ the new ordinal readings also contain $N(a)$, by projection. One can take arbitrary finite iterations and put the whole countable sequence in the next seed. The latter step uses regularity of $C$ and a given sequence defined by recursion. It gives no reason for an arbitrary transfinite sequence of profiles to be read at all of its original indices.

The bound $\theta$ is sharp:

$$
              \sup_{a\in V_C}\delta(H(a))=\theta .
$$

Indeed for each $\alpha<\theta$ take as $a$ a well-order of a subset of $\eta$ of type $\alpha$. The order index of each element of this well-order can be read at the seed, using its own ordinal reading as before. No simultaneous choices of the well-orders are needed. Thus for $A$ the shortest covering table of 49, the order types decoded from its values have supremum exactly $\theta$.

## 3. The height of a covering table and unchanged early positions

Write $A=H|V_r$. For any $B\subseteq\eta$, using the additional seed $(B,A)$ one obtains $(B,b)\in V_r$ with the same trace, where $b$ is a proper true prefix. Indeed the two components are recognized by tests. Each bit of $B$ is read individually and hence preserved, and the second component has the trace of $A$ by composition with projection in every test. This extra-seed argument is due to the main series. It works also with a binary relation on $\eta$, using a separate test for each pair of positions.

Consequently $r>\theta$. If $r<\theta$, supply a well-order of a subset of $\eta$ of type $r$ as the first component. The equality of the second component's domain height with this order type transfers, which is impossible. If $r=\theta$, use directly the test that the table's height equals the Hartogs number of $\eta$. This is a calculation available from the prediction with no extra seed. Thus every $b$ with $H(b)=H(A)$ also has domain height greater than $\theta$ when it is a proper true prefix.

For a true prefix $t$, enumerate in order of first appearance the different values

$$
          t(t|V_\alpha)\quad(t|V_\alpha\in\operatorname{dom}t).
$$

Write $s_t$ for this sequence, $h(t)$ for its length. If $b$ is a proper true prefix of $A$, then $s_b$ is an initial segment of $s_A$. If $b$ has the least domain height such that $H(b)=H(A)$, this initial segment is proper since $H(b)$ first appears there as a value of $A$ on a true prefix.

If $H(b)=H(A)$ then the order isomorphism from $N(b)$ to $N(A)$ given by the common quotient of §1 fixes every member of $N(b)$ below $h(b)$. For $\beta=e(f_\xi)(x,b)<h(b)$, the corresponding value $\beta'=e(f_\xi)(x,A)$ is below $h(A)$ by the transferred comparison. Each bit of $s_b(\beta)$ equals the corresponding bit of $s_A(\beta')$, by the individual tests using that same function and the particular reading of the bit index. Since $s_b$ is an initial segment and $s_A$ has no repetitions, $\beta'=\beta$. The two $h$-values belong to the corresponding ordinal sets and correspond under the isomorphism, by the source function calculating the length, with defaults where needed. Hence

$$
                  N(b)\cap h(b)=N(A)\cap h(A).
$$

If $h(b)<h(A)$, this leaves a gap on the right. In particular $h(b)$ is missing from $N(A)$. The argument does not show that every ordinal below $h(A)$ is in $N(A)$.
