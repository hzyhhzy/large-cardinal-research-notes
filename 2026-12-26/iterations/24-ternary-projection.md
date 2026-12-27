# 任意见证下的三元非坐标投影

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

使用 [20](20-rk-root-correspondence.md) 和 [23](23-iterated-root-support.md)。这里 $J$ 是任意原始适当见证，$\mu=\mu_J$。本稿不需要低秩 HOD 假设，也不需要先把 $J$ 作多次普通复合。三元因子来自上一级对 $J_1\cdot J$ 的计算。

## 1. 显式公式

对低图 $x,y,z\in X$，令

$$
        f(x,y,z)=(z^+)^{-1}\big(x^+(y)\big).
        \tag{1}
$$

即解 $z^+(u)=x^+(y)$。若所用低图不合格或无唯一解，取固定默认值。所用 $+$ 为由有界限制拼出的低图延拓。可在 $M$ 给出此函数，不含特殊的嵌入参数。

**定理。** $f_*(\mu^{\otimes3})=\mu$。几乎处处，输出的临界点严格大于三个输入临界点，故这是非坐标投影。

记 $a_i=J_i|V_\lambda$，$a=a_0$。在 $J^{\circ3}$ 上的三个标准种子为

$$
          t_0=J_2(J_1(a)),\qquad t_1=J_2(a_1),\qquad t_2=a_2 .
$$

导出 $\mu^{\otimes3}$，见 [21 §2](21-block-powers.md) 的计算。将 (1) 作用于该组，$J_2$ 的逆读消去共同的外层，得到

$$
            J^{\circ3}(f)(t_0,t_1,t_2)=u(a_1),\qquad
            u=J_1\cdot J .
$$

设 $h=u\circ J$。由于 $u\circ J_1=J_1\circ J$，

$$
      h\circ J=u\circ J_1\circ J
        =J_1\circ J^{\circ2}=J^{\circ3}.
$$

因此对每个 $A\subseteq X$ 属于 $M$，

$$
       u(a_1)\in J^{\circ3}(A)
        \iff h(a)\in h(J(A))
        \iff a\in J(A).
$$

这就证明了投影公式。计算只需在 $H$ 上，$N$ 中的所有 $X$ 子集和所用的有限关系均由 $M$ 给出。

三个标准种子的临界点分别为 $\kappa_0,\kappa_1,\kappa_2$。输出临界点 $u(\kappa_1)$ 严格在 $\kappa_2$ 和 $\kappa_3$ 之间，因为 $u(\kappa_0)=\kappa_2$，$u(\kappa_2)=\kappa_3$。再用种子即得几乎处处的断言。

## 2. 首次极限的读法

对 $a<b<c$，在首次极限上用同一公式得到低图 $f_*(x_a,x_b,x_c)$。这里 $f_*$ 只在本段用作 $P$ 中按同一公式定义的函数，非推前记号。它有真提升 $w_{abc}\in O_{\{a,b,c\}}$，并满足

$$
       w_{abc}\cdot w_{abc}=k,\qquad
       v_c\cdot w_{abc}=v_a\cdot v_b=z_{\{a,b\}},
       \qquad
       \operatorname{crit}(w_{abc})=v_c^{-1}(\rho_{\{a,b\}}).
       \tag{2}
$$

先用 20 §2 及低图唯一性在 $(0,1,2)$ 证明，然后用 [26 §3](../main/26-independent-roots.md) 的有限删项平移。等价地，设 $w'=u\cdot J_1$，则 $w'\circ h=h\circ J$，$w'\cdot w'=u\cdot J_2=J_3$。最后一式用 $u\circ J_1=J_1\circ J$ 作用于 $J_1$。故 $I_3\cdot w'$ 正是 $w_{012}$。又 $u\cdot J_2=J_3$ 给出相应扩展作用将 $I_2$ 送到 $I_3$，所以此根也是混合超幂下 $v_1$ 的像。

(2) 的临界点在 $(\kappa_c,\kappa_{c+1})$ 内。按 23 的字典序，这些临界点先按 $c$ 递增，再按 $(a,b)$ 的字典序递增。因此长度 $r$ 的支撑除了原来的 $r$ 张根，还至少有 $\binom r3$ 张不同的根。若 $w_{abc}\in D_A$，则 $a,b\in A$，因为 (2) 给出 $z_{\{a,b\}}\in D_{A\cup\{c\}}$，再用 23 的精确支撑即可。

## 3. 非相邻的原始下标

固定 $i\ge1$，$r=i+2$。令 $u=J_i\cdot J$，$h=u\circ J^{\circ i}$。同样有

$$
       h\circ J=u\circ J_i\circ J^{\circ i}
        =J_i\circ J^{\circ(i+1)}=J^{\circ(i+2)} .
$$

其中 $J_i\circ J^{\circ i}=J^{\circ(i+1)}$，末式在右端再复合一次 $J$ 即得。$u(\kappa_i)$ 位于 $(\kappa_{i+1},\kappa_{i+2})$，这次用 $u(\kappa_{i-1})=\kappa_{i+1}$ 和 $u(\kappa_{i+1})=\kappa_{i+2}$。

相应投影的一种统一公式如下。对输入 $t_0,\ldots,t_{r-1}$ 从右向左恢复

$$
    s_{r-1}=t_{r-1},\qquad
    s_j=\big((s_{r-1}\circ\cdots\circ s_{j+1})^+\big)^{-1}(t_j).
$$

输出 $(s_i^+(s_0))^+(s_i)$，坏输入仍用默认值。对 $J^{\circ r}$ 的标准种子 $t_j=J_{j+1,r}(a_j)$，每个 $s_j$ 恰为 $a_j$，故输出 $u(a_i)=h(a)$。用上一式即得推前为 $\mu$。当 $i=1$ 时，$s_1^+(s_0)=(t_2^+)^{-1}(t_0)$，$s_1=(t_2^+)^{-1}(t_1)$，合并为 (1)。

在首次极限上 $I_r(u(a_i))$ 给出相应的低图。由于 $u\cdot J_{i+1}=J_{i+2}$，其真提升是 $v_i$ 经 $u$ 的混合超幂所得的像。
