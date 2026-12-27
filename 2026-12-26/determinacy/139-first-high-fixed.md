# 真正的可数有序积的序型，及高共尾共同不动点

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

本稿将 [138](138-veblen.md) 的有限支持商转回真实的函数商。主例只需 ZF、DC、AD，$\kappa=\omega_1$，$D$ 为其闭无界测度。记

$$
 J(\lambda)=\operatorname{otp}({}^{\omega_1}\lambda/D),\qquad
 F_0=J,
$$

并令 $F_\nu$ 从零开始枚举所有较早 $F_\rho$ 的共同不动点，$\nu>0$。这是 [138 式 (3)](138-veblen.md) 的约定。特别地，$F_1(0)$ 是 $J$ 的第一个不动点 $0$。

对任意可数序型 $\alpha$，令 $U_\alpha$ 为 $D$ 的有序积。定义真正的商序型

$$
            \Gamma_\alpha=
              \operatorname{otp}\bigl(\{f:{}^\alpha\kappa\to\kappa\}/U_\alpha\bigr).
$$

本稿记号不把定义域中的 $\alpha$ 当作裸的 $\kappa$ 个索引，也不把这个商直接定义成普通迭代。

**结论。** 对任意正的可数序数 $\nu$，

$$
           \boxed{\quad
                  \Gamma_{\omega^\nu}=F_\nu(\omega_2)
                   =\min\{\lambda:
                       \operatorname{cf}(\lambda)>\omega_1,\
                       \forall\rho<\nu\quad F_\rho(\lambda)=\lambda\}.
                 \quad}                                            \tag{1}
$$

特别地，$\Gamma_\omega$ 是 $J$ 的首个共尾性大于 $\omega_1$ 的不动点。其序数基数为 $\aleph_\omega$，实际共尾性为 $\omega_2$。在下面明确的较一般假设下，公式中的 $\omega_1,\omega_2$ 可换成 $\kappa,\kappa^+$。

## 1. 积、有限分解和可独立采用的文献输入

