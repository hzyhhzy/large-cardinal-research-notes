# 70　一张测度上的所有有限分离元组，同时延伸成交换的实际图

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

在 [68](68-stable-large-sets-of-actual-roots.zh-CN.md) 以来的两图构造上，现假设有 [固定方程分支 07](../stronger-ranks/07-stationary-equations.md) 的一族 K，所在封闭高度记为 $\Lambda$，共同临界点 d，首跳无界。使用两条方程，只需无界，不要求平稳。写 $i<j$ 表示首跳严格递增。以 $\mathcal T_d$ 表示 68 的实际局部图。定义分离次序

$$
              t\ll u\quad\Longleftrightarrow\quad
                             \alpha_t+\omega+4<c_0^u .
$$

若需有限元组的全部编码都在 $V_{c_0^u}$ 中，可将左侧的余量换成 $\alpha_t+\omega\cdot2$。以下采用后一余量。相关临界点均为封闭高度，因此两种余量在所用元组上一致。

## 一　不同位置共用同一张实际图测度

对 $i\in K$，记 $\delta_i=\sup_n i^n(d)$，$s_i=i|V_{\delta_i+\omega}$。取任一 $h>i$，置

$$
       \mathcal W_i=\{Y\subseteq\mathcal T_d:s_i\in h(Y)\}.
$$

这是 68 的 $W^*$，且与 h 无关。确实对 $h<h'$，有 $h'(Y)\cap V_{h(d)}=h(Y)$。同首跳的两图可同一个更晚成员比较。又 $\delta_i+\omega\cdot2<h(d)$，因为 $h(d)$ 封闭且被 i 固定。

各 $\mathcal W_i$ 属于 $V_{d+2}$。按 $\Lambda$ 封闭，有一张 $\mathcal W$ 在首跳无界的子族 $K_*$ 中共同出现。否则按各测度取其可能首跳的上确界，再同时越过这些界即可矛盾。此处不选出无穷多张图。

$\mathcal W$ 有如下性质。若 $\mathcal W$ 几乎处处给定非空的 $B_t\subseteq V_{c_0^t}$，则有同一个 x 使 $x\in B_t$ 在大集上成立。在实际种子 $s_i$ 处 $c_0^{s_i}=d$，取一个 $x\in V_d$，沿 h 即可读回。故特别有对角交

$$
  X_z\in\mathcal W\quad(z\in V_d)
  \quad\Longrightarrow\quad
  \{t:(\forall z\in V_{c_0^t})\ t\in X_z\}\in\mathcal W .
\tag{1}
$$

否则以坏标签为 $B_t$ 取一个共同反例。首坐标还在 d 中无界，见 66。

## 二　从边际确定联合分布

记 $\mathcal W^k$ 为按从左到右的坐标顺序嵌套的有限 Fubini 幂。对任一 $R\in\mathcal W^k$ 都有 $Y\in\mathcal W$，使 Y 内所有 $\ll$ 递增的 k 元组都属于 R。

对 k 归纳。设有 $k+1$ 个位置。先对使末项截面为大集的前缀作归纳，得到 $Y_0$。把属于 $Y_0$ 的所有分离前缀作为 (1) 的标签，用相应末项截面作为大集；无效标签填全集。再把所得对角交与 $Y_0$ 相交即可。所需编码在前述余量内。没有一起选取各截面的同质集。

因此只要一张联合超滤的各边际都是 $\mathcal W$，并集中于分离 k 元组，它就等于 $\mathcal W^k$。因为上段的 Y 对应的各坐标大事件有大交。反向，$\mathcal W^k$ 本来就集中于分离元组，逐个后续位置只要求越过一项低秩余量。

## 三　同时给出联合种子的实际图

在 K 中取

$$
         j_0<k_0<j_1<k_1<\cdots<j_{m-1}<k_{m-1}<h,
                        \qquad k_\ell\in K_* .
$$

这次只有有限多项。令

