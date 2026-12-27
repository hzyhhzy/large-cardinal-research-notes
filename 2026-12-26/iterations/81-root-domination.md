# 同一平方的有界种子底集包含迫使序数逐点支配

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

暂用一般的 [57](57-i1-bounded-ultrapower.md) 情形，$X=V_{\mu+1}$，$Y=V_\mu$。对 I1 低图 $a\in X$，记 $B(a)=[a^+[X]]_Y$。这一定义在 $X$ 中可由一阶公式逐点判断，不把 $B(a)$ 本身当作 $X$ 元素。

**定理。** 设 $a,b$ 为相同平方的 I1 低图，临界列共尾于 $\mu$。则

$$
           B(a)\subseteq B(b)\quad\Longrightarrow\quad
              (\forall\alpha<\mu)\quad a(\alpha)\ge b(\alpha).
                                                                    \tag{1}
$$

特别，若底集包含，则 $\operatorname{crit}a\le\operatorname{crit}b$。若已知两张图不同，至少一个序数处严格大于，由 [26 §1](26-common-application.md) 的共同应用引理。

## 1. 下降见证

设 (1) 失败。记 $k=a\cdot a=b\cdot b$，固定这个 $k$，在 $L(X)$ 内取最小的 $\alpha<\mu$，使有一对平方均为 $k$ 的 I1 低图 $a,b$ 满足

$$
                      B(a)\subseteq B(b),\qquad a(\alpha)<b(\alpha).
                                                                    \tag{2}
$$

这里 I1 条件是在 $L(X)$ 中用 $X$ 的集合满足关系表述。即使给定的原始一对不是在最小位置失败，以下也只使用最小处的一对见证。

令 $w=a\cdot b$，$k_1=k\cdot k$。注意

$$
             a\cdot k=b\cdot k=k_1,\qquad
              w\cdot w=k_1,\qquad
              w\in B(a)\subseteq B(b),\quad k\in B(b).
$$

$w^+$ 在 $X$ 上初等，因为对每个固定的一阶公式，$b^+$ 保持该公式的断言可以在 $X$ 中写出，沿 $a^+$ 逐式搬运。这里没有把全部公式同时量化的初等性写成 $X$ 上的一个公式。临界列共尾同样由临界列的平坦码取像得到。$k$ 也有这些性质。

在 $X$ 上，把 (2) 的**底集包含**沿 $a^+$ 取像，得

$$
                         B(k)\subseteq B(w).
$$

又有

$$
               k(a(\alpha))=a(a(\alpha))
                             <a(b(\alpha))=w(a(\alpha)).
                                                                    \tag{3}
$$

## 2. 换到另一个有界种子超幂

考虑 $b_b:L(X)\to L(B(b))$。其目标底集是 $B(b)$，$b_b(b)=k$，$b_b(k)=k_1$，$b_b(\alpha)=b(\alpha)$。

由于 $k,w$ 都属于 $B(b)$，且 $B(b)\prec X$，这两张低图的正延拓在 $B(b)$ 上仍为初等自嵌入。具体地，$B(b)$ 在给定低图和输入后对自然延拓求值封闭，因其由有界片段取并唯一确定。在 $B(b)$ 上先将固定公式的真值搬到 $X$，使用相应初等性，再搬回 $B(b)$。这对所有公式同时作为外部论证成立，所以 $L(B(b))$ 中借集合满足关系检验的 I1 条件也成立。两张图的临界列由内部递归作出，故共尾性无误。两张图的平方在新模型仍同为 $k_1$。

由 57 式 (3)，在较小模型中对 $k,w$ 计算有界种子底集，得 $B(k)\cap B(b)$ 和 $B(w)\cap B(b)$。故包含关系仍成立。(3) 在较小模型内也成立，且其输入 $a(\alpha)<b_b(\alpha)$。所以 $L(B(b))$ 中存在一对平方同为 $b_b(k)$ 的 I1 低图，在低于 $b_b(\alpha)$ 处给出 (2) 所要求的违例。沿 $b_b$ 反映，违背 $\alpha$ 最小性，证明 (1)。

## 3. 只按一个下标筛选

回到 $X_*$ 及 [79](79-hull-support.md)，设 $y$ 是低图，$y\cdot y=k=J_\omega|Y$。若 $F(y)=\{i\}$，则 $B_i\subseteq B(y)$，故

$$
           \kappa_i\le \operatorname{crit}y<\lambda,\qquad
                           y(\alpha)\le x_i(\alpha)
                                       \quad(\alpha<\lambda_*).
$$

右端的不等号若处处相等则 $y=x_i$。若 $y\ne x_i$，还必有

$$
                              y\cdot x_i\notin B_i .
$$

为证最后一句，设 $a=x_i,b=y$。则 $B(b\cdot a)\subseteq B(k)$。若 $b\cdot a\in B(a)$，可把 §1–2 的下降证明用于相反不等号，但需要保持额外的成员条件。以下直接补充该证明。

在所有同方根且满足

$$
           B(a)\subseteq B(b),\qquad b\cdot a\in B(a),\qquad
                              a(\alpha)>b(\alpha)
$$

的例子中，固定平方 $k$，让 $\alpha$ 最小。令 $t=b\cdot a$，则 $t,k\in B(a)$，$B(t)\subseteq B(k)$，$t(b(\alpha))>k(b(\alpha))$。把额外条件沿 $b^+$ 搬运，得 $k\cdot t\in B(t)$。由于 $k,t\in B(a)$，额外条件在 $L(B(a))$ 仍成立，用 57 式 (3)。如 §2，在 $L(B(a))$ 内得到平方为 $a\cdot k$ 的一对见证 $(t,k)$，违例位置低于 $a(\alpha)$。沿 $b_a$ 反映即矛盾。

因此未能作相反比较的具体障碍是另一张应用图未必属于较小的有界种子底集。不能直接用 $a^+$ 或 $b^+$ 在 $X$ 中对「某图是 $X$ 上的初等自嵌入」作全量反映。
