# 111　让自图的高度越过首跳，最小处的唯一可能高度

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

[110](110-single-predicate-reflection-and-fragment-separation.md) 的反射只检查 $V_b$ 上的自图。这里让定义域在 $b$ 以上的长度也进入自图的移动区间。同一跳点可能有许多图和许多不同的定义域。把**所有可能高度组成的序数集**作为检验，能够对任意 $f:a\to a$ 给出相应的模型下界。

## 一　高度的序型

保留 109 的 $p,a,b,\Delta,P,D$ 以及 $P(a,D)$，暂不要求 $T_0$ 大。对 $a<\gamma<b$，令 $B_\gamma(b,a,P)$ 为下列 $\beta$ 的集合：

$$
 \begin{gathered}
          a<\beta<b,\qquad
          \exists v:V_{b+\omega\cdot\beta}\prec V_{b+\omega\cdot\beta},\\
          \operatorname{crit}(v)=a,\qquad v(a)=\gamma,\qquad v(b)=b,
          \qquad(\forall X\subseteq V_a)\ v(P(X))=P(X).
 \end{gathered}                                                      \tag{1}
$$

取 $\omega$ 的倍数是为了在相邻高度之间留出检查一张图和其真值表的余量。令

$$
       r_\gamma=\operatorname{otp}B_\gamma(b,a,P),\qquad
       r_\gamma^{<\beta}=\operatorname{otp}(B_\gamma(b,a,P)\cap\beta).
$$

空集的序型取零，$\gamma\le a$ 时也取零。

若 $v$ 见证 (1)，它固定 $\beta$。在其定义域中，$\beta$ 是使 $b+\omega\cdot\beta$ 达到域高的首个序数，可由 $b$ 定义。具体地，可在该结构中取所有 $\zeta<b$ 使有秩段内的运算记录算出 $b+\omega\cdot\zeta$，从其截断处读出 $\beta$。因每个较小结果距域高至少还有 $\omega$，此计算正确。因此

$$
                      \beta>\gamma,\qquad
                  \lambda_v=\sup_{n<\omega}v^n(a)\le\beta .
                                                                    \tag{2}
$$

这里 $v^n$ 是普通复合。由 $b$ 封闭，$\lambda_v<b$，且 $\lambda_v$ 是第一个大于 $a$ 的固定序数。若 $a<\zeta<\beta$ 也被 $v$ 固定，则 $v$ 的限制给 $\zeta\in B_\gamma$。

给定 $f:a\to a\setminus\{0\}$，定义

$$
       \mathsf Z_f(a,b,p)\quad\Longleftrightarrow\quad
             \{\gamma<b:r_\gamma\ge P(f)(\gamma)\}\in p(D)            \tag{3}
$$

并保留本节开头的数据要求。常值 $1$ 的情形简写为 $\mathsf Z_1$。每个函数都以有序对图作为一个谓词。

## 二　任意高度检验的转移

设 $v$ 见证 (1)。写 $P_v=v\restriction V_{a+1}$，

$$
       E=v(P):V_{\gamma+1}\prec V_{b+1},\qquad
       r'_\eta=\operatorname{otp}B_\eta(\gamma,a,P_v).
$$

此处整张 $P$ 已是 $v$ 域内的集合，$E$ 在 $\gamma$ 导出 $v(D)$，且 $E(C_{P_v})=C_P$，见 110 式 (2)。

**转移式。** 对任意 $g:\gamma\to\gamma$，$\triangleright$ 取 $\ge$ 或 $>$，有

