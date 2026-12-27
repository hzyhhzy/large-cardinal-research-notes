# 120　在序数间隙中一次插入任意有限多点

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

这里记一条纯线序计算，供[119](119-finite-terms-over-the-common-cardinals.zh-CN.md) 的项解释使用。良序一阶理论的经典背景可见 [A Note on the Theory of Well Orders，定理 2 前的说明](https://www.cambridge.org/core/journals/bulletin-of-symbolic-logic/article/note-on-the-theory-of-well-orders/EA1F8A78970F078310180D2559CDC71E)。这里的具体需要是一次插入的点数不设上界，且允许在较低集合宇宙中统一枚举所有可能的插入类型，故另给直接算证。

## 一　间隙的短代表

令 $\mu_n=\omega^n$，定义

$$
  D_n(\alpha)=
  \begin{cases}
      \alpha&\alpha<\mu_n,\\
      \mu_n+r&\alpha=\mu_n\cdot q+r,\quad q>0,\ r<\mu_n .
  \end{cases}
$$

真类 $\mathrm{Ord}$ 的末间隙记作 $\infty$，约定 $D_n(\infty)=\mu_n$。若 $D_{n+1}(\alpha)=D_{n+1}(\beta)$，则 $D_n(\alpha)=D_n(\beta)$。

**插入引理。** 若 $D_{n+1}(\alpha)=D_{n+1}(\beta)$，在 $\alpha$ 中任取 m 个严格递增的点，则可在 $\beta$ 中取 m 个严格递增的点，使两个选择所得的 $m+1$ 个间隙的 $D_n$ 逐项相同。间隙中均不计已选的点。

证明集合序数的情形。若两边相等则直接复制。否则写 $\mu=\omega^n$，

$$
                \alpha=\mu\cdot\omega\cdot a+s,\qquad
                \beta =\mu\cdot\omega\cdot b+s
                   \qquad(a,b>0,\ s<\mu\cdot\omega).
$$

由已选点将 $\alpha$ 写成

$$
           \alpha_0+1+\alpha_1+1+\cdots+1+\alpha_m,\qquad
                      \alpha_i=\mu\cdot q_i+r_i,\quad r_i<\mu.
$$

至少一个 $q_i$ 是无限序数，否则总和低于 $\mu\cdot\omega$。取最后一个这样的 j，写 $q_j=\omega\cdot a'+k$，$k<\omega$。对 $i<j$ 将 $q_i$ 的正值都改成 1，零不动。将 $q_j$ 改为 $\omega\cdot b+k$，其余商和所有余数不变。

新总和为 $\beta$。确实，改动后 j 以前的有限和严格小于 $\mu\cdot\omega$，被第 j 项的无限首部吸收。原先最后一个无限首部后面的全部有限块及余数正好贡献 s，改动后这些也完全不变。每个商是否为零和对应余数均未改变，故 $D_n$ 一致。这也处理 $n=0$，此时各个分隔点对尾部的有限贡献仍然保留。

若一边是 $\infty$，可与 $\mu\cdot\omega$ 直接比较。在真类间隙里选点以后，将最后一段以外的各段缩成自己的 $D_n$，有限和仍严格小于 $\mu\cdot\omega$。其余整段的 $D_n$ 恰为 $\mu$。反过来，$\mu\cdot\omega$ 内任意有限选择之后的末段也有此值，原样放到真类间隙中即可。再用集合情形便得一般结论。

因此一个间隙分割后全部可能的 $D_n$ 表，恰等于在其短代表 $D_{n+1}$ 中分割所得的表。给定 m，所有运算都只涉及低于 $\omega^{n+1}\cdot2$ 的序数。

## 二　纯序初等性识别所有短代表

对固定 n 和固定可能值 r，“所给间隙的 $D_n$ 等于 r”可用一条纯序公式检验。以下给出细节。允许在间隙右端形式添一个端点，这可以通过将量词拆成取原有点或取新增点来消去。

在任一良序中令 $B_0$ 为全部点，$B_{k+1}$ 为首点和所有从左侧有 $B_k$ 点严格趋近的非首点。用后一条件时要求对每个较早点都在它与当前点之间还有一个 $B_k$ 点。则 $B_k$ 正好由 $\omega^k$ 的倍数组成。序型恰为 $\omega^k$ 的条件是外加右端点是首个正的 $B_k$ 点。有限个此类序型的有序和可由有限分段表达，故每个低于 $\omega^\omega$ 的指定序型都可一阶认出，包括空序型。

若间隙长至少 $\omega^n$，则余数为零表示外加右端点本身为 $B_n$ 点，真类末端同样满足这个逐层趋近的条件。余数为指定的正 $r'<\omega^n$，表示存在最后一个正的 $B_n$ 点，从该点起到原间隙结束恰有序型 $r'$。这完成检验。

所以纯序初等图保持每一有限元组的各个 $D_n$。反过来，若一张严格增图对每个有限元组、每个 n 都保持这些值，则它初等。只须对公式的量词深度归纳，在存在步骤用第一节插入一个点，已选过的点可以直接重复使用。下一篇因一个集合参数可能用到任意有限多个新位置，需要第一节的多点版本。
