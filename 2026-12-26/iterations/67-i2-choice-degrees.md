# I2 全宇宙迭代也有同一选择障碍

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

取外部 ZFC 中的 I2 见证 $u:V_\lambda\to V_\lambda$。这里采用 [Andretta–Dimonte，定理 2.4、引理 3.7 和命题 3.8](https://arxiv.org/pdf/1712.03877#page=4) 的表述。按见证所导出的有界种子延伸子作标准迭代

$$
    i_{n,m}:\mathcal V_n\to\mathcal V_m,\qquad
     \mathcal V_0=V,\qquad n\le m\le\omega.
$$

用 $V_\lambda$ 的单个种子和 $V_\lambda$ 上的函数表示各单步的元素。令 $u_n=i_{n,n+1}|V_\lambda$，$T_n=V_{\lambda+1}^{\mathcal V_n}$，$\kappa_n=\operatorname{crit}u_n$，$W=\bigcap_{n<\omega}\mathcal V_n$。有 $u_{n+1}=u_n\cdot u_n$。以下不要求 $u^+$ 是 I1。

## 1. 缺失的低图

有

$$
           u_n\in T_n\setminus T_{n+1}.
                                                                    \tag{1}
$$

因为 $u_n$ 由当前延伸子按集合限制取得，故属于 $T_n$。若还在 $T_{n+1}$，在 $\mathcal V_{n+1}$ 中从 $u_n$ 和 $i_{n,n+1}(z)$ 即可反读每个 $z\subseteq V_\lambda$、$z\in\mathcal V_n$，具体取

$$
            z=\{y\in V_\lambda:u_n(y)\in i_{n,n+1}(z)\}.
$$

于是 $T_{n+1}=T_n$。故 $i_{n,n+1}|T_n$ 是 $T_n$ 的初等自嵌入，且这张图可在 $\mathcal V_n$ 中用 $u_n$ 的自然延拓得到。因此它在该层给出 I1。

同时 $T_{n+1}$ 的每一项是 $i_{n,n+1}(f)(c)$，其中 $f:V_\lambda\to T_n$ 属于 $\mathcal V_n$，$c\in V_\lambda$。这是有界种子延伸子的定义，所用函数可在坏输入处改成默认值。所有这样的函数都可平坦编码于 $T_n$，故 $T_{n+1}$ 等于该 I1 见证在 [57](57-i1-bounded-ultrapower.md) 的 $R(u_n)$。而 57 给 $u_n\notin R(u_n)$，矛盾。

## 2. 选择失败及不适用的强迫结论

每个 $\mathcal V_m$ 从当前延伸子作有限继续迭代，算出同一交 $W$。因此按 [62](62-i1-intersection.md) §1 有 $W\models\mathrm{ZF}$，且 $V_{\lambda+1}^W=\bigcap T_n$。由 (1)，[65](65-choice-failure.md) 的同一个族

$$
                   H(f)=[\langle u_n|V_{\kappa_{f(n)}}\rangle]_{=^*}
$$

在 $W$ 中，且仍有

$$
   H|\mathcal F\text{ 在 } W\text{ 有选择函数}
                  \iff\mathcal F\text{ 在 }\omega^\omega\text{ 中有最终上界}.
$$

因为 65 只用每层含 $u_n$ 和它的各次自应用、交含 $V_\lambda$ 及所有有限改动，最后用 (1)。特别 $W$ 不满足 $\mathrm{AC}_{\mathfrak b}$，不可能是 $\mathcal V_\omega$ 的通常集合强迫泛型扩张。

## 3. 单张低图恢复完整的有限阶段

令 $\lambda'=i_{0,\omega}(\lambda)$，$Y'=V_{\lambda'}^{\mathcal V_\omega}$，$d_n=i_{n,\omega}|V_\lambda$。若 $B$ 为传递 ZF 内模型，满足

$$
           \mathcal V_\omega\subseteq B\subseteq V,
               \qquad u_n\in B,
$$

则

$$
                            \mathcal V_n\subseteq B .
                                                                    \tag{2}
$$

不要求 $\mathcal V_\omega$ 是 $B$ 中的可定义类。

先在 $B$ 中由 $u_n$ 及其有限次自应用作 $V_\lambda$ 上的直极限。$V_\lambda$ 在 $Y'$ 内，迭代均为集合图的自然延拓，良基坍缩绝对。得到 $d_m$ 的整列，$m\ge n$。由于 $Y'=\bigcup_{m\ge n} d_m[V_\lambda]$，且 $\lambda\to V_\lambda$ 的双射在 $Y'$ 中，故 $B$ 中有 $\lambda$ 到 $Y'$ 的满射。

对任何 $z\in T_n$，$i_{n,\omega}(z)$ 属于 $\mathcal V_\omega$。在 $B$ 用 $d_n$ 反读 $z$，更确切地有

$$
          T_n=\{d_n^{-1}[y]:y\in V_{\lambda'+1}^{\mathcal V_\omega}\}.
$$

反向用 $d_n,y$ 都在 $\mathcal V_n$ 中。因此 $T_n$ 是 $B$ 中的一个集合。$\mathcal V_n$ 中从 $V_\lambda$ 到 $Y'$ 的全体函数也组成 $B$ 中的一个集合，因为上述满射在两模型中都可用同一参数计算，借助它和最小原像，这些函数恰可由 $T_n$ 中的平坦关系码解出。

对任何 $\mathcal V_n$ 中的 $f:V_\lambda\to\mathrm{Ord}$，$B$ 包含其全部值组成的一个旧覆盖。事实上每个 $\alpha$ 都有

$$
      \alpha=i_{n,\omega}(p)(c),\qquad
           c\in Y',\quad p:V_\lambda\to\mathrm{Ord}\text{ 属 }\mathcal V_n.
$$

这是因为有限阶段的种子可合成一个种子，再把该表示送到极限。具体地，把下一步表示中的函数用前一步的像在某个种子上的值写出，两个种子经有限配对合并。若所得代表只在部分输入处取序数，坏处改为零。用 $\mathcal V_n$ 的选择同时为所有 $f(x)$ 取此表示。将函数表本身送到极限，在 $Y'$ 的所有输入和种子上求值，得到 $\mathcal V_\omega$ 内至多 $\lambda'$ 大小的序数集合覆盖整个 $\operatorname{ran} f$。取它的一张 $Y'$ 枚举 $e$，有 $e\in B$。于是 $f=e\circ h$，其中 $h:V_\lambda\to Y'$ 在 $\mathcal V_n$，由上一段 $h\in B$。对固定的目标序数 $\alpha+1$，还可把这些函数全体同时取出。只取 $e\in({}^{Y'}(\alpha+1))^{\mathcal V_\omega}$，这个域作为一个集合属于 $B$。将其成员与上一段所得的所有 $h$ 复合，正好得到 $({}^{V_\lambda}(\alpha+1))^{\mathcal V_n}$。

现在对任意序数 $\alpha$，在 $B$ 内构造 $i_{n,\omega}|(\alpha+1)$。对全体 $p:V_\lambda\to\alpha+1$ 及 $c\in Y'$ 的代表取序数比较商。比较 $(p,c)$ 与 $(q,d)$，只需检验

$$
          (c,d)\in i_{n,\omega}(\{(x,y):p(x)<q(y)\}).
$$

右方由 $d_n$ 的自然延拓计算。按上一段，所用函数恰好与 $\mathcal V_n$ 一致。比较商的序型为 $i_{n,\omega}(\alpha)+1$，因为每个不大于该像的序数都有同样的有界值表示。常值代表的位置给出所要的序数图。

对 $\mathcal V_n$ 中每个序数集 $a\subseteq\alpha$，其 $i_{n,\omega}$ 像在 $B$，用刚恢复的序数图求逆得到 $a\in B$。$\mathcal V_n$ 满足选择公理，所以每个集合都可用序数上的良基外延关系编码，坍缩绝对，得 (2)。

## 4. 选择函数恰好给出一个有限阶段

这里 $W$ 及各 $\mathcal V_n$ 取自本稿，而非一般稀疏模型。若

$$
       W\subseteq B\subseteq V,\qquad B\models\mathrm{ZF}
$$

是传递内模型，$\mathcal F\subseteq\omega^\omega$ 无界，则

$$
 B\text{ 有 }H|\mathcal F\text{ 的选择函数}
        \iff (\exists n)\ \mathcal V_n\subseteq B.
                                                                    \tag{3}
$$

正向用 65 §2 的门槛函数把一张 $u_n$ 放入 $B$，再用 (2)。反向在该 $\mathcal V_n$ 内已可选取，因为它是 ZFC 模型，$H|\mathcal F$ 在其中。

每个 $n$ 都可实现。取 $c_n(f)$ 为从下标 $n$ 起使用真正的限制，前面一律填空。$c_n\in\mathcal V_n$，且 $u_n$ 正是所有第 $n$ 项之并，若该坐标的值域在 $\mathcal F$ 上无界。对 $\mathcal F=\omega^\omega$ 此条件总成立。故含 $W,c_n$ 的最小传递 ZF 内模型就是 $\mathcal V_n$。特别，在 $W$ 和 $V$ 之间，没有一个最小的满足 $\mathrm{AC}_{\mathfrak b}$ 的传递 ZF 内模型，所有这种模型的交恰为 $W$。

## 5. 先前的选择失败

[Koepke 1999，原文 §§3–6](https://www.researchgate.net/publication/237471836_An_Iteration_Model_violating_the_Singular_Cardinals_Hypothesis) 在不同的延伸子假设及 GCH 下，取有限迭代的交，并以模有限的序数逆像列在其 $\lambda^{++}$ 给出无选择函数的族。其第 6 节同时记载了较短长度的选择和依赖选择。这里的 $H$ 以无界实数族为指标，来自临界列附近的低图截段，判据 (3) 使用的是秩入秩情形下的低图恢复。未作一般交模型选择失败的首创声明。
