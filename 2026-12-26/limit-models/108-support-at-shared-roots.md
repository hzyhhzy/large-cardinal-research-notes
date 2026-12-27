# 共同根以前的支撑和临界点计数

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

为 [107](107-lift-from-generics.md) 的应用，把符号降一轮。沿用 [24](24-finite-factorization.md)、[迭代 35](../iterations/35-presentations.md)。设 $u\in N$ 是保 $X_*,k$ 的原底见证，允许恒等，

$$
   \widehat u:N\to T=M[L],\quad L=\widehat u(J),\quad
   \widehat u(v_i)=w_i,\quad u(x_i)=z_i,\quad u(\kappa_i)=\eta_i.
$$

原来的 $v_j$、新的 $w_i$ 是 $k$ 的真根，低图为 $x_j,z_i$。把它们看作 $Y=V_{\lambda_*}^P$ 上的图，正延拓在 $X_*$ 上，取值时省去正号。$k$ 的低图也简写作 $k$。

取 $r$ 足够大使 $N_r\subseteq T$。于是有两组非空有限支撑

$$
                 F_i=F^{\vec x}(z_i),\qquad
                 E_j=F^{\vec z}(x_j)\quad(j\ge r).
$$

按 [迭代 88](../iterations/88-low-support-equivalence.md)，可用低图的正延拓值域来检验。第二列按 $T$ 内的 $L$ 建立。所有低图的检验用同一 $X_*$。设 $p_F$ 表示 $x_j\ (j\in F)$ 的普通复合，下标小的在左。记 $q_I$ 为 $z_i\ (i\in I)$ 的相应复合。空复合为恒等。对有限 $I$ 置 $F(I)=\bigcup_{i\in I}F_i$，则

$$
                   p_{F(I)}[X_*]\subseteq q_I[X_*].               \tag{1}
$$

这是 [迭代 85](../iterations/85-tuples-and-ancestors.md) 的值域交公式。反向角色对换时，$E(J)$ 只用于下标全部 $\ge r$ 的有限 $J$。

## 1　阈值上的支撑

若 $I=\{i_0<\cdots<i_{l-1}\}$，$F(I)=\{j_0<\cdots<j_{m-1}\}$，则

$$
          m\ge l,\qquad \kappa_{j_h}\le\eta_{i_h}\quad(h<l).
                                                                    \tag{2}
$$

等长时两个元组逐项相同。事实上由 (1)，在 $P$ 中有 $q_I^{-1}p_{F(I)}$ 的初等分解，特别 $p_{F(I)}\ge q_I$ 在序数上逐点成立。比较 $\lambda$ 的像得到 $m\ge l$。再用

$$
               p_{F(I)}(\kappa_{j_h})=\lambda_h=q_I(\eta_{i_h}).
$$

两边等式均因较晚的因子不动此临界点，本项送到 $\lambda$，较早各项在 $\lambda_n$ 上逐次升一。等长刚性由 iterate 85。

若 $x_a=z_b$，对每个 $I\subseteq b$ 仍写 $l=|I|$，改记 $m=|F(I)\cap a|$。有

$$
 \begin{split}
              &m\ge l,\\
              &m=l\quad\Longrightarrow\quad
         p_{F(I)\cap a}|V_{\kappa_a}^P=q_I|V_{\kappa_a}^P,\quad
         \kappa_{j_h}=\eta_{i_h}\quad(h<l).
 \end{split}                                                       \tag{3}
$$

这里允许 $F(I)$ 的别的项越过 $a$。把 $a,b$ 这两个下标加到两边，用 $F_b=\{a\}$，得到

$$
                h=q_{I\cup\{b\}}^{-1}p_{F(I)\cup\{a\}} .
$$

它在 $X_*$ 上初等。以共同临界点 $\delta=\kappa_a=\eta_b$ 为输入，两复合的值分别为 $\lambda_l,\lambda_m$，故 $m\ge l$。等号时 $h(\delta)=\delta$。在 $P$ 中 $\delta$ 是不可达基数，由局部 Kunen 论证，$h$ 在 $V_\delta^P$ 上恒等。确实若临界点低于 $\delta$，临界列上确界也低于 $\delta$，于是给出 $Y$ 内更低秩的非平凡 $V_{\gamma+2}$ 自嵌入。这证明两个复合在 $V_\delta^P$ 上一致。遗留因子均在相应输入上恒等，故得 (3) 中第一项等式，再由 (2) 的像公式得第二项。

对换两组并用 $E$ 时，要求 $a\ge r$ 且所取 $J\subseteq[r,a)$，此时 $E_a=\{b\}$。如取 $I=b$ 或 $J=[r,a)$，对非平凡 $u$ 及其非平凡补因子 $d$ 有

$$
                        b<a<b+r
$$

对充分晚的共同项成立。这里直接用 $d u=J^{\circ r}$ 在 $\kappa_b$ 上也可得相同严格界，因不可达点在临界点以后必被严格移动。

## 2　有限个早期支撑最终消失

对每个 $m$ 有

$$
 \begin{split}
        &F_i\cap m=\varnothing\quad\text{对充分大的 }i,\\
        &E_j\cap m=\varnothing\quad\text{对充分大的 }j .
 \end{split}                                                       \tag{4}
$$

例如 $x_h\ (h<m)$ 均在足够晚的 $z_i[X_*]$ 中，因为 $X_*=\bigcup_i I_i^L[X]$ 而 $I_i^L[X]\subseteq z_i[X_*]$。于是对这些 $i$ 和任意 $\xi\in X_*$，

$$
      x_h(\xi)\in z_i[X_*]\quad\Longleftrightarrow\quad
                               \xi\in z_i[X_*].
$$

用值域初等性及唯一原像即可。对 $p_{F_i}$ 的值域从左向右去掉 $m$ 以下全部因子，仍得到值域包含。由最小支撑得第一行。第二行对称。特别

$$
      i\in E(F_i)\quad(i\text{ 充分大}),\qquad
      j\in F(E_j)\quad(j\ge r),
$$

这是把 (1) 连用两次。

## 3　使共同项差值稳定的一个充分条件

写 $x_{a(n)}=z_{b(n)}$，两列均严格递增。若无穷多个 $n$ 满足

$$
             F_i\cap a(n)=\varnothing\qquad(i\ge b(n)),            \tag{5}
$$

则每个这样的 $n$ 和每个 $m>n$ 满足

$$
                  a(m)-b(m)\ge a(n)-b(n).
$$

取 $I=[b(n),b(m))$ 在共同项 $m$ 处用 (3) 即得。若 (5) 对所有充分大的 $n$ 成立，则由整数差有界得最终平移。特别，若一对相邻共同项的差值下降，必有

$$
   b(n)<i<b(n+1),\quad j<a(n),\qquad j\in F_i .                    \tag{6}
$$

这里 $i=b(n)$ 不可能贡献，因为其支撑单项。上升时有交换两边角色的相应结论。

(4) 只控制固定的 $m$，不能让 $m$ 随共同项改变。(5) 中的整段独立性还未由 $x_{a(n)}\in z_i[X_*]$ 对 $i>b(n)$ 导出。这个单独的值域条件只允许从左侧剥掉已经排在最前的相应因子。
