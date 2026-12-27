# 保留子列模型不能落入稀疏的像

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

沿用 [22](22-omitted-prefixes.md) 与 [主稿 33](../main/33-prefix-reading.md)。令

$$
    B=\omega\setminus A,\qquad \eta_i=u(\kappa_i)=\operatorname{crit}(y_i),
    \qquad M_E^{\vec y}=G[\vec y_E]\quad(E\subseteq\omega).
$$

若 $E$ 有限，约定 $M_E^{\vec y}=G$。作为相对化的类，$u(M_E)=M_E^{\vec y}$。

**定理。** 对每个 $E\subseteq\omega$，若 $B\setminus E$ 无限，则

$$
              \vec x_A\notin M_E^{\vec y},
       \qquad M_A\not\subseteq M_E^{\vec y}.                    \tag{1}
$$

特别，若 $A$ 余无限，则不能有 $u(X_A)=X_A$，甚至不能有 $X_A\subseteq u(X_A)$。这里无限 $A$ 时 $M_A=L(X_A)$，有限 $A$ 已由 22 排除。此结果未用 $G\subseteq G_u$。

## 1　临界点不能由别的位置预报

在 $M$ 中，若 $E\subseteq\omega$，$D\in M_E$ 是任意部分函数，则对充分大的 $i\notin E$ 有

$$
                        D(\vec x|i,i)\ne\kappa_i .               \tag{2}
$$

无定义也算作不等。由 [iterations 11](../iterations/11-equalizers.md) 正向蕴含，充分大的这些 $i$ 都满足 $J_i(D)=J_{i+1}(D)$。两映射都固定输入，然而 $J_i(\kappa_i)=\kappa_{i+1}\ne\kappa_i=J_{i+1}(\kappa_i)$，故得 (2)。

(2) 本身只用 $\vec x$ 和定义 $G$ 的参数即可表达，子列模型用名字的解释定义。因此由 $u$ 的初等性，换成 $\vec y,M_E^{\vec y},\eta_i$ 后成立。这个推论允许 $D$ 使用整列 $\vec y_E$，包括晚于 $i$ 的坐标。

## 2　解码

由主稿 33 对 $\vec y$ 及 $\langle\kappa_i:i<\omega\rangle$ 使用序数读法，得 $F\in G$ 满足

$$
                     F(\vec y|i,i)=\kappa_i
                            \quad\text{对充分大的 }i .           \tag{3}
$$

因为 $\kappa_i<\eta_i$ 最终成立。若 $\vec x_A\in M_E^{\vec y}$，在此模型中可从 $(t,i)$ 且 $|t|=i$ 作如下部分计算。

1. 取 $F(t,i)$，对其作用 $p_i$。后者只用 $\vec x_A$ 和 $A$。
2. 在按 $A\cap i$ 取出 $t$ 中各项的顺序复合下，求上一步结果的唯一序数原像。

沿 $t=\vec y|i$，步骤 1 给 $z_i$，步骤 2 给 $\eta_i$，因为在遗漏处

$$
               z_i=p_i(\kappa_i)=u(p_i)(u(\kappa_i)).
$$

因此这张表预报了每个充分大的 $i\in B\setminus E$ 的 $\eta_i$，与 (2) 的像矛盾，得到 (1)。相同证明允许只给出一张部分表，在无限多个 $i\in B\setminus E$ 处由 $\vec y|i,i$ 和该表正确读出 $z_i$。这样的表也不能属于 $M_E^{\vec y}$。例如对任意无限 $C\subseteq B\setminus E$，两列

$$
          \langle p_i:i\in C\rangle,\qquad
          \langle z_i:i\in C\rangle
$$

均不属于 $M_E^{\vec y}$。第二列由 $u$ 逐点固定，故在 $G_u$ 中，因为所有有限移位也固定整列，而各序数遗传最终固定。

## 3　每个遗漏处的具体检验

在 $N$ 写 $L_i=u\cdot J_i$，只需在 $H$ 上的作用。则对所有充分大的 $i\in B$，

$$
       L_i(p_i)\ne L_{i+1}(p_i),\qquad
       \exists a\in A\cap i\quad L_i(x_a)\ne L_{i+1}(x_a).       \tag{4}
$$

事实上 $L_i,L_{i+1}$ 固定 $\vec y|i$，而
$L_i(\eta_i)=\eta_{i+1}\ne\eta_i=L_{i+1}(\eta_i)$，用
$L_i\circ u=u\circ J_i$ 即可。又 $\kappa_i<\eta_i$，所以两者都固定 $\kappa_i$。因此若 $L_i,L_{i+1}$ 在 $p_i$ 上相等，则由 $p_i(\kappa_i)=u(p_i)(\eta_i)$ 及两者都固定 $u(p_i)$，会在 $\eta_i$ 上相等，矛盾。这个论证对所有满足 $\kappa_i>\operatorname{crit}(u)$ 的遗漏处均有效。

(4) 还可直接推出 (1)。对 $\vec x$ 而言，任何属于 $M_E$ 的 $X_*$ 元素列，其各项同时被 $J_i,J_{i+1}$ 等化，对充分大的 $i\notin E$ 成立。可在 $M$ 中直接表达这句话，因为 $\langle J_i|X_*:i<\omega\rangle$ 可在 $M$ 中取到。具体地用 $M$ 中的 $X_*\hookrightarrow X$ 将图列编码成 $X$ 子集，使用 $M,N$ 在此幂集上的一致性。该单射来自 $M$ 中 $W$ 到 $\lambda$ 的编码，见 [21 §1](21-second-ground.md) 的高度计算。施 $u$ 后得到 $L_i,L_{i+1}$ 在 $M_E^{\vec y}$ 对应列上的最终等化，与 (4) 冲突。

第 1、2 节的方法只用数值截断，故也能用于相应的部分计算，不必先识别 $L_i$ 在全部 $X_*$ 上的作用。以上没有证明 $M_E^{\vec y}$ 与 $M_A$ 间的反向包含。
