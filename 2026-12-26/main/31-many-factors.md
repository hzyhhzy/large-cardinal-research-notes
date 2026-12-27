# Exponentially many distinct self-projections

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

Use [迭代 20](../iterations/20-rk-root-correspondence.md), [迭代 23](../iterations/23-iterated-root-support.md) and [迭代 24](../iterations/24-ternary-projection.md). Let $\mu=\mu_J$ for any proper witness. On codes let

$$
                  T(x,y,z)=(z^+)^{-1}(x^+(y))
$$

with a fixed default if not well-defined. For each odd subset $S\subseteq[0,r)$ define a function $f_S$ on $r$ variables by

$$
 f_{\{b\}}(t)=t_b,\qquad f_S(t)=T(t_a,f_D(t),t_c)
 \quad(a=\min S,\ c=\max S,\ D=S\setminus\{a,c\})
$$

using the second clause for $|S|>1$. Thus the nesting is always in the middle argument.

**Theorem.** For every $r\ge1$ all $2^{r-1}$ functions push $\mu^{\otimes r}$ to $\mu$. Their output critical points are pairwise different almost surely, in a fixed order computed below. In the corresponding $O_{[0,r)}$ they give as many distinct roots of $k$. No low-rank HOD hypothesis is needed.

## 1. The order

By iterate 24, $T$ pushes $\mu^{\otimes3}$ to $\mu$, with its division defined almost surely. Apply induction. The middle term depends only on intervening coordinates and has distribution $\mu$. The triple consisting of the first variable, this output, and the last variable has distribution $\mu^{\otimes3}$. This is direct substitution into the ordered measure quantifiers, since the three input blocks are in order. Ignored coordinates integrate out. This proves the pushforward assertion and almost-sure success of all divisions.

Use $I_r$ to transfer the seed calculation to the first limit, as in iterate 20. The tuple now consists of $x_i$ for $i<r$. Let $w_S$ be the genuine root associated to $f_S$, with low code $f_S(\vec x)$ in the transferred interpretation. Write $\theta_S=\operatorname{crit}(w_S)$. Thus

$$
   w_{\{b\}}=v_b,\qquad v_c\cdot w_S=v_a\cdot w_D,
   \qquad v_c(\theta_S)=v_a(\theta_D).
   \tag{1}
$$

Equality of the applications follows from equality on the low codes and uniqueness of lifts. By applying the construction just on $|S|$ variables and reindexing by the partial shifts of [26](26-independent-roots.md), we also have $w_S\in O_S$ and $g_S[H_*]\subseteq w_S[H_*]$ by the factorization in iterate 20 §2.

For nonsingletons we have

$$
                   \kappa_c<\theta_S<\kappa_{c+1}.
                   \tag{2}
$$

Indeed $\kappa_a<\theta_D<\lambda$ inductively. Hence $v_a(\theta_D)>\lambda=v_c(\kappa_c)$. On the other side $v_a[\lambda]\subset v_c(\kappa_{c+1})$ by iterate 23, equation (5). This proves (2).

Different maxima therefore sort the outputs, with a singleton first in its own group. Among nonsingletons with the same maximum, sort first by the minimum $a$. If $a<a'$, then

$$
         v_a(\theta_D)<v_{a'}(\kappa_{a'+1})
                         \le v_{a'}(\theta_{D'}).
$$

The last inequality uses $\min D'>a'$. For equal minima (1) reduces the comparison to the middle terms. These rules give a strict total order by induction. The comparison reflects back along $I_r$ to the actual seeds and hence holds almost surely by Łoś. This is a finite comparison for each $r$.

## 2. At least the first half of the coordinates are needed even for the full-base model

Here $D_A$ denotes an intermediate model of 26. If $|S|=2m-1$, then

$$
    w_S\in D_A \quad\Longrightarrow\quad
        \text{the first $m$ elements of $S$ belong to $A$}.
        \tag{3}
$$

The model contains all individual low codes regardless of $A$, so this lower bound concerns the **lifts**.

For a singleton this is 26. For larger $S$ put $p=v_c\cdot w_S=v_a\cdot w_D$. Then $p\in D_{A\cup\{c\}}$ and $p\cdot p=k_1=k\cdot k$. We have $x_a\in g_D[H_*]\subseteq w_D[H_*]$ since it lies in the range of every $v_i$ for $i\in D$. The equalizer identity of [迭代 17](../iterations/17-ordinal-root-test.md) therefore gives $w_D\cdot v_a=k\cdot v_a$. Hence

$$
           p\cdot k=v_a\cdot(w_D\cdot v_a)=k_1\cdot k .
$$

Also $g_{\{a\}\cup D}[H_*]\subseteq(v_a\circ w_D)[H_*]\subseteq p[H_*]$, so $x_h\in p[H_*]$ for $h<a$ and $p\cdot v_h=k_1\cdot v_h$. It follows that

$$
       v_h(\eta)\in R(p)\ \Longleftrightarrow\ \eta\in R(p)
       \qquad(h<a,\ \eta<\Theta).
$$

Indeed write membership as equality of $p$ and $k_1$, pull through $v_h$ and cancel $k_1\cdot v_h$.

By iterate 17 §4, $p\in O_F$ for some finite $F\subseteq A\cup\{c\}$. The proof of iterate 23, equation (4), applies verbatim to $p$ since $p\cdot p=k_1$ and $p\cdot k=k_1\cdot k$. Thus $R(g_F)\subseteq R(p)$. Strip off all $h<a$ as just shown. If $a\notin F$, we may enlarge the remaining set to be nonempty, with least element $b>a$. We can arrange $b+1\notin F$ by applying $h_{b+1}$ to the entire configuration if needed, which leaves $a,b$ unchanged and reindexes the other roots. The ordinal $v_b(\kappa_{b+1})$ then belongs to the range of the remaining composition by [30](30-ordinal-support.md). But

$$
    \operatorname{crit}(p)=v_a(\theta_D)<v_b(\kappa_{b+1})<k(\lambda)
            =p(\operatorname{crit}(p)).
$$

This is a gap of $R(p)$, a contradiction. We obtain $a\in A$.

Finally $v_a,p$ recover $w_D$ by left division using $p\circ v_a=v_a\circ w_D$. Thus $w_D\in D_{A\cup\{c\}}$. Apply the induction hypothesis and use $c\notin D$. This proves (3). The proof does not determine whether the right half can be omitted.
