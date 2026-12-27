# A gap where the critical point must be a limit of roots

> Working draft · [Series index](README.md) · [Results and scope](../README.md)

Work in ZF under the same assumptions as [the first unbounded point](01-first-unbounded.md). Every domain in this note is an infinite limit cardinal. All maps fix $\delta$ and have critical point below $\delta$. Let $h,c,t$ denote the first unbounded point, the least recurring critical point, and the canonical sequence from note 01.

## Uniform gap lemma

Fix any set $\mathcal X$ of parameters in advance. There are arbitrarily large intervals $(B,\Lambda)$ with the following property.

Suppose $p:V_\eta\to V_\eta$ is one of the above maps with $\eta$ in the interval. For every $X\in\mathcal X$ fixed by $p$, the critical point $a$ of $p$ is a limit of critical points occurring in maps fixing $X$ at arbitrarily high domains. More explicitly, for every $\gamma<a$ there are $b$ with $\gamma<b<a$ and maps fixing $X$ of critical point $b$ at arbitrarily high domains. The conclusion applies to a whole set of parameter tuples, by coding them as individual parameters.

For the proof let $\mathcal J_{X,\gamma}$ consist of maps fixing $X$ with critical point greater than $\gamma$. If this class has bounded domains, record a bound. Otherwise [note 01](01-first-unbounded.md) applies to it by including $X,\gamma$ as parameters and starting the recursion above their ranks. Indeed maps in this class fix those parameters, are closed under ordinary composition at a given domain, and admit restrictions to fixed sufficiently high limit cardinals. The first unbounded point $h_{X,\gamma}$ exists even without appealing to a fresh arbitrary marker. If there were none, take the usual length $\delta+1$ sequence and bound the least witness heights for its required image sets. Any high enough member of the class would then compute the sequence correctly from parameters it fixes. Note 01 implies that every map in this class with the least arbitrarily high critical point, at height $\eta>h_{X,\gamma}$, has

$$
 \eta=\sup_{n<\omega}p^n(h_{X,\gamma}).
$$

Choose $M$ larger than all $h_{X,\gamma}$ and all bounded domain cutoffs for $X\in\mathcal X$, $\gamma<\delta$. Increase it to bound the domain heights for all individual nonrecurring critical points in these classes as well. This uses only Replacement on a set. Now take $j:V_\Lambda\to V_\Lambda$ with critical point $c$ at such a high domain that

$$
 t^{V_\Lambda}_{c+1}=b^{V_\Lambda}(h)>M .
$$

Here $b$ is the bound operation from note 01, internal to the indicated rank. Such a height exists because the possible images of $h$ are unbounded, and critical point $c$ occurs at arbitrarily high domains. The recursion through $c$ is correct in $V_\Lambda$, so

$$
 M<t_{c+1}^{V_\Lambda}<t_{c+2}^{V_\Lambda}\le j(h)<\Lambda
$$

by transferring the initial sequence through $c$ along $j$.

Set $B=j(h)$. For any $\eta$ in the interval $(B,\Lambda)$, any map $p$ as in the statement, and every $n>0$, the ordinary power $p^n$ is an internal map at height $\eta$, hence

$$
 p^n(M)<t_{c+2}^{V_\Lambda}\le B.
$$

If $p$ with $p(X)=X$ had the least recurring critical point in $\mathcal J_{X,\gamma}$ for some $\gamma<a$, its terminal orbit formula would imply $\eta\le B$, a contradiction. This proves the lemma. The interval is nonvacuous and has arbitrarily many limit cardinal heights, since $\Lambda=\sup_n j^n(h)$ and the iterates are distinct limit cardinals.

## Essential caveat

Taking $\gamma=a$ would disqualify the very map under study. Replacing the criterion by $\operatorname{crit}(u)\ge a$ would admit it, but $p$ then moves the lower bound $a$ to $p(a)$. The terminal orbit argument uses a test at which earlier restrictions of $p$ still qualify *after* the criterion is transported. It therefore cannot be applied to that modified criterion. The limit-of-roots conclusion is all that this argument proves.
