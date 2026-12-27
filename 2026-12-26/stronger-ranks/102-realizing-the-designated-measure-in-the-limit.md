# 102　共同目标内部真正实现原测度，并对整批谓词延长到任意高

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

[101](101-two-elementary-direct-limits.md) 的 $B$ 内确有 [10](10-outer-measure.md) 的真实外图，临界点是 $L$，目标在 $B$ 的高度中无界。它们在临界点导出的测度可以指定为**原来的 $U$**。还可以同时指定表 $E$ 的任意长有限前缀，以及由整个 $V_L$ 编号的任一批谓词在全部余量上的作用。

## 一　带谓词的两次转移

对 $A\subseteq V_L$，令 $A^B$ 是按 100 的真值定理得到的 $B$ 上的谓词。具体地，

$$
             [f,x]\in A^B \iff x\in E(\{u:f(u)\in A\}).
$$

于是 $A^B\cap M_L=E(A)$，看种子项即可。对于 $t\in\mathcal T_E$ 和 $A_0\subseteq V_a$ 满足 $t(A_0)=A$，在 $B_t$ 上有相应的 $A_0^{B_t}$。101 的两张图还满足

$$
 \begin{split}
       c_t &: (B_t,\in,A_0^{B_t})\prec(V_L,\in,A),\\
       d_t &: (B_t,\in,A_0^{B_t})\prec(B,\in,A^B).
 \end{split}                                                     \tag{1}
$$

第一行由 100 第二节的证明，只须在构造最低秩见证集合时允许谓词 $A_0$，沿 $t$ 就得到谓词 $A$。实际求值也保持该谓词，因为
$t(f)(x)\in A$ 恰由 $x\in E^t(\{u:f(u)\in A_0\})$ 判断。第二行用项的公式翻译再沿 $t^*$ 搬运，和 101 式 (3) 相同。

因此对任何固定公式 $\varphi$，任意 $\vec y\in M_a^{<\omega}$，有

$$
       (V_L,\in,A)\models\varphi(\vec y)
                    \iff (B,\in,A^B)\models\varphi(t(\vec y)).
                                                               \tag{2}
$$

可同时有有限列这样的谓词参数。关键在于两张图对低处参数的作用不同，$c_t$ 不动它们，而 $d_t$ 正好按 $t$ 移动它们。

## 二　整批匹配

给任意 $(X_i:i\in V_L)$，每个 $X_i\subseteq V_L$。将其编码为

$$
                   A=\{(i,x):x\in X_i\}\subseteq V_L .
$$

取 $t\in\mathcal T_E$ 使 $A=t(A_0)$。对每个 $m<\omega$，有一张表 $F\in B$ 满足

$$
 \begin{gathered}
      F\restriction m=E\restriction m,\\
      \text{在 }B\text{ 内对无界多个目标 }b\text{ 存在}\\
          p:V_{L+\theta}\prec V_{b+\theta}^{B},
        \qquad\operatorname{crit}(p)=L,\quad p(L)=b,\quad U_p=U,\\
          E^p_j=F_j\quad(j<\omega),\qquad
          p(X_i)=\{x\in V_b^B:(i,x)\in A^B\}
                                      \quad(i\in V_L).
 \end{gathered}                                                  \tag{3}
$$

这里 $V_{L+\theta}$ 是外界的完整秩段，由 101 第一节保证。$P(L,U)$ 的低处数据在 $B$ 内齐全。因此 (3) 中的每张图都在 $B$ 内见证 **$10(L,U)$**。

证明。在 $(V_L,\in,A)$ 中考虑同一存在断言，把起点 $L$、测度 $U$、有限前缀 $E\restriction m$ 分别改为

$$
                         a,\quad U_t,\quad E^t\restriction m .
$$

此时输入写成 $\{x\in V_a:(i,x)\in A\}$，即 $X_i\cap V_a$，只对 $i\in V_a$ 使用。要求存在一张共同的整列表，和无界多个目标的实际外图，逐项符合 (3) 的低处版本。

该断言在 $V_L$ 中成立。整列可直接取 $E^t$，它在 $V_L$ 中。对任一 $s>t$ 取 $r=s^{-1}t$ 及 $b_0=\operatorname{crit}(s)$。有 $U_r=U_t$ 及 $E^r_j=E^t_j$ 对每个 $j$ 成立。又因 $A=t(A_0)$，对 $i\in V_a$ 有

$$
                t(X_i\cap V_a)=X_i,\qquad
                r(X_i\cap V_a)=X_i\cap V_{b_0}.
$$

各个 $b_0$ 无界，故得到所需断言。

现在 (2) 可用，因为传递的参数只是 $a,U_t,E^t\restriction m$，它们都在 $M_a$ 中。关于整列的是存在量词，不要求把实际的 $E^t$ 带入 $B_t$。高侧输入的切点变为 $L$，$(A^B)_i\cap V_L=X_i$，所以正好得到 (3)。

对每个 $i\in V_L$，(3) 还给出

$$
                  F_j(X_i)=E_j(X_i)\qquad(j<\omega).
                                                               \tag{4}
$$

因为 $(A^B)_i\cap M_L=E(X_i)$，可由常值项 $i$ 与任一集合种子按有序对编码直接验证。而 $b>L+\theta$，所以上述每个截段都已在目标的起点以下。

## 三　真正的缺口

由 101 第五节，尽管 (4) 对给定整批谓词同时成立，任何在 $B$ 内取得的 $F$ 都和 $E$ 有所不同。这排除了把指标集不加检验地从 $V_L$ 换成全部 $\mathcal P(V_L)$。按 (3) 也能看出，在 $B$ 内对每个 $m$ 都有一个完整的真实实现表和外界的 $E$ 共享前 $m$ 项。这里没有在 $B$ 内给出以 $m$ 为变量统一选取且逼近 $E$ 的一列。若有这种内部序列，逐项读出就会使 $E\in B$。

最后，目标 $V_{b+\theta}^{B}$ 是按 $B$ 计算的完整秩段。外界没有把它认成真正的 $V_{b+\theta}$。本篇给出的是一座传递 ZF 模型中指定临界点、指定支撑和可共同匹配的真实图。
