# 46　奇异端点的正向见证反射与两层临界点

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

本篇把 [45](45-correct-cuts.md) 的颜色改成单个秩上的最低临界点。这样低处一次出现是有见证的事实，而其最后出现仍需额外的全称检查。所有推论都在 ZF 加最小 rank Berkeley 基数 $\delta$ 的假设下。

## 1　完全局部的版本

沿用 45 的有限序数标记 $p$ 和充分大的固定下界 $H$。对 $z>H$ 设

$$
 G(z)=\omega^2\cdot(z+2),\qquad
 f(z)=\min\{\operatorname{crit}k:
    k:V_{G(z)}\prec V_{G(z)},\
    k(p,z)=(p,z),\ \operatorname{crit}k<\delta\}.
$$

其中 $k:V_\eta\prec V_\eta$ 表示初等自嵌入。有限标记引理保证总有图。任意 $z<K$ 时，在 $V_{G(K)}$ 可正确计算 $G(z)$、全部候选、它们的集合满足关系、$f(z)$。这里特意留出 $G(z)+\omega^2\le G(K)$ 的间距。

记 $c$ 为在任意高处反复出现的最小颜色，

$$
 b_a=\sup\{z+1:f(z)=a\}\quad(a<c),\qquad
 b=\sup_{a<c} b_a .
$$

取任意充分高的 $K$ 使 $f(K)=c$，取见证它的图 $j$。则

$$
 \begin{aligned}
 &j(b_a)=b_a\ (a<c),\qquad j[b]\subseteq b,\quad j(b)>b,\qquad
                      \operatorname{cf}b=c,\\
 &\forall\xi\in[b,K)\quad \sup_{n<\omega}j^n(\xi)=K,\\
 &\forall n<\omega\ \forall z\in[j^n(b),K)\qquad f(z)\ge j^n(c).
 \end{aligned}                                                     \tag{1}
$$

证明和 45 §2 相同。对充分高的 $K$，$V_{G(K)}$ 在 $K$ 以下算出的 $b_a$ 均为真值。如果 $[b,K)$ 上有固定点 $z>H$，其 $f(z)\ge c$ 也应固定，矛盾。先用 $H+1$ 固定排除 $b\le H+1$。因此 $b$ 不是任何 $b_a$，这些固定点在 $b$ 中共尾。若 $\operatorname{cf}b<c$，沿一条最短共尾列的像即得 $j(b)=b$。最后一行由 $K$ 及其下的颜色表被固定，再迭代初等性。

特别地，给定任何早期 $K'>b$ 满足 $f(K')=c$，任一更晚的这类 $K$ 的见证都满足

$$
                            j(b)>K'.
$$

