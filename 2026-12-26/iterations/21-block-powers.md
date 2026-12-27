# 普通复合给出的分块反例

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

这里改变起始见证。结论否定了一个可能的中间命题，即任意起始见证下，长度 $r$ 的支撑恰容纳 $r$ 张平方根。没有得到 I0 的矛盾。

对每个自然数 $m\ge 1$，从同一 $J:M=L(X)\to M$ 取 $K$ 为普通复合 $J^{\circ m}$ 的适当化。按 [Schlutzenberg，命题 3.5](https://arxiv.org/pdf/2006.01077)，适当化保持 $H=L_\Theta(X)$ 上的图。下文无上标的记号仍对应 $J$，上标 $K$ 的才对应 $K$。所有有关映射等式只需在 $H$ 或首次极限的 $H_*$ 上成立。

令

$$
 B_i=[mi,mi+m),\qquad B_A=\bigcup_{i\in A}B_i .
$$

对有限非空 $S\subseteq\omega$ 令 $g_S$ 为按递增指标排列的各 $v_j$ 的普通复合，较小指标在左。则

* $N^K=N$，首次极限的 $P^K=P$、$G^K=G$，且 $k^K=k^{\circ m}$。
* $v_i^K=g_{B_i}$，$O_F^K=O_{B_F}$ 对有限 $F$ 成立，$D_A^K=D_{B_A}$ 对任意 $A$ 成立。
* $g_S\cdot g_S=k^K$ 对每个 $m$ 元集 $S$ 成立，$P[g_S]=O_S$。故 $r$ 元支撑 $F$ 的 $O_F^K$ 内至少有 $\binom{mr}{m}$ 张不同的根。
* 对无限 $A$，也有 $M_A^K=M_{B_A}$。

## 1. 迭代分块

$K$ 与 $J$ 在 $\Theta$ 下的序数固定点完全相同。在 $N^K$ 中这些固定点无界，结合 $J$ 的低图，沿共同固定的好层恢复 $J|H$，见 [15 §1](15-finite-lifts-and-forcing.md)。反向包含由有限复合，故 $N^K=N$。

记 $u_0=u$，$u_{i+1}=u_i\cdot u_i$。由应用基本等式可得

$$
 u^{\circ m}=u_{m-1}\circ\cdots\circ u_0,\qquad
        u^{\circ m}\cdot u=u_m,\qquad
        u^{\circ m}\cdot (u^{\circ m})=u_m^{\circ m}.
$$

第二式在第一式上逐项作应用。第三式用应用保持普通复合。这些计算也可先限制低图完成，再用相同基底和 [26 §1](../main/26-independent-roots.md) 的一致性识别整图。

因此 $K_i=J_{mi}^{\circ m}=J_{mi+m-1}\circ\cdots\circ J_{mi}$。$K$ 在 $H$ 上的直极限就是 $J$ 迭代抽出编号 $0,m,2m,\ldots$ 的共尾子系统，故 $I_i^K|H=I_{mi}|H$，$X_*^K=X_*$，于是 $P^K=L(X_*)=P$。在低图上

$$
                 I_0^K(K|V_\lambda)
              =  I_0((J|V_\lambda)^{\circ m})=i_*^{\circ m}.
$$

故 $k^K=k^{\circ m}$。这里和下文所需的唯一性可在同一 $N$ 中使用。用共同固定点恢复 $k$ 得 $G^K=G$。

由 [28 §1](../main/28-finite-support.md) 的 $b_{t,j}$ 及 [20 §1](20-rk-root-correspondence.md) 的移项，取 $t=mi+m$ 得

$$
 v_i^K=b_{t,mi}^{\circ m}
      =b_{t,t-1}\circ\cdots\circ b_{t,mi}
      =v_{mi}\circ\cdots\circ v_{t-1}.
$$

第一式两侧低图都是 $I_t((J_{mi}|V_\lambda)^{\circ m})$，最后一步逐次把最左因子移到右端。

任意 $m$ 元集 $S$ 是 $B_0$ 在有限次删项平移下的像。该平移保持 $k$ 而逐项移位 $v_i$，故 $g_S\cdot g_S=k^{\circ m}$。由 15 §1，$P[g_S]=O_S$。这些模型对不同 $S$ 互异，由 [26 §4](../main/26-independent-roots.md)。于是这些根两两不同。

每个 $v_i^K$ 都恰可生成 $O_{B_i}$，给出 $O_F^K=O_{B_F}$。在 $D_A^K$ 中逐块恢复各 $v_j$ 后，也能用 $M$ 中的全低图序列和提升唯一性构成整条 $B_A$ 序列，故 $D_A^K=D_{B_A}$。对 $B_F$ 的 $m$ 元子集逐一计数即得下界。

## 2. 种子测度的同构

在 $N$ 写 $\mu=\mu_J$，$\nu=\mu_K$，$a=K|V_\lambda$。对 $0\le j<m$ 定义

$$
      t_j=J_{m-1}\circ\cdots\circ J_{j+1}(i_j),\qquad
      \bar t=(t_0,\ldots,t_{m-1}) .
$$

这里 $i_j=J_j|V_\lambda$。如 [20 §1](20-rk-root-correspondence.md)，$m$ 步扩展超幂的种子组为 $\bar t$，在 $H$ 上的作用为 $K$，从 $\bar t$ 导出的测度是 $\mu^{\otimes m}$。由最后一步开始逐层合并代表函数，有 $L:X^m\to X$ 属于 $M$ 使

$$
                       K(L)(\bar t)=a .
$$

反过来 $K$ 已适当化，故有 $R:X\to X^m$ 属于 $M$ 使

$$
                       K(R)(a)=\bar t .
$$

只用 $H$ 上的等式，因为所有这些低秩函数都属于 $H$。由两种种子计算，

$$
               L_*(\mu^{\otimes m})=\nu,\qquad R_*(\nu)=\mu^{\otimes m},
$$

且两复合在相应测度下几乎处处恒等。

所以 $\nu^{\otimes r}$ 先逐块应用 $R$，再从 $mr$ 项中递增抽取任意 $m$ 项，最后应用 $L$，就给出到 $\nu$ 的投影。每个有序抽取的分布都是 $\mu^{\otimes m}$。$\mu$ 非主，故几乎所有 $mr$ 项互不相同，且各个选中的组都在 $R\circ L$ 恒等的集合中。不同抽取得到不等价的投影。再用 20 §2 得到第 1 节同样的计数下界。没有用 20 §3 的低秩 HOD 假设。

## 3. 低图的统一逐块解码

记 $T_i=J_{mi-1}\circ\cdots\circ J_0$，$T_0$ 为恒等。由应用关系，$T_i\cdot J_j=J_{mi+j}$。将 $K(R)(a)=\bar t$ 先沿 $T_i$ 再沿 $I_{mi+m}$ 搬运。左边的函数变为

$$
  I_{mi+m}(T_i(K(R)))
   = I_{mi+m}(K_i(T_i(R)))=I_0(R).
$$

种子变为 $I_{mi+m}(T_i(a))=x_i^K$，右侧元组的第 $j$ 项变为

$$
 I_{mi+m}\big(J_{mi+m-1}\circ\cdots\circ J_{mi+j+1}(i_{mi+j})\big)
 =x_{mi+j}.
$$

同样计算 $L$，得到所有 $i$ 同时满足

$$
          I_0(R)(x_i^K)=\vec x|B_i,\qquad
          I_0(L)(\vec x|B_i)=x_i^K .
$$

元组按自然顺序重编号。两张解码表都在 $P$，故 $G[\vec x_A^K]=G[\vec x_{B_A}]$，如所需。
