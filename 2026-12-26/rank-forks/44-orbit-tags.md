# 44　低秩参数的公共像及轨道标签

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

本篇回到 [34](34-uniform-seed-prediction.md) 的固定输入。令 $B=V_b$，$b>\delta+\omega$ 为预先的极限序数参数。$\mathcal H=\mathcal H_x$ 为高度 $G(x)$ 的真图，另要求固定 $x$，如 34。下文可把恒等图加入 $\mathcal H$；此时相应的固定点条件没有变化。

## 1　等价关系

在 $B$ 上定义

$$
               z\equiv w\quad\Longleftrightarrow\quad
                        \exists p,q\in\mathcal H\quad p(z)=q(w).
$$

这已是等价关系。只需说明传递性。若 $p(z)=q(w)$ 且 $r(w)=s(t)$，则

$$
               (r\circ p)(z)
                 =(r\circ q)(w)
                 =((r\cdot q)\circ r)(w)
                 =((r\cdot q)\circ s)(t).
$$

复合与应用仍在 $\mathcal H$，应用封闭和相应等式见 [27 §6](27-unbounded-upper-fork.md)。加入恒等时出现的退化情形可直接略去相应映射。因而这个关系正是由所有 $z\equiv p(z)$ 生成的关系。

其商是 [根目录 42](../main/42-tag-capacity.md) 意义下的可读集。对任意 $z\in B$，在低点 $v$ 按 $\mathcal H_v$ 计算 $[z]$，失败处取默认值。目标在 $x$ 看到 $[e(z)]$，而 $e(z)=d(z)$ 对应一张 $d\in\mathcal H$，故得到 $[z]$。

## 2　每个 OD 标记都有碰撞

取任意 OD 的 $M\in B$。在 $\delta^2$ 上令

$$
 R_M(i,j)\quad\Longleftrightarrow\quad
   i<j\quad\text{且}\quad
   \exists p,q\in\mathcal H\
                 [p(M)=q(M),\ p(i)=q(j)] .                     \tag{1}
$$

必有 $R_M\ne\varnothing$。否则 $i\mapsto[(M,i)]$ 是 $\delta$ 到可读集的 OD 单射，取反函数违反 42 的上界 $\lambda<\delta$。还可取 $i,j<\lambda$，因为到 $\lambda$ 的 OD 部分满射也不允许。对于任意非 OD 的单个标记，本论证不直接给出一个 OD 的反函数。

由此有下列递减。定义 $M'=(M,R_M)$，则

$$
                       R_{M'}\subsetneq R_M .                   \tag{2}
$$

只需取 $R_M$ 按字典序的第一对 $(i,j)$。任何使 $p(M')=q(M')$ 的两张图都满足 $p(R_M)=q(R_M)$，所以 $p(i)=q(i)$、$p(j)=q(j)$。因此它们不可能见证 $R_{M'}(i,j)$。这用的是有界关系的最低点计算，不要求 $\mathcal H$ 自身在这些图的域里作为元素出现。

若存在一个 OD 的 $M$ 使 $p(M)=q(M)$ 总能推出 $p(R_M)=q(R_M)$，(2) 就会矛盾。简单地把一长列后继标记取成一个有序序列仍有问题。在极限阶段，$p$ 与 $q$ 可以对序列下标有不同作用，因此不保证它们逐项具有相同的像。

## 3　为什么有界限制树不能直接代替整族

为说明具体障碍，定义

$$
           T=\{h\restriction V_\alpha:
                         h\in\mathcal H,\quad\alpha<b\}.
$$

这是 $V_b$ 的子集，每个 $h\restriction V_b$ 在 $T$ 中有全部有界限制。由 $h\restriction V_b$ 可以计算

$$
                        h(T)=\bigcup_{\alpha<b}h(T\cap V_\alpha).
$$

这里 $h$ 固定 $b$。因而若把 $T$ 作标记，候选图只需给到 $V_b$ 就可以查两图在标记上的像。实际上 $V_{b+1}$ 中的标记也可用于第 1 节的轨道。$e$ 和 $d$ 在 $V_b$ 相同且都固定 $b$，所以对 $V_b$ 的任一子集也给出相同像。

但是以“所有有界限制属于 $T$”代替 $h\in\mathcal H$，即使得到一张可在更高秩里计算的关系，也可能加入伪支路。它仍是 $V_b$ 上的初等图，理由是任意给定的公式和参数可用一个真图延拓与该支路相同的充分长限制核验。这里需保证所有真图固定 $b$。尚未证明它对包含整棵树 $T$、全部分支以及两图比较关系的更高秩也保持同样的公式。因此不能以扩大后关系的第一对直接替代 (2) 中的真实第一对。

如果只要求对每个高度分别有相等的目标限制，还另有把这些见证组成同一对整支的问题。上文没有使用这种额外的闭性。
