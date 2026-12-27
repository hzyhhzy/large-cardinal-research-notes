# 35. Limit gaps for positive tests on the split outputs

> Working draft · [Series index](README.md) · [Results and scope](../README.md)

Work with the families from [33](33-registering-positive-theories.md) and the comparison from [34](34-inversions-of-root-disagreements.md). This is a constraint on the location and orientation of a split. It does not give a contradiction.

Write $Y=V_\lambda$, $X=V_{\lambda+1}$, $a=A\restriction\mu$, $q=A\cdot A$. A split is a pair $f,g\in W$ first differing at $\xi$. Its two endpoints are $f(\xi)$ and $g(\xi)$. Use either convention

* $D^+(W)$ consists of the larger endpoints.
* $D^\pm(W)$ consists of both endpoints.

Both sets are unbounded in $\mu$, since after prescribing agreement with $a$ through any particular argument there are still other candidates. This follows from the escape argument in 33. Both are monotone under enlargement of $W$.

At a first disagreement $\xi$, common values below $\xi$ are below $\xi$. Indeed an earlier common value $z\ge\xi$ would give $f(z)=q(z)=g(z)$, hence agreement through $\xi$. Consequently $\xi$ is a limit ordinal of cofinality greater than $\omega$, by agreement on successors and continuity at countable cofinality. These cofinalities refer to $V$.

Write $D$ for either convention. If a nonempty positive test on $D$ has least output $y$, the comparison from 34 applies even for the smaller endpoint. Choose a member $g$ giving that endpoint and a high witness $B$. Whenever all auxiliary parameters have identical images under $A,B$, the comparison gives

$$
                       A(y)\le g(y)=q(y)\le A(y).
$$

Thus $a$ agrees with $g$ through $y$. In particular $y=A(\eta)$ for a first split of $a$ with some member, and $A[\eta]\subseteq\eta$.

## A set of questions

Let $P_t(W,y)$, $t\in Y$, be uniform positive tests with $y\in D(W)$. All other constants must have identical images as above. Include, for every $R\subseteq V_\alpha$ with $\alpha<\lambda$, a code $\operatorname{ask}(R)\in Y$ for

$$
         Q_R(W,y)\quad\Longleftrightarrow\quad
          y\in D(W)\ \land\
          \forall t\in R\ \exists z<y\ P_t(W,z).                 \tag{1}
$$

For instance, reserve codes $(1,R)$ for (1), and use other codes for uniform basic positive tests. The recursion is well-founded by rank of the code. Use set satisfaction or a fixed uniform formula. Include the unrestricted endpoint test.

Put $T=\{t\in Y:\exists y\ P_t(W,y)\}$ and $T_\alpha=T\cap V_\alpha$. Since $T\in X$, $B(T)=A(T)$ follows from the low tag. In applying (1) to $R=T$, transport $T$ as a parameter. One need not claim that $W\mapsto Q_{T(W)}(W,y)$ is monotone.

There is a least $y$ satisfying $Q_T(W,y)$. Indeed, the minima for $t\in T$ form a bounded set of ordinals below $\mu$ by the $\mathrm{OD}_A$ bound on functions on $X$ in [01](01-iterated-cut.md). Let $y_\alpha$ be the minimum for $Q_{T_\alpha}$. Each $y_\alpha<y$ since the code of that question belongs to $T$. The nondecreasing sequence has no last value, by taking $\alpha'$ large enough to include $\operatorname{ask}(T_\alpha)$.

By the endpoint comparison $y=A(\eta)$ and $y_\alpha=A(\eta_\alpha)$. Here $T_\alpha\in X$ as well. We have $\eta_\alpha<\eta$, hence $y_\alpha<\eta$ by closure at a first split. Similarly $y_\alpha<\eta_{\alpha'}$ whenever $y_\alpha<y_{\alpha'}$. Therefore

$$
 b=\sup_{\alpha<\lambda}y_\alpha
   =\sup_{\alpha<\lambda}\eta_\alpha,\qquad
 \operatorname{cf}^V b=\omega,\qquad A(b)=q(b)=b,\qquad b<\eta.       \tag{2}
$$

The countable cofinality uses $\operatorname{cf}^V\lambda=\omega$. Every $t\in T$ has a witness strictly below $b$, so

$$
                        D(W)\cap[b,y)=\varnothing .              \tag{3}
$$

## The two orientations

With $D=D^\pm$, put $U=\{g\in W:g(b)=b\}$. Every member agrees with $a$ below $\eta$. Otherwise the first disagreement past $b$ would give an endpoint of $a$ in $[b,\eta)$, contrary to (3). The split producing $y$ occurs in $U$. It follows that $y$ must be the **smaller** endpoint, and $a(\eta)$ is the minimum of all $g(\eta)$ for $g\in U$. Indeed if a lower value were possible, $A(\eta)$ would be the least larger endpoint in $U$. The earlier-jump calculation in 34 would then force a disagreement along $a$ below $\eta$ in $U$, a contradiction. That calculation applies to $U$ since the added marker $b$ has the required transport on this family.

With $D=D^+$, $A(\eta)$ is the least larger endpoint in $U$ since the split producing it occurs there and all splits in $U$ are beyond $b$. Now there are cofinally many $\xi\in(b,\eta)$ where a member $g\in U$ first splits from $a$ with $g(\xi)>A(\eta)$, again by 34. The corresponding smaller endpoints $A(\xi)$ are cofinal in $\eta$. Thus (3) does not exclude these earlier splits in this orientation.

## Counting alone

Enumerate $D(W)$ in increasing order as $d$. For $\alpha\le\lambda$, the minimum-output calculation with an order-type threshold gives $d(\alpha)\in A[\mu]$. When $\alpha<\lambda$ the maps agree at $\alpha$ by the low tag, and at $\lambda$ they both fix the index. Applying (2) to $y_\alpha=d(\alpha)$, $y=d(\lambda)$ gives the same gap and orientation conclusions. The version with (1) permits simultaneous extra positive tests.
