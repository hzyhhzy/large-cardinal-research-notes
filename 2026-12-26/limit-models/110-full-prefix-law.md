# 双向有限读名使整个目标前缀的推前最终按积延长

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

在 [101](101-infinite-permutations.md)、[103](103-coherent-projections.md) 的 $G$ 中，源、目标高度分别为 $\vec d,\vec e$，不要求排序。设 $\vec u,\vec v$ 各自对 $G$ 树泛型而 $G[\vec u]=G[\vec v]$。按 [105 §1](105-finite-extra-seeds.md) 取两张有限读名表 $F,H\in G$，使

$$
                    \vec v=F(\vec u),\qquad \vec u=H(\vec v).
$$

记 $L(r)$ 为 $H$ 读出 $r$ 个源变量所需的目标前缀长度，取 $L(r)\ge r$。令 $s$ 是任意有限源前缀，长度 $r$。以 $s$ 为常数，对其后自变量按相应有限有序积取值，定义

$$
                 U_{s,j}=\text{此时 } F(\cdot)|j
                             \text{ 在 }X_*^j\text{ 上的分布}.
$$

这些分布都在 $G$ 里，使用的输入始终只有有限多个。

**定理。** 对给定的实际两列，有

$$
 \boxed{\quad
  (\forall^\infty r)(\forall j\ge L(r))\qquad
           U_{\vec u|r,j+1}=U_{\vec u|r,j}\otimes Q_{e_j}.
       \quad}                                                       \tag{1}
$$

可互换源和目标。特别固定任意充分大的 $r$，置 $s=\vec u|r,\ l=L(r),\ W_s=U_{s,l}$，则

$$
      U_{s,j}= W_s\otimes\bigotimes_{l\le h<j}Q_{e_h}
                                               \qquad(j\ge l).      \tag{2}
$$

与 103 的尾部边缘分布相比，(2) 保留了全部早期目标坐标。$W_s$ 可能是非主超滤子。

## 1　局部逆算与坏前缀

取源条件 $p$，强迫 $F(\dot{\vec u})$ 是目标泛型且 $H(F(\dot{\vec u}))=\dot{\vec u}$。可取实际列经过的 $p$。一切上述强迫断言使用地面稠密集表。

称 $s$ 坏，若存在 $j\ge L(|s|)$ 违反 (1) 的分布等式。此时可取最小这样的 $j=j(s)$，并有 $D_s:X_*^j\to Q_{e_j}$ 使

$$
        (U_{s,j+1}y)\qquad y(j)\notin D_s(y|j).                     \tag{3}
$$

确实，取一个在右侧积中大而在 $U_{s,j+1}$ 中小的关系。其截面在 $U_{s,j}$ 几乎处处大，把例外截面改成全体亦保持关系在 $U_{s,j+1}$ 中小。取一个这样的函数只用超滤性，未假定同时能对所有 $s$ 选择。

## 2　同时惩罚所有坏前缀

任取 $q\le p$，根长为 $r_0$。对于 $r\ge r_0$，在这个根后以有序积取长为 $r$ 的源前缀 $s$。由 101 §1 的几乎处处选择，可以在几乎所有这类 $s$ 上同时选好坏前缀所需的 $D_s$，非坏的前缀无需选择。将每个 $r$ 的表在 $G$ 中用可数选择合起来。只在所选的坏前缀上使用记号 $D_s$。

在 $G$ 内对每个 $j$ 和 $t\in X_*^j$ 令

$$
 C_j(t)=\bigcap\left\{D_s(t):
 \begin{array}{l}
       r_0\le r\le j,\quad L(r)\le j,\quad s=H(t)|r,\\
       s\text{ 为已选的坏前缀},\quad j(s)=j
 \end{array}\right\}.                                               \tag{4}
$$

若没有这些 $s$，取全体。每个 $r$ 至多贡献一个截面，故逐点 $C_j(t)\in Q_{e_j}$。这里 $H(t)|r$ 只看 $t$ 已给的部分，因 $L(r)\le j$。任一目标泛型 $\vec w$ 满足

$$
                       w_j\in C_j(\vec w|j)
                                      \qquad\text{对充分大的 }j .    \tag{5}
$$

这是逐结点把后继集与指定大集相交，得到稠密加强。

现回到源。用 101 §1 的融合在 $q$ 内保留同一根，使对每个 $r\ge r_0$，分支的第 $r$ 层前缀若坏，必在已选范围内且 (3) 成立，即 $F$ 输出的第 $j(s)$ 项避开相应大集。这里 $j(s)$ 可能随 $s$ 无界。可对每个固定的 $r,j$ 分开作要求，仅当前缀坏且 $j(s)=j$ 时才要求避开；每条只读有限前缀，且由 (3) 及按序积分而几乎处处成立。另把落在已选范围内的要求单列。

这样得到的加强强迫坏源前缀只有有限多个。否则取目标泛型 $\vec w=F(\dot{\vec u})$，每个坏前缀 $s=\dot{\vec u}|r$ 都被 $H(\vec w)|r$ 读回，故在 (4) 中确实贡献了一项。(3) 使对应位置 $j(s)$ 违反 (5)，而 $j(s)\ge r$ 无界，矛盾。由于 $q\le p$ 任意，得到 (1)。

## 3　两个有序积的精确同构

仍固定充分大的 $r$，令 $s=\vec u|r,\ l=L(r)$。考虑下列两族相容的有限前缀分布

$$
 \begin{array}{ll}
        \text{源}& \displaystyle
           \delta_s\otimes\bigotimes_{r\le i<m}Q_{d_i}\quad(m\ge r),\\
        \text{目标}& \displaystyle
           W_s\otimes\bigotimes_{l\le h<j}Q_{e_h}\quad(j\ge l).
 \end{array}                                                       \tag{6}
$$

则 $F,H$ 在有限前缀的意义下为互逆同构。具体地，每个有限前缀读表按相应分布推前正确，两个方向复合的每一个有限前缀都是相应分布下的恒等。$F$ 推前已由 (2) 得出。当 $s$ 是沿 $p$ 的前缀且超出其根长时，$H(F(\cdot))$ 逐项等于输入在源分布下几乎处处成立，因为 $p$ 强迫这些有限检验，而 $p$ 的余树每一层都有积测度一。由此 $H$ 推前正确，并在 $F$ 的像律下有反向复合恒等。没有在无限乘积的全部子集上指定一个测度。

取有限 $m\ge r$ 使 $F|l$ 只需前 $m$ 个输入。于是 $W_s$ 已是 $\bigotimes_{r\le i<m}Q_{d_i}$ 的一个推前。反过来，这个有限的源积又是某个有限积

$$
                      W_s\otimes\bigotimes_{l\le h<j}Q_{e_h}
$$

的推前，只须取 $j\ge L(m),l$。不能就此把 $W_s$ 换成整个有限源积。
