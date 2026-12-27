# 两个交错前缀的左除

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

沿用 [40](40-incomparable-low-bases.md) 的低秩解释，先只取有限参数。设

$$
              a_0<\dots<a_{l-1}<b<a_l<\dots<a_{l+n-1},
                          \qquad l,n\ge1 ,
$$

并记 $S=\{a_j:j<l\}$，$C=\{a_j:n\le j<n+l\}$，$D=S\cup C\cup\{b\}$。$S,C$ 可以相交，也可以隔开。

**命题。** 有唯一 $H_*$ 上的 $k$ 的真根 $w$ 满足

$$
                  g_C\cdot w=g_S\cdot v_b .
                  \tag{1}
$$

它属于 $N$，并有

$$
  w\in D_E\iff D\subseteq E,\qquad
  \kappa_{a_{n+l-1}}<\operatorname{crit}(w)<\kappa_{a_{n+l-1}+1}.
$$

注意若 $n>l$，两个前缀之间的中间坐标不出现在 $D$ 中。

## 1. 存在及上界

取任意余有限的 $A$，其初段正是上述 $a_j$ 且 $b\notin A$。此时 $F=J_0^A$ 作用于整个 $M$，保持 $X_*,k$。记 $F^{\circ n}$ 的混合提升为 $U_n$。则

$$
                    w=U_n(v_b)
$$

是所需真根，低码为 $F^{\circ n}(x_b)$。事实上 $g_S(x_b)$ 在 $F$ 的首次极限初始值域内，故被 $F$ 固定，如 40 §1。$F^{\circ n}$ 将保留根按编号前移 $n$ 项，给出 (1) 的低图等式，因提升唯一性即得 (1)。由低图单射它唯一，故与 $A$ 后续选择无关。取 $a_{n+l}=a_{n+l-1}+1$，看 $F^{\circ n}$ 对 $\kappa_{a_{l-1}}<\kappa_b<\kappa_{a_l}$ 的作用，即得临界点区间。

由 (1) 和左除，$w\in D_D$。若 $n>l$，中间不用的 $a_j$ 还可以任意选择，最终结论只依赖有足够的位置完成这一组有限下标。

## 2. 支撑下界

若 $w\in D_E$，由 [17 §4](17-ordinal-root-test.md) 有 $w\in O_L$ 对某个有限 $L\subseteq E$ 成立。因此按 [26](26-common-application.md) 有 $w\circ g_L=k\circ g_L$ 于 $Y$ 上。施 $g_C$ 并用 (1)，得到

$$
          (g_S\cdot v_b)\circ g_C\circ g_L
                        =k_l\circ g_C\circ g_L \quad\text{于 }Y .
$$

沿足够晚 $I_R$ 下移如 40 §§3–4，按 [主 32 式 (7)](../main/32-linear-support.md) 得到

$$
              n_{H_b}L_{B_C}L_{B_L}=0.
$$

因 $L_{B_L}$ 的值域是 $n_i$（$i\in L$）的共同核，$\mu=n_{H_b}L_{B_C}$ 的非零坐标必须都在 $L$ 内。

40 §4 的归一化算法从 $S$ 和 $b$ 上的正系数开始，按 $C$ 中的下标依次把当前系数改成已处理的严格前缀和的负一半。$a_0$ 不在 $C$ 中，故非空前缀和始终严格正。于是 $C$ 各坐标改成非零负值，未改的 $S$ 坐标和 $b$ 保持正值，别处仍零。因此 $S\cup C\cup\{b\}\subseteq L\subseteq E$，得证。

特别在 $n=1$ 时 $|D|=l+2$，故每个至少三元的长度都有这种满支撑投影。结合 [20](20-rk-root-correspondence.md)、[26](26-common-application.md)，投影函数在对应的有序积测度下用 (1) 在低图上的唯一左除即可，不成功时取统一默认值。这里没有断言所有满支撑投影都属于这族。
