# 小块判据的首个可能失败处不能有可数共尾度

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

由 [145](145-small-support-families.md) 引出的一个不依赖具体见证的命题。在 $M$ 中令 $P(\xi)$ 表示

$$
     \text{对每个 }f:X\to[\xi]^{\le\lambda}\text{，存在 }c\in[\xi]^{\le\lambda}
             \text{ 使 }|\{x:f(x)\subseteq c\}|>\lambda .
$$

所有这里出现的“大于 $\lambda$”的 $X$ 子集都包含一份连续单射像，可取一棵在每个基本开集上仍有分裂的闭子树，见 [142](142-small-base-classification.md)。

**定理。** $P(\xi)$ 对所有 $\xi\le\mu$ 成立。若有失败，设 $\delta$ 是首个失败序数。则

$$
       \mu<\delta<\Theta,\qquad
       \delta\text{ 是基数},\qquad
       \omega<\operatorname{cf}^M\delta<\kappa,\qquad J(\delta)=\delta .
                                                                    \tag{1}
$$

## 1. 上界与非大共尾度

给定一个见证失败的 $f$，将全部实际取值中出现的序数抽出并重编号。这些序数的集合是 $X\times\nu$ 的部分满射像，只需按 $f(x)$ 的递增枚举使用小于 $\nu$ 的位置。故其序型小于 $\Theta$，由 $\nu<\Theta$ 和 $X$ 的配对编码。于是首个失败 $\delta<\Theta$。它是基数，由沿双射重编号。

若 $\operatorname{cf}\delta>\lambda$，每个 $f(x)$ 在 $\delta$ 有界。对每个 $\xi<\delta$，$\{x:f(x)\subseteq\xi\}$ 大小至多 $\lambda$，否则将 $X$ 单射到此域再用 $P(\xi)$ 即矛盾。由 [144 式 (1)](144-wellordered-unions.md) 取整个良序并，矛盾。

## 2. 可数个控制要求的融合

设 $\operatorname{cf}\delta=\omega$，取递增共尾列 $\delta_n<\delta$。取一列无限基数 $\rho_n<\lambda$ 严格增至 $\lambda$，并使 $\prod_n\rho_n>\lambda$，例如依次让 $\rho_{n+1}$ 严格大于 $\rho_n$，用 König 不等式。

在外层造以 $\bigcup_n\prod_{i<n}\rho_i$ 为下标集的树。每个节点 $s$ 对应一个在 $M$ 中的非空闭集 $C_s\subseteq X$，每个与它相交的基本开集在它中有多于 $\lambda$ 个点，根取 $X$。若 $s$ 长度为 $n$，由 $P(\delta_n)$，存在 $c_s\in[\delta_n]^{\le\lambda}$ 使

$$
           A_s=\{x\in C_s:f(x)\cap\delta_n\subseteq c_s\}
$$

大小大于 $\lambda$。这同样用到可将 $X$ 单射到 $C_s$ 且单射在 $M$ 内。用 142 第 1 节在 $A_s$ 中取同样分裂的闭集 $D_s$。再取不少于 $\rho_n$ 个互斥、截断高度至少 $\rho_n$ 的基本开集，各与 $D_s$ 相交。令后继节点的 $C$ 为相应交集。

每条支给一个唯一的点，因截断高度共尾，且各 $C_s,D_s$ 都闭。不同支给不同点。对得到的每个 $x$，

$$
                         f(x)\subseteq c=\bigcup_s c_s .
$$

树只有 $\lambda$ 个节点，$|c|^V\le\lambda$。这里 $c\in M$ 且 $|c|^M\le\lambda$，因为 $\delta<\Theta$，固定一个 $M$ 中的 $X\to\delta$ 满射，在外层为 $c$ 的枚举逐项取码，再把整列扁平编码为一个 $X$ 成员。于是同一个 $c$ 在 $M$ 内覆盖大于 $\lambda$ 个输入，矛盾。外层支数证明大于 $\lambda$ 足够，因为 $M$ 内的短枚举也会是外层的短枚举。

## 3. 反复移位

145 第 3 节给 $\delta\ge\gamma$。同一论证从 $J_m$ 起步给每个 $m$ 都有 $\delta\ge\gamma_m$，因为 $P(\xi)$ 的定义没有见证参数。因此 $\delta\ge\mu$，而 $\operatorname{cf}^M\mu=\omega$，故严格大于。

$\delta$ 由参数 $\lambda$ 在 $M$ 唯一定义，因此 $J(\delta)=\delta$，其共尾度也被 $J$ 固定。第 1 节及 $\lambda$ 奇异性给 $\operatorname{cf}\delta<\lambda$。$J$ 在 $[\kappa,\lambda)$ 上没有不动点，结合第 2 节排除可数共尾度便有 (1)。

同一结论对任何起始见证都成立。因此若有失败，它的共尾度严格小于每个这样的原始临界点。现有融合论证使用了可数长收缩闭集，不能直接处理剩余的不可数共尾度。