$$
        r_\ell=j_\ell\cdot k_\ell,\qquad
        p_\ell=j_\ell(d),\qquad
        t_\ell=j_\ell(s_{k_\ell}).
$$

应用均可在有限多张图的共同固定极限高度上计算。于是

$$
 \operatorname{crit}(r_\ell)=p_\ell,\qquad
 r_\ell(p_\ell)=k_\ell(d),\qquad
 t_\ell=r_\ell|V_{\alpha_{t_\ell}+\omega}.
$$

这里 $\alpha_{t_\ell}=j_\ell(\delta_{k_\ell})$，即 $r_\ell$ 的临界列极限。各 $r_\ell$ 固定 $b=h(d)$ 和全部 $h(X)$，$X\subseteq V_d$。这是因为 $j_\ell,k_\ell$ 各自固定这些集合，应用保持共同不动元。

若 $\ell<a$，则

$$
                  r_a\cdot r_\ell=r_\ell,\qquad
                  r_a\circ r_\ell=r_\ell\circ r_a .
\tag{2}
$$

前式用第二条方程使 $r_a$ 保持 $j_\ell,k_\ell$，再用应用的左分配律。后式由应用的定义。又 $r_\ell$ 固定 $p_a$，故 $\alpha_{t_\ell}<p_a$，有序元组分离。事实上 $r_\ell$ 固定 $r_a$ 的整条临界列，因它固定起点且与 $r_a$ 交换。这里并未说 $r_\ell$ 保持整张 $r_a$。

对 $Y\subseteq\mathcal T_d$，

$$
                  t_\ell\in h(Y)
                   \quad\Longleftrightarrow\quad s_{k_\ell}\in h(Y)
                   \quad\Longleftrightarrow\quad Y\in\mathcal W,
$$

因为 $j_\ell$ 固定 $h(Y)$。所以由 h 及 $(t_\ell:\ell<m)$ 给出的真实联合超滤恰为 $\mathcal W^m$，由第二节可知。这个计算不要求 $j_\ell$ 固定那些后来的局部整图。

## 四　同一个大集上的同时延伸

给定 $A\subseteq V_d$ 和 $Y\in\mathcal W$。有 $P\in\mathcal W$、$P\subseteq Y$，使任意有限分离元组 $(t_\ell:\ell<m)$ 来自 P 时，都有任意高的极限 $\Gamma<\Lambda$ 和同一高度上的实际初等自图 $q_\ell:V_\Gamma\prec V_\Gamma$，满足

$$
 \begin{gathered}
       q_\ell\supseteq t_\ell,\quad q_\ell(d)=d,\quad
                     q_\ell(A)=A,\quad q_\ell(Y)=Y,\\
       q_a\cdot q_\ell=q_\ell,\qquad
       q_a\circ q_\ell=q_\ell\circ q_a\quad(\ell<a).
 \end{gathered}
\tag{3}
$$

还能要求 $q_\ell$ 逐点固定每张别的图的临界列。对任意 $m$，在第三节的实际种子处取 $r_\ell$ 的充分高共同固定极限段即可。取这样的段有一项细节。可先取超过任意指定界的共同固定点 $\nu$，令 $\Gamma=\nu+\omega$。各图还共同固定 $\nu+k$，故在该段内的应用确为原应用的限制。取共同固定点只需对有限多张图交替上移至可数上确界。于是同一 $m$ 的要求在 $\mathcal W^m$ 下成立。

每个 m 都能用第二节缩成一个大集。为避免选择这些集合，第二节的构造本身可用所有好前缀及其末项截面来作，逐步取对角交，因而对每个输入有一个明确的大集。再作可数交并与 Y 相交即得 P。

最后可用 68 第二节将 P 继续缩为稳定族，(3) 对所有保留的分离元组仍成立。稳定族的单点见证还可在充分晚的应用尾图下保持这最后的整个族。此时没有要求每个有限元组在 (3) 所用的同一批见证也保持最后全族，更没有一次选出在所有元组上相容的高处延伸。
