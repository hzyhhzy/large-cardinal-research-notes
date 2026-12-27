# 50　单行与一个原子给出两个不同的提升

> [历史记录](README.md) · [最新结论及适用范围](../README.zh-CN.md)。文中关于哪些问题仍未解决的说明只反映写作当时的进度。

采用[第 49 篇](49-large-gap.zh-CN.md)记号。在 $H=e(h)$ 处固定一个正规原子测度 $W$，使 $S=\{\alpha:k_\alpha(h)=\alpha\}\in W$。$U$ 为 $e$ 在 $h$ 处直接导出的测度。以下不假设对 $W$ 的超积有一般的 Łoś 定理。

## 一　第一层完全相同

对每个 $x\subseteq V_h$，

$$
k_i(x)=e(x)\cap V_{k_i(h)}.
$$

这由 $e(x)\cap V_h=x$ 及 $k_i(e(x))=e(x)$ 直接得到。反过来，若 $Y\subseteq V_H$ 被所有 $k_i$ 固定，令 $x=Y\cap V_h$，则 $Y$ 的相应截段就是 $k_i(x)$。因这些截段共尾，有

$$
\{Y\subseteq V_H:\forall i<H\ k_i(Y)=Y\}
=e[V_{h+1}].
$$

这里集合右边是逐点像。特别地，对 $A\subseteq h$，

$$
e(A)\in W\iff h\in e(A)\iff A\in U.
$$

因为 $k_\alpha$ 固定 $e(A)$，将 $h$ 送到 $\alpha$，故 $e(A)$ 在 $S$ 上的判断恒定。

## 二　再升一层，得到同一个集合的两个不同版本

对任意 $Z\subseteq V_{h+1}$，定义

$$
Z^\natural=\{Y\subseteq V_H:
\{\alpha\in S:Y\cap V_\alpha\in k_\alpha(Z)\}\in W\}.
$$

代入第一节的等式可知

$$
e(x)\in Z^\natural\iff x\in Z\iff e(x)\in e(Z).
$$

这是一个单射，保持补和有限交。且所有 $k_i$ 都固定 $Z^\natural$。因为它们固定 $W$，并且在 $S$ 上充分晚的每个 $\alpha$ 同时固定下标 $\alpha$ 和 $k_\alpha(Z)$。因此定义所用的地方表与它的像在 $W$ 下相等。

若 $Z$ 是 $h$ 上非平稳集的理想，$Z^\natural\ne e(Z)$。取 $W$ 的一个平稳代表 $T\subseteq S$，再去掉它在自身中的反射点，只损失非平稳集。对每个 $\alpha\in T$，$T\cap\alpha$ 非平稳，所以 $T\in Z^\natural$，但 $T\notin e(Z)$。这是一个实际的分歧集合。

不存在一套对 $W$ 几乎所有 $\alpha\in T$ 同时选定的闭无界集 $C_\alpha\subseteq\alpha$，使 $C_\alpha\cap T=\varnothing$。否则令

$$
C=\{\xi<H:\{\alpha:\xi\in C_\alpha\}\in W\}.
$$

正规性和对角交给出几乎处处 $C\cap\alpha=C_\alpha$。因为正确的截段无界多，$C$ 本身闭无界且避开 $T$，矛盾。因此不能把 $Z^\natural$ 中逐个存在的闭无界见证一起取出。这精确解释了为何上述单射不能直接作全初等图使用。

## 三　原子与外图测度的行为不同

设 $D$ 为 $h$ 上的正规测度。则 $D^\natural$ 是 $H$ 上的正规测度。它只含 $H$ 的子集，其他对象在足够高的截段上即已失去资格。普通超滤运算逐点检验，非主性由尾段给出。对角交在 $\alpha$ 截段只检查前 $\alpha$ 项，先用 $W$ 的正规性使这 $\alpha$ 项各自都在 $k_\alpha(D)$ 中，再用当地正规性。于是

$$
e(A)\in D^\natural\iff A\in D\qquad(A\subseteq h).
$$

若 $D\in\mathcal A_h$，取平稳代表 $R$。对 $B\in e(D)$，有闭无界集 $C$ 使 $C\cap e(R)\subseteq B$。对每个 $\alpha\in S$，$e(R)\cap\alpha=k_\alpha(R)$ 代表 $k_\alpha(D)$，在 $C$ 的极限点处即得 $B\cap\alpha\in k_\alpha(D)$。故 $e(D)\subseteq D^\natural$，由超滤性有

$$
\boxed{D\in\mathcal A_h\ \Longrightarrow\ D^\natural=e(D).}
$$

另一方面，对全部 $D$ 有 $o_H(D^\natural)<o_H(W)$。对每个 $f:H\to H$，在 $\alpha\in S$ 且对 $f$ 封闭处读取 $f\restriction\alpha$ 在 $k_\alpha(D)$ 商中的位置。这样的地方商良序，因为它是 $h$ 处相应商的像。所得位置函数模 $W$ 给出从 $D^\natural$ 商的保序单射，且被地方商的序型函数严格界住。由封闭性后者逐点小于 $H$。所有这些界外位置可填零。

特别取 $D=U$。对每个 $R$ 代表一个源处的原子，$R$ 的平稳反射点集属于 $U$，故 $e(R)$ 的平稳反射点集属于 $U^\natural$。第 49 篇第二节另外两项和封闭性同样在源处对 $U$ 几乎处处成立，搬到目标便对 $U^\natural$ 几乎处处成立。于是用该节统一界得

$$
\boxed{
\sup e[\chi_h] < o_H(U^\natural) < o_H(W)
< e(\chi_h) < o_H(e(U)).
}
$$

## 四　三个不同测度只给出一个旧答案

$W,U^\natural,e(U)$ 是三个严格不同的正规测度，都被所有 $k_i$ 固定，且在全部 $e(A)$ 上给出同一个旧答案 $A\in U$。前两个甚至在所有平稳反射点集上相同。

对 $B\subseteq r$，令

$$
\operatorname{Tr}_r(B)=\{\lambda<r:\lambda\text{ 为封闭高度且 }B\cap\lambda\text{ 在 }\lambda\text{ 内平稳}\}.
$$

由外图 $e$ 的定义，对 $h$ 上每个 $B$ 有

$$
\operatorname{Tr}_h(B)\in U\iff B\text{ 平稳}.
$$

将这个全称判断经 $k_\alpha$ 搬到 $\alpha\in S$，对任意 $A\subseteq H$ 用 $B=A\cap\alpha$，由求和式可得

$$
\operatorname{Tr}_H(A)\in U^\natural
\iff \{\alpha\in S:A\cap\alpha\text{ 平稳}\}\in W
\iff\operatorname{Tr}_H(A)\in W.
$$

还有 $A\in U^\natural\Rightarrow\operatorname{Tr}_H(A)\in W$，因为任一正规测度的大集都平稳。因此 $U^\natural$ 中每个集合都在自身中平稳反射。故 $U^\natural$ 不是原子。取第二节的 $T$，则 $\operatorname{Tr}_H(T)\notin W$，但 $\operatorname{Tr}_H(T)\in e(U)$。这说明两个相邻等式不能合成关于三个测度的全面相同。
