# 用相邻移位判别子列基底

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

沿用 [03](03-prikry-presentation.md) 至 [05](05-sparse-iteration.md) 的记号。$A\subseteq\omega$ 可为任意集合，$B=\omega\setminus A$。有限 $A$ 时也约定 $M_A=G$，$X_A=V_{\lambda+1}^G$。对每个 $z\in M$ 且 $z\subseteq M_A$ 有

$$
 \begin{aligned}
   z\in M_A
    &\iff (\forall^\infty b\in B)\ z\in\operatorname{ran}j_b\\
    &\iff (\forall^\infty b\in B)\ j_b(z)=j_{b+1}(z).
 \end{aligned}
 \tag{1}
$$

这里 $\forall^\infty$ 表示除有限个外全都成立。特别，在 $X$ 上可用低秩图 $i=J\restriction V_\lambda$ 及 $A$ 作为参数通过一个一阶公式定义 $X_A$。这没有把参数 $i$ 降到 $X_A$ 中。若 $B$ 无限，则 $i\notin X_A$，因为它给出完整临界列。

## 1. 两个正向蕴含

写 $z=\tau(\vec x_A)$，其中 $\tau\in G$。对充分大的 $b\in B$，$j_b$ 固定 $\tau$，且 $A$ 在跳过第 $b$ 项的 $\sigma_b$ 的值域中。因此

$$
      z=j_b\bigl(\tau(\vec x_{\sigma_b^{-1}[A]})\bigr).
$$

有限 $A$ 直接用 $z\in G$。第二个蕴含由 $j_b\circ j_b=j_{b+1}\circ j_b$。

## 2. 反向蕴含中的有限替换

设最后一条成立，选 $\tau\in G$ 使 $z=\tau(\vec x)$。对充分大的 $b\in B$ 有

$$
    \tau(\operatorname{del}_b\vec x)
       =\tau(\operatorname{del}_{b+1}\vec x),
    \tag{2}
$$

因为 $j_b$ 和 $j_{b+1}$ 都已固定 $\tau$，这里 $\operatorname{del}$ 按下标删去一项。故有经过 $\vec x$ 的条件 $p=(s,D)$，强迫 (2) 对所有 $b\in B$ 且 $b\ge |s|$ 成立。取 $p'=(s',D_\infty)$ 如 04 第 4 节。

对 $q_0,q_1\le p'$，假定其 stem 等长且在 $A$ 位相同。用 04 的桥接，始终保留 $A$ 位。还可以要求每一次替换都将原来的点改成 $\prec$ 意义下严格更大的点。事实上从右往左定第 $b$ 位共同值时，在 04 第 3 节待超过的有限集合中，除了两条序列中位置早于 $b$ 的所有点，也加入两条序列原本的第 $b$ 项。这两项同样属于已定共同后缀 $u$ 的 $L(u)$，因为每一步都支配所有更早的点，共同保留的后项也满足原合法性。

在某一步把 $v$ 改成 $w$ 时，$v\prec w$，所以可把两者按 $v,w$ 同时放在那一位及其后一位，后续各项右移一位。这个加长的 stem 仍满足原 $p$ 的要求。给桥的全部中间 stem、所有加长 stem 及两个端点选择同一条充分晚的 $\vec x$ 尾部，使所有接成的序列经过 $p$，端点分别经过 $q_0,q_1$。04 第 1 节保证泛型性。对加长的序列应用 (2)，删去第 $b$ 位或第 $b+1$ 位正好得到相邻两条原长序列。故 $\tau$ 的值在整座桥上相同。

## 3. 从名字恢复原值

上节立即表明，对任意 $y\in M_A$ 可在 $M_A$ 内判定 $y\in z$。用 $\rho\in G$ 使 $y=\rho(\vec x_A)$，考察是否有 $q\le p'$ 与所记 $A$ 子列相符且强迫 $\rho(\dot{\vec x}_A)\in\tau(\dot{\vec x})$，其余细节同 04 第 5 节。若有相符条件强迫相反断言，取同长且 $A$ 位相同的延长，应用第 2 节便矛盾。这一步给出 $z\cap M_A\in M_A$，因为可把 $y$ 限定在足够的秩界内。

在 (1) 的假设下 $z\subseteq M_A$，所以这就是 $z\in M_A$。该假设不能无故去掉。例如当 $A$ 余无限时，$X$ 被所有 $j_b$ 固定，却不属于 $M_A$。

对任意 $z\in M$ 的正确版本是

$$
  z\in M_A\iff
     \forall w\in\operatorname{tc}(\{z\})\
       (\forall^\infty b\in B)\ j_b(w)=j_{b+1}(w).
$$

由 (1) 做秩归纳即可。还可用各 $w$ 最终属于相应值域来替代式中的相邻相等。

## 4. 在基底上表达

对 $z\in X$，每个元素属于共同的 $V_\lambda$，故 (1) 无条件适用。$X$ 中可编码 $i_n$ 的任意有限次自应用和 $i_n^+(z)$ 的计算，甚至整列都可用单个平坦码表示。因此 (1) 的末条在 $X$ 上只用 $i,A$ 即可写出。对 $A$ 无限，由 [07](07-elementary-subsequences.md) 它所定义的结构本身初等。

尤其令 $A=\varnothing$ 可以从 $i$ 定义 $V_{\lambda+1}^P$，其中每个元素属于 $V_{\lambda_*}^P$。此时不能由 07 得出基底初等性，因为旧模型中 $\lambda$ 的共尾度不同。