$$
       r_\gamma^{<\beta}\ \triangleright\ E(g)(\gamma)
        \quad\Longrightarrow\quad
        \{\eta<\gamma:r'_\eta\ \triangleright\ g(\eta)\}\in v(D).
                                                                    \tag{4}
$$

证明时先在 $V_{b+\omega\cdot\beta}$ 上用参数 $(a,P,b)$。对任意 $\delta<a$、低图码 $R\subseteq V_a$ 及 $g_0:a\to a$，在 $a$ 处按 $(\delta,R)$ 算出所有高度及序型 $u_\eta$。在 $b$ 处按 $(\delta,P(R))$ 只算得内部能看见的高度，记其序型为 $w_\eta$。也就是只算 $\zeta<\beta$ 的候选。则

$$
    \{\eta<b:w_\eta\ \triangleright\ P(g_0)(\eta)\}
                 \ \subseteq\ P(\{\eta<a:u_\eta\ \triangleright\ g_0(\eta)\}).
                                                                    \tag{5}
$$

因为完整 $p$ 把低端定义送到 $b$ 处的全部候选，右边正是采用全部候选计算的结果。低端的检验都在 $V_{a+a+\omega}$ 内，高端的全部检验在 $V_{b+b+\omega}$ 内，所以这个搬运合法。删去见证只会使序型变小。内部计算可用上一节的域高截断，不必把 $p$ 或整个 $V_{b+b+\omega}$ 作为该结构的参数。

对 (5) 的全称断言施用 $v$，把 $(a,P,b)$ 改成 $(\gamma,E,b)$。取 $\delta=a$，取 $R=C_{P_v}$，取 $g_0=g$。在 $\eta=\gamma$ 处用 $E(C_{P_v})=C_P$，这给出 (4)。

特别地，取 $g=P_v(f)$，则 $E(g)=P(f)$。若
$r_\gamma>P(f)(\gamma)$，就可以取 $B_\gamma$ 中序号为 $P(f)(\gamma)$ 的成员 $\beta$。任一见证 $v$ 都给出

$$
          V_b\models \mathsf Z_f
             (a,\gamma,v\restriction V_{\gamma+\nu+1}).                \tag{6}
$$

式中 $f$ 是同一张函数。这里只在 $V_b$ 内截取外图，低端的高度检验也全部落在其中。

## 三　最小处的刚性

固定 $a,f$。若 (3) 有解，取最小目标 $b$ 及任一见证 $p$。则

$$
       (\forall\gamma<b)\quad r_\gamma\le P(f)(\gamma),\qquad
            \{\gamma<b:r_\gamma=P(f)(\gamma)\}\in p(D).               \tag{7}
$$

第一个断言若失败，(6) 就给出严格更低的目标。第二个断言由 (3) 立得。由此还可逐次下降。若 $g,f:a\to a\setminus\{0\}$，且 $g<f$ 逐点成立，则 $\mathsf Z_f$ 在 $V_b$ 中给出 $p(D)$ 大集的目标 $\gamma$ 满足 $\mathsf Z_g(a,\gamma,p')$。

当 $f$ 恒为 $1$，每个非空的 $B_\gamma$ 都只有一个元素，并且

$$
             B_\gamma=\{\lambda_v\}\quad
                    \text{对该处的每一张见证 }v.
$$

否则 (2) 中较小的固定点 $\lambda_v$ 会再给一个候选。由于 $\lambda_v$ 是严格递增的一列无限初始序数之上确界，$\omega\cdot\lambda_v=\lambda_v$。这里唯一可能的自图高度就是 $b+\lambda_v$，额外长度的共尾性为 $\omega$。不能把这批图中任何一张延长到另一个 (1) 中的高度。

尽管有这个唯一性，任给 $\tau<b$，仍有 $p(D)$ 大集的 $\gamma$ 能取到 $\beta>\tau$，因为总有 $\beta>\gamma$。这种逐项任意高并未给某个固定的 $\gamma$ 两个不同高度。

## 四　上界和下界

记 $\mathsf Z_{\rm cof}$ 为把 (3) 的大集换成
$\{\gamma<b:B_\gamma\text{ 在 }b\text{ 中无界}\}$。
由 $b$ 正则，这相当于 $r_\gamma=b$ 在大集上成立。

在 $\mathsf{Span}$ 中任取两张图 $h,k$ 首跳 $b<c$。在 $c$ 处，$h$ 固定 $c$，且有无界多个 $\beta<c$ 被 $h$ 固定。对任意起点取普通迭代的可数上确界即可。故 $h$ 的限制给出 $B_b(c,a,P_k)$ 无界。沿 $h\cdot k$ 在 $b$ 处拉回，同 109 式 (1)，得到

$$
          V_L\models\mathsf Z_{\rm cof}(a,b,h\restriction V_{b+\nu+1}).
$$

事实上此时 (1) 的无界多个高度还可由一张 $V_{b+b}$ 上的自图作相应限制来共同实现，先在 $c$ 处取 $h\restriction V_{c+c}$ 再拉回即可。

在 $\mathsf Z_{\rm cof}$ 中，任给 $f$ 均可应用 (6)，得到 $V_b$ 中的 $\mathsf Z_f$。即使只用 $\mathsf Z_1$，任一非空的 $B_\gamma$ 都使相应 $v$ 延长了 $V_{b+1}$ 上的自图，由 110 式 (3)，同一个低处截段见证 $V_b$ 中的 $\mathsf W_{<\omega}$。所以有逐项传递模型的下界

$$
       \mathsf{Span}\Longrightarrow\mathsf Z_{\rm cof}
            \Longrightarrow\mathsf Z_f
            \Longrightarrow\mathsf W_{<\omega}.
$$

任意两张逐点严格比较的函数之间还可使用第三节。若固定参数 $a,f$，这些结果是在同一个 $a$ 处改变外图及目标高度。若只关心无参数理论，则可按 109 用 $V_a\prec V_b$ 获得无界多个较小来源高度。

本篇是相对强度与最小见证的计算。没有由谱的刚性推出不相容。