所有 $j\restriction V_b$ 都是从 $V_b$ 到 $V_b$ 的映射，故可以固定一个这样的映射 $s$，令具有相同限制 $s$ 的见证在任意高处出现。以下只使用这些见证。它们的 $j(b)$ 没有上界，故对每个 $\nu>b$ 有初等映射 $\pi:V_\nu\to V_{\nu'}$ 满足 $\pi(b)>\nu$ 且 $\pi\restriction V_b=s$。取 $\pi=j\restriction V_\nu$ 即可。

此外，对每个 $\alpha<b$ 都没有从 $V_\alpha$ 的一部分到 $b$ 的满射。否则用这些见证取像，$V_{s(\alpha)}$ 的子集可以满射到任意大的 $j(b)$，违反 Hartogs 定理用于 $\mathcal P(V_{s(\alpha)})$ 的结论。因此 $b$ 是基数，且闭于这里所用的 $G$ 及全部集合满足性计算。

## 2　任意低参数的正向见证反射

对任一公式 $\varphi$ 和 $x\in V_b$，下列三项等价。

$$
 \begin{aligned}
 &\exists\alpha\quad x\in V_\alpha\ \wedge\
                                   V_\alpha\models\varphi(x),\\
 &\exists\alpha\quad s(x)\in V_\alpha\ \wedge\
                                   V_\alpha\models\varphi(s(x)),\\
 &\exists\alpha<b\quad x\in V_\alpha\ \wedge\
                                   V_\alpha\models\varphi(x).
 \end{aligned}                                                      \tag{2}
$$

第一项推出第二项只需取一次见证 $j$，其域已容纳原 $\alpha$ 和满足性计算。第二项推出第三项则重新取一次，令 $j(b)$ 严格超过第二项的一个见证高度。此时在 $V_{G(K)}$ 中把第二项连同高度界 $j(b)$ 拉回即可。两次的低参数像必须相同，正是固定 $s$ 的用途。第三项直接推出第一项。

可同时对一个集合 $X\in V_b$ 中的所有参数做此计算。先在外界令 $Y\subseteq X$ 收集有见证的参数，故 $Y\in V_b$。用替代取所有最小见证的一个共同界。由 (2) 对参数 $Y$ 应用于“有一共同界，且以下每个所需的集合满足性计算都成立”，可得这样的共同界低于 $b$。这里也可把所有公式码一并放入 $X$。

于是 $V_b\prec_{\Sigma_1} V$。还有一个反向的单侧结论。若

$$
                     V\models\exists u\,\forall v\
                                         \theta(s(x),u,v)
$$

且 $\theta$ 有界，则 $V_b\models\exists u\,\forall v\ \theta(x,u,v)$。因为可取 $j(b)$ 足够大以容纳全局见证 $u$，再由 $j:V_b\to V_{j(b)}$ 的初等性拉回。这里的参数必须用 $s(x)$。不能据此断言任意参数的 $\Sigma_2$ 正确性。

## 3　反复颜色及固定限制

令 $A$ 为所有在任意高处反复出现的颜色。令 $A_\rho$ 为在 $\rho$ 以下共尾出现的颜色，其中 $\rho$ 取 $b$ 或上述 $j(b)$。则

$$
                  s(A_b)=A_{j(b)}\ \subseteq\ A\ \subseteq\ A_b,
                  \qquad \min A_b=c.                                \tag{3}
$$

对 $a\in A$ 和任一 $\xi<b$，以 (2) 见证有某个 $z>\xi$ 满足 $f(z)=a$。该测试只涉及一给定 $G(z)$ 处的秩、图及全部集合满足关系，故可用某个更高的秩上的正向见证表达。由此 $A\subseteq A_b$。每个 $a<c$ 有真界 $b_a<b$，故 $\min A_b=c$。等式是初等性。$A_{j(b)}$ 不依赖于所取的 $j$，而这些 $j(b)$ 任意高，给出另一包含关系。

可在 (3) 中同时跟踪低限制。具体令 $E$ 收集一切对 $(a,q)$，要求在任意高处有 $f(K)=a$ 的最小见证 $k$ 满足 $k\restriction V_\delta=q$。用下标 $\rho$ 表示在 $\rho$ 下共尾可见。则

$$
                     s(E_b)=E_{j(b)}\subseteq E\subseteq E_b.       \tag{4}
$$

所有对的秩都有共同的 $b$ 以下的界。证明照搬 (3)。尤其 $(c,s\restriction V_\delta)\in E_b$。即使每个早期的域高都比 $b$ 小，此同一限制也在那里共尾出现。

由 (3) 及迭代 $s^n(A_b)\subseteq A_b$，有 $s^n(c)\in A$ 对所有 $n<\omega$ 成立。这些颜色共尾于 $\delta$。另一方面，$c\notin s(A_b)$，因为其最小元为 $s(c)>c$。在 $V_b$ 内可由 $p,H$ 及上述局部计算恢复 $A_b$ 及 $c$，故 $s$ 并非 $V_b$ 的初等自图。事实上 $a\mapsto b_a$ 在 $V_b$ 内的定义对每个 $a<c$ 都有正确且唯一的值，却没有共同秩界。该定义要核查没有更晚出现，(2) 的统一正向见证界不能直接用于它。

## 4　临界点严格夹逼

写

$$
               s^+(s)=\bigcup_{\xi<b}s(s\restriction V_\xi).
$$

有界限制均在 $V_b$。这个映射确为 $V_b$ 的初等自图，而且能在任意高的秩上延长为固定 $b$ 的初等自图，临界点为 $s(c)$。从而

$$
                              c<f(b)\le s(c).
$$

下界来自 $c$ 在 $V_b$ 中由固定参数可恢复。对上界，取一张足够高的 $j$，令 $k=j(j\restriction V_K)$。它是 $V_K$ 的初等自图，临界点为 $s(c)$，对每个 $\xi<b$ 有

$$
             k\restriction V_{s(\xi)}
                       =j(j\restriction V_\xi)=s(s\restriction V_\xi).
$$

故 $k[b]\subseteq b$。由于 $\operatorname{cf}b=c<s(c)$，$k(b)=b$，遂有结论。上面的严格夹逼只指左端严格，尚未证明 $f(b)<s(c)$。

本篇用的两次见证反射与 [Goldberg 的 Lemma 2.6](https://arxiv.org/pdf/2106.05916#page=7) 的思路相关。这里实现的是同一个 $s$ 对所有低参数的正向计算，不要求对每个 $\gamma<b$ 都有固定 $\gamma$ 的延伸。核心缺口仍是如何从 (4) 在低处辨认整个 $E$ 或其临界点最小的部分。
