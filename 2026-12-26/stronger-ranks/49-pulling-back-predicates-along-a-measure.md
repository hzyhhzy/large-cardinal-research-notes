# 49　把移动的测度拉回为低处带谓词的测度列

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

以下仅在 ZF 中假设 $d$ 封闭。这一计算解释了 [46](46-failure-of-fixed-point-inclusion.md) 的两个相邻秩层之间，何种反射可以在没有选择的情况下逐项进行。

## 一　有多值正规性时的真值计算

记 $X=V_{d+1}$。设 $C$ 是 $d$ 上非主、正规、$d$ 完备超滤，并满足 [19 第三节](19-separating-the-support-from-the-outer-map.md) 的关系表条款。即当

$$
                  T_\alpha\subseteq V_{\alpha+1}\quad(\alpha<d)
$$

几乎处处非空时，有 $x\in X$ 使 $x\cap V_\alpha\in T_\alpha$ 几乎处处。以下“几乎处处”均指对 $C$ 而言。给定有限多个谓词表 $R^i_\alpha\subseteq V_{\alpha+1}$，定义

$$
          x\in R^i\quad\Longleftrightarrow\quad
            \{\alpha:x\cap V_\alpha\in R^i_\alpha\}\in C.
$$

则对任意有限 $\vec x\in X^{<\omega}$ 和每个固定的一阶公式 $\varphi$，

$$
    (X,\in,\vec R)\models\varphi(\vec x)
       \quad\Longleftrightarrow\quad
    (V_{\alpha+1},\in,\vec R_\alpha)
                 \models\varphi(\vec x\cap V_\alpha)
                     \quad\text{几乎处处}.                 \tag{1}
$$

这里截断按分量进行。对等号取一个见证差异的元素即可。对于 $x\in y$，若 $x\in V_d$，则截段最终等于 $x$，判断正确。若 $x\notin V_d$，在闭无界多的极限 $\alpha$ 处，$x\cap V_\alpha$ 的元素秩在 $\alpha$ 内无界，故它不属于 $V_\alpha$，也不属于 $y\cap V_\alpha$。布尔运算由超滤处理，存在量词用关系表条款对局部见证集合取一个统一的截段代表。此即 (1)。

特别地，不带谓词时该条款已蕴涵 19 的全二阶切点反射，对各个公式的结论取可数交即可。对给定有限组谓词也能同时保证全部公式。

## 二　低图给出的显式谓词表

设 $t:V_d\prec V_d$，其按有界截段取并的延伸记作 $t^+$。假设 $d\setminus F_t\in C$，其中 $F_t=\{\alpha:t(\alpha)=\alpha\}$。令

$$
       B=\{Y\subseteq d:t^+(Y)\in C\},\qquad
       w_\alpha=\{Z\subseteq\alpha:\alpha\in t(Z)\}
                    \quad\text{当 }t(\alpha)>\alpha .
$$

其余位置令 $w_\alpha=\varnothing$。于是

$$
           Y\in B\quad\Longleftrightarrow\quad
                      Y\cap\alpha\in w_\alpha
                         \quad\text{几乎处处}.             \tag{2}
$$

因为在移动点 $\alpha$，$t^+(Y)\cap t(\alpha)=t(Y\cap\alpha)$。若 $x\in X$ 并非 $d$ 的子集，它在足够高的截段也不是相应序数的子集。因此 (1) 以 $R_\alpha=w_\alpha$ 给出的谓词恰为 $B$，而且

$$
   (V_{d+1},\in,B)\models\varphi(\vec x)
     \quad\Longleftrightarrow\quad
   (V_{\alpha+1},\in,w_\alpha)\models\varphi(\vec x\cap V_\alpha)
                          \quad\text{几乎处处}.            \tag{3}
$$

这里没有假设 $t$ 的临界点为 $\alpha$。

**推论。** 若 $P(d,B),Q(d,B)$ 都成立，那么几乎处处有

$$
                          P(\alpha,w_\alpha),\qquad Q(\alpha,w_\alpha).
$$

先看封闭性和非主、正规、完备性。低秩编号的函数以及长度至多 $d$ 的 $d$ 的子集列，其图与求值都能在 $V_{d+1}$ 中用 $V_d$ 内的标签编码。$V_d$ 是 $V_{d+1}$ 中的最大秩初段，可在该结构内定义。因而可以使用 (3)。$Q$ 的关系表也有这样的编码，因为每个 $T_\xi$ 属于 $V_d$。故可先搬运关系表条款，再在各合格的 $\alpha$ 处用第一节的无谓词情形得到全二阶反射。

对 $P$ 的自图族条款，用 [09 第一节](09-external-coding.md) 的外码。有效编号、图的求值和跳点集都以低处标签记录。每个编号的自图保持所给谓词的初等性，可用所给结构的真值关系检验，该关系本身也可编码为 $V_d$ 的子集。两条方程用有界截段及求值检验即可。由此，存在合格自图族等价于存在合格外码，在 (3) 两边都适用。最后用谓词 $B$ 或 $w_\alpha$ 检验跳点集归属。

## 三　同一张拉回表保留全部函数商的序位

任给 $g:d\to d$。当 $g[\alpha]\subseteq\alpha$ 时写 $g_\alpha=g\restriction\alpha$，其余点任选零函数。对每个移动点 $\alpha$，函数商 ${}^\alpha\alpha/w_\alpha$ 是良序，因为把一个代表 $f$ 的类送到 $t(f)(\alpha)$ 给出到 $t(\alpha)$ 内的保序嵌入。记

$$
            h(\alpha)=[g_\alpha]_{w_\alpha},\qquad
            l(\alpha)=\operatorname{otp}({}^\alpha\alpha/w_\alpha).
$$

符号 $[\,]_{w_\alpha}$ 表示从零开始的序位。坏位置改填零。若 $d$ 封闭，这些序型都小于 $d$，因为商用低处函数作代表。

则在 $C$ 下的相应商也为良序时，有

$$
                 [h]_C=[g]_B,\qquad
                 [l]_C=\operatorname{otp}({}^dd/B).        \tag{4}
$$

将 $f:d\to d$ 送到 $\alpha\mapsto[f_\alpha]_{w_\alpha}$ 模 $C$ 的类。按 (2) 保留等号及严格序。若 $h'(\alpha)<l(\alpha)$ 几乎处处，取 $T_\alpha$ 为达到该序位的所有局部代表图的集合，图用 $V_\alpha$ 内配对编码。关系表条款给出一个统一的 $x\subseteq V_d$。由于几乎处处 $x\cap V_\alpha$ 编码从 $\alpha$ 到 $\alpha$ 的全函数，取并后得到从 $d$ 到 $d$ 的全函数，其几乎所有相应截段都达到指定序位。故所得像正是 $[l]_C$ 以下的初段，得 (4)。

这里由 $C$ 下的商良序还直接得到了 $B$ 下的商良序。局部良序的证明用了实际的 $t$，没有把量化一切函数子族的高阶断言当作 (3) 的一阶公式。
