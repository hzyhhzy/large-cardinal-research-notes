# Mixed ultrapowers of expanded models

> Working draft · [Series index](README.md) · [Results and scope](../README.md)

Use [22](22-intersection.md) and [24](24-cones.md). In this note $N=N(v)=L(X,v)$, $v$ is the set-sized witness on $H=L_\Theta(X)$, and $u$ is **any** witness belonging to $N$. Use a dot for application of maps. Put $a=u|V_\lambda$, using a flat code in $X$. Write $C(v)$ for the set of low codes of witnesses in $N(v)$.

**Theorem.** The proper ultrapower by the measure derived from $u$, using the functions of $N(v)$, is well-founded, satisfies Łoś and gives

$$
        \widehat u_v:N(v)\longrightarrow N(u\cdot v)\subsetneq N(v).
$$

It agrees with the proper extension of $u$ on $M$. Moreover

$$
                u(C(v))=C(u\cdot v)\subsetneq C(v).
$$

The map $u\cdot v$ on $H$ is the union of $u(v|L_\gamma(X))$ over $\gamma<\Theta$. Thus even when the witness used for the ultrapower and the one generating the source are different, the result still has a single generator.

## 1. Proof

In $N$ the measure

$$
                 U=\{A\subseteq X:a\in u(A)\}
$$

is defined using $u$ on $H$, since $\mathcal P^N(X)=\mathcal P^M(X)\subseteq H$. It is countably complete in $N$. Any countable sequence of subsets of $X$ there belongs to $M$ by coding, and the proper extension of $u$ commutes with the countable intersection. The extension inside $N$ exists by [Schlutzenberg, Theorem 5.6](https://arxiv.org/pdf/2006.01077#page=29), since $N$ sees $\Theta$ regular.

For Łoś, fix any existential instance with parameters represented by functions in $N$. For each $x$ admitting a witness, use the codes of $N=L(X,v)$ to take the least ordinal code admitting some auxiliary parameter $z\in X$ that decodes a witness. The relation between $x$ and successful $z$ now belongs to $M$, by agreement on subsets of $X^2$. Łoś for the proper ultrapower of $M$ by $U$ uniformizes this relation on a $U$-large set, provided the existential instance holds on a $U$-large set. Use the resulting $z$ and the chosen ordinal code at each such $x$. This gives a representing function in $N$.

Countable completeness and DC in $N$ suffice for well-foundedness. For DC, given a countable succession of dependent choices one can use least ordinals and $X$-parameters to encode the successive witnesses. The full countable sequence of $X$-parameters chosen in the ambient ZFC universe is in $X$ up to coding, so reconstructing the least-ordinal choices in $N$ gives the required sequence. The ultrapower is set-like by bounding representatives of predecessors as usual. Its collapse is computed in $N$.

The crucial point about the collapse is that no extra predecessors occur below classes represented by $M$-valued functions. A predecessor function can be changed off a large set to be $M$-valued everywhere. It then belongs to $M$ by 22 §4. Thus the collapse on $M$ agrees with the proper ultrapower of $M$ by $U$. This also verifies the tightness requirement of [Schlutzenberg, Lemma 3.12](https://arxiv.org/pdf/2006.01077).

Write $h=\widehat u_v$ for the resulting embedding. It sends $X$ to $X$ and $\Theta$ to $\Theta$. Each bounded restriction $v|L_\gamma(X)$ is in $M$ by [01](01-escape-and-stationarity.md), whence

$$
 h(v)=\bigcup_{\gamma<\Theta}u(v|L_\gamma(X))=u\cdot v .
$$

Here $u[\Theta]$ is cofinal because the ordinal map is increasing into $\Theta$. By elementarity the target is $L(X,h(v))$. Equality with $N$ would contradict Suzuki's theorem by the parameter-definable internal ultrapower as in [22 §5](22-intersection.md). The same argument applies to the set of all low codes in $N$. Its image is the low-code set of the target, strictly smaller since the original generator's graph cannot be there, and the low code determines the graph uniquely in $N$.

## 2. The seed code is excluded at the first step

In fact $a\notin u(C(v))$. If it belonged, $N(u\cdot v)$ would contain a lift of $a$. Uniqueness in $N$ would make this lift $u$. But

$$
                 (u\cdot v)\circ u=u\circ v
$$

on $H$, so $u$ and $u\cdot v$ recover $v$ by taking unique preimages. This would put $v$ in the strict target, a contradiction. In particular $C(v)\notin U$. This short proof was also observed independently in the first-limit investigation.

## 3. Exclusion of invariant code sets

In fact there is no $B\subseteq C(v)$ in $N$ with $a\in B$ and $u(B)=B$.

Suppose there were. Form in $N$ the set $Z$ of all witnesses whose low code belongs to $B$. Then $h(Z)=Z$. Indeed the image is the corresponding set in the target, the low-code set is still all of $B$, and witnesses with a given code are unique in $N$. The inner model $D=L(X,Z)$ satisfies

$$
            M\subseteq D\subseteq N,\qquad u\in D,\qquad h(D)=D
$$

where the last equality means equality of the definable classes in source and target, not surjectivity of $h|D$.

All functions in $N$ from $X$ to $D$ belong to $D$. To check this, use ordinal and single $X$-parameter codes over $D$, allowing $Z$ as a fixed parameter. Individual members of $Z$ need no additional parameters as their low codes identify them in $Z$, and all elements of their graphs are coded over $M$. For each value take the least possible ordinal index, and keep the whole relation of successful auxiliary parameters. The index function is in $M$ by 22, and the binary relation is in $M$ by agreement on subsets of $X$. They reconstruct the function in $D$ with no choice required.

The ultrapower of $D$ by $U\in D$ therefore computes exactly $h|D$: every class lying in the target's $D$ has an $N$-representative taking values in $D$ almost everywhere, hence admits a representative in $D$ by the preceding paragraph. Membership among these representatives is unchanged. This makes a nonidentity elementary self-embedding of $D$ parameter-definable in $D$, again impossible.

Consequently if $C=C(v)$ and $u\in N(v)$ is any witness, the descending family

$$
                       C,\ u(C),\ u^2(C),\ldots
$$

excludes $a$ at some **finite** stage. Here the superscripts denote ordinary iteration of the class map on $M$. The family is a sequence of subsets of $X$ in $N$, hence in $M$. If $a$ survived, the intersection would be a forbidden invariant set, since $u$ commutes with this countable intersection.