以下可一般地取 $\kappa$ 为不可数正则弱分拆基数，$D=D_\omega$ 为 $\kappa$ 的可数共尾闭无界测度，并假定 [137 式 (1)](137-finite-lifts.md) 的普通有限迭代数值和共尾性。主例在 AD 加 DC 下满足，见 [Bold 与 Löwe，第 1 页和 Theorem 1](https://eprints.illc.uva.nl/id/eprint/133/1/PP-2004-22.text.pdf#page=1) 及 [Chan、Jackson 与 Trang，Fact 2.16](https://doi.org/10.1017/fms.2023.130)。$\omega_1$ 的正的极限序数均为可数共尾，因此 $D_\omega$ 在主例就是通常的闭无界测度。

此处 $U_\alpha$ 可直接用正确型分拆测度。即存在一份闭无界集 $C$，使事件包含从 $C$ 取值、各项为可数共尾、各项严格跳过此前上确界的全部 $\alpha$ 列。长度可数，故各项的共尾见证可以同时给出。这份滤子由分拆性质是可数完备超滤，见 [134](134-mixed-club.md)。在 [43](43-ordered-products.md) 的报价游戏中，报价方逐轮要求取这样的点即可保证该事件。如果是补集有此性质，选点者每轮可取报价中符合相应条件的首个点来保证补集。因此这里与 43 的博弈积精确相同，主例并不需要额外假定实数游戏确定性。

本稿需要每个序数值函数在 $U_\alpha$ 下有有限表示

$$
                  f(x)=h(\langle w_t(x):t\in A\rangle),
                \qquad w_t(x)=\sup_{i<t}x_i,\qquad
                A\subseteq(0,\alpha]\text{ 有限}.                  \tag{2}
$$

这里 $w_{i+1}=x_i$ 几乎处处。可直接用 [Chan、Jackson 与 Trang，Theorem 3.9](https://doi.org/10.1017/fms.2023.130)。该定理对可数 $\alpha$ 给出闭无界集上的有限多个相等读数足以决定函数值，故在实际出现的有限元组上按唯一值定义 $h$，像外补 $0$ 即得 (2)。长度 $0$ 取常值即可。或者也可使用 [135](135-mixed-compression.md)。前一种证明使这里的纯闭无界测度计算独立于 133–136 的混合测度推广。

## 2. 为什么无限长度要加最后一个位置

每个 $w_t$ 的像测度为 $D$。后继时就是一个普通坐标，极限时由各个位置同时落在任一固定闭无界集和 $w_t$ 的可数共尾性得到。任意有限个按切口递增次序列出的 $w_t$，其联合像是相应有限 Fubini 积。这可把原列在这些切口切开，每项仅取本段的最后值或本段的上确界，且原积有切口等式。也可直接用它们的严格增长和共同闭无界限制，再用有限分拆测度是超滤。

因此把有限项 $(A,h)$ 送到 (2) 中的函数类，恰在有限项的共同位置集上保持和反映严格比较。由 (2) 满射。故

$$
 \Gamma_\alpha=\gamma\bigl(\operatorname{otp}(0,\alpha]\bigr)
              =\begin{cases}
                     \gamma(\alpha),&\alpha<\omega,\\
                     \gamma(\alpha+1),&\omega\le\alpha<\omega_1 .
                \end{cases}                                       \tag{3}
$$

这里 $\gamma$ 是 138 第 1 节从空位置开始的有限支持商，$\gamma(0)=\kappa$。若 $\alpha$ 无限，$(0,\alpha]$ 的序型为 $\alpha+1$，因为删去 $\alpha+1$ 的第一个位置不改变序型。特别地，$\alpha=\omega$ 时，普通位置为 $1,2,\ldots$，还有一个位置 $\omega$ 读取整列的上确界。遗漏这个位置将改变答案。

结合 [138 式 (4)](138-veblen.md) 得到精确的计算方法。有限 $\alpha=n$ 时，$\Gamma_n=J^n(\kappa)=\kappa^{+n}$。无限可数 $\alpha$ 时，将 $\alpha+1$ 写成 Cantor 标准形，按从右到左的顺序对 $\kappa$ 施相应的 $F_\rho$。例如

$$
 \Gamma_\omega=F_1(J(\kappa))=F_1(\kappa^+),\qquad
 \Gamma_{\omega+\omega}=F_1(F_1(\kappa^+)),\qquad
 \Gamma_{\omega^2}=F_2(\kappa^+).
$$

更一般地，$\Gamma_{\omega^\nu}=F_\nu(\kappa^+)$，$\nu>0$ 可数。

与此对照，$\gamma(\omega)=F_1(\kappa)=\kappa^{+\omega}$。确实 $J$ 逐点固定 $\kappa$ 以下的序数，$J^n(\kappa)=\kappa^{+n}$ 严格增加，这些有限项的上确界因 $J$ 在可数共尾处连续而为不动点。由严格单调性，从 $\kappa$ 开始到这个上确界之前没有别的不动点。这也独立核对了零起编号。

## 3. 基数和共尾性

若 $\alpha$ 可数无限，则

$$
                        |\Gamma_\alpha|=\kappa^{+\omega},
                           \qquad \operatorname{cf}(\Gamma_\alpha)=\kappa^+.
                                                                       \tag{4}
$$

基数的下界由 $\gamma(\omega)$ 嵌入 $\gamma(\alpha+1)$ 给出。上界只须把每个点送到其最小有限支持及该项在对应有限积中的唯一序号。支持只有可数多种，序号小于 $\kappa^{+\omega}$。这里不用同时为所有点选函数代表。

共尾性利用**最后一个位置**。在 $\gamma(\alpha+1)$ 中只用最后位置的项形成一份序型 $J(\kappa)=\kappa^+$ 的子序。它共尾。给任一项，加上最后一个位置作为末变量，也允许它原本未用这个变量。将函数记为 $h(\vec u,\eta)$，其中 $\vec u$ 长 $m$。令

$$
                    g(\eta)=
                       \sup_{\vec u\in{}^m\eta}(h(\vec u,\eta)+1).
$$

由 $\kappa$ 正则，$g(\eta)<\kappa$。在相应有限积中，几乎所有输入都有各个 $u_i<\eta$。因此只用最后位置的 $g$ 类严格大于原来的项。共尾子序的序型正则，得 (4)。本论证对每个 $\gamma(\theta+1)$ 的共尾性也适用。

## 4. 为什么这是首个高共尾共同不动点

固定 $0<\nu<\omega_1$。已经证明 $\Gamma_{\omega^\nu}=F_\nu(\kappa^+)$，它由 (4) 有共尾性 $\kappa^+$，且由 $F_\nu$ 的定义为所有较早函数的共同不动点。

反过来，若 $\lambda$ 为这些较早函数的共同不动点，$\operatorname{cf}(\lambda)>\kappa$，则这类共同不动点在 $\lambda$ 以下无界。从任意给定点以上的某个 $\xi_0<\lambda$ 开始，令

$$
                          \xi_{n+1}=\sup_{\rho<\nu}F_\rho(\xi_n).
$$

因为各 $F_\rho$ 严增且固定 $\lambda$，每个所取值都小于 $\lambda$，而所取上确界也小于 $\lambda$。这是因为函数的个数可数。如果序列稳定，就得到了所需点。否则全列的上确界仍小于 $\lambda$，并由各 $F_\rho$ 在可数共尾处连续成为共同不动点。因此严格低于 $\lambda$ 的共同不动点的序型至少是 $\operatorname{cf}(\lambda)\ge\kappa^+$。按从零开始的枚举约定，

$$
                                  \lambda\ge F_\nu(\kappa^+).
$$

这证明 (1)，并说明“首个”来自共尾性下界和完整枚举两者。条件中不能只要求是共同不动点，$\gamma(\omega^\nu)=F_\nu(\kappa)$ 已经是更小的一个。
