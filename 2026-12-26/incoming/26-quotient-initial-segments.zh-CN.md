# 26　新超滤的超积中可精确计算的良基初段

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

在 [25](25-new-normal-trace.zh-CN.md) 的条件下，可以同时要求地面逐步见证、D 是新超滤，以及下述初段的 **精确** 序型。对角函数的取值范围可以大幅超过由 $V_t$ 编码的良序长度。这里的超积始终只用地面函数。

## 一　可提高的见证高度

先固定在 $V_\lambda$ 中由一个无参数公式给出的序数类函数 $t\mapsto \ell(t)>t+\omega$。它不是附加的高阶参数。例如可取

$$
                 \ell(t)=\Theta(V_t)+\omega\cdot 3,
$$

在有限或较小的 t 上酌加 $t+\omega\cdot 2$ 的下界。$\Theta(X)$ 指不能从 X 的子集满射到的最小序数。

对每个首跳 $b=i(\beta)$ 和 $t<b$，都有 $\ell(t)<b$。事实上对任意更大首跳 d，$r=i\cdot k$ 固定 t，故固定 $\ell(t)$。若 $\ell(t)\ge b$，就会有 $\ell(t)\ge d$ 对任意高的 d 成立，矛盾。这也说明 $\ell|b$ 的图可编码为 $V_b$ 的子集。并且 $\ell|\beta$ 的图是 $V_\beta$ 的子集，因为 $\beta$ 也有临界点为自身、首跳任意高的这些图。于是 $i(\ell|\beta)=\ell|b$。

把 25 第一节中全图 h 的要求提高为

$$
 h:V_{\ell(b)+\omega\cdot 3}\longrightarrow V_{\ell(b)+\omega\cdot 3},
 \qquad h(b)=b,\qquad h(\ell(b))=\ell(b).
$$

仍只登记 $H=h|V_b$。25 全篇原证成立。理由是实际旧图都固定 b，故固定 $\ell(b)$，移到 d 时 $\ell(b)$ 正好送到 $\ell(d)$。稳定禁表的参数中没有增加新的自由集合参数，第四节的对角仍可使用。$H$ 还保持 $\ell|b$ 的图，是因为它在 $P_b$ 的值域内。

## 二　后继秩以外的相容部分

泛型列的记号同 [24](24-full-ground-limit.zh-CN.md)。对每个 t 令

$$
 C_t=\{x\in V_{\ell(t)}:x \text{ 在 }V_{\ell(t)}
       \text{ 中可由 }V_{t+1}\text{ 的有限个元素唯一定义}\}.
$$

这个定义不声称 $C_t\prec V_{\ell(t)}$。记

$$
                        \chi_t=\min(\mathrm{Ord}\setminus C_t).
$$

对任一阶段 n，取一次给出 $H_n$ 的提升 $h_n$。有

$$
 \widehat p_n=h_n\big(i|V_{\ell(\beta)+\omega}\big):
     V_{\ell(g_n)+\omega}\longrightarrow V_{\ell(b)+\omega}.
$$

它延长 $p_n$，因为 $h_n(\ell(\beta))=\ell(g_n)$，且在首个幂集上就是 $h_n(P_b)$。这里 $i$ 为固定的首跳 b 代表。对 $n<m$，$e_{nm}$ 也将 $\ell(g_n)$ 送至 $\ell(g_m)$，其相应限制记为 $\widehat E_{nm}$。

在上述更高的整个定义域上，没有预设三角等式。但在 $C_{g_n}$ 上有

$$
         \widehat p_m\widehat E_{nm}(x)=\widehat p_n(x)
                              \qquad(x\in C_{g_n}). \tag{1}
$$

这是因为两张图在 $V_{g_n+1}$ 上相同，且都把 $\ell(g_n)$ 送到 $\ell(b)$，故对由这些参数在相应秩段内唯一定义的值必相同。相同理由使 $\widehat p_n|C_{g_n}$ 无关提升的选择。无需同时选择一列提升。利用预留的 $\omega$ 秩余量还得到

$$
      \widehat p_n(C_{g_n})=C_b,\qquad
      \widehat p_n(\chi_{g_n})=\chi_b . \tag{2}
$$

第一式是将集合取像，未说单站的逐点像用尽 $C_b$。

## 三　整个地面可定义闭包是超积

对地面函数 $f:b\to V_b$，若 $\{t:f(t)\in C_t\}\in D$，就允许 $[f]_D$ 作输入。所有这些输入构成按 D 取商的成员结构。在外部有同构

$$
               \prod_{t<b}^{\mathrm{ground}} C_t/D\ \simeq\ C_b^M .
\tag{3}
$$

右边的定义及参与运算的各个 $C_t$ 都取地面计算。按 D 大集限制函数域与上述写法等价。

具体地，对足够大的 n，定义

$$
                         \pi([f]_D)=\widehat p_n(f(g_n)).
$$

因为 f 的图是地面 $V_b$ 的子集，24 给出所有充分大的 $n<m$ 都有 $f(g_m)=e_{nm}(f(g_n))$。从而 (1) 保证读数不变。相等、属于及其否定均由共同晚站的读数决定，所以 $\pi$ 是良定义的嵌入。

对于 $x\in C_b$，固定一个唯一定义公式及参数 $A_1,\dots,A_q\subseteq V_b$。地面函数 $f_x$ 在 t 处用 $A_j\cap V_t$ 在 $V_{\ell(t)}$ 中计算同一公式的唯一值，无唯一值则填空。第一节给出每个值的秩低于 b。一旦所有 $A_j$ 被同站捕获，(2) 及元素性给出 $\widehat p_n(f_x(g_n))=x$。故 (3) 满射。这里 $f_x$ 可依赖这一次给定的定义，未为所有 x 选择定义。

更强，对任意固定公式和上述有限个输入，地面 $C_t$ 结构中公式成立的指标集属于 D，当且仅当 $C_b^M$ 对应元素满足公式。把这些输入取在一个共同晚站，再用 (2) 把公式限制到 $C_{g_n}$ 后搬运即可。对外部率先量化的新函数没有这样的结论。

## 四　精确序型及其位置

有

$$
              \boxed{\displaystyle
                \operatorname{otp}
                \left(\prod_{t<b}^{\mathrm{ground}}\chi_t/D,<_{D}\right)
                   =\chi_b .} \tag{4}
$$

$C_t$ 包含所有小于 $\chi_t$ 的序数。故将 (3) 限制到这一初段，(2) 保证恰好取遍 $\chi_b$。这是全体地面 $b\to b$ 的商序中的初段。确切地说，它是 $[t\mapsto\chi_t]_D$ 以下的部分。

选择第一节例示的 $\ell$ 时，对极限首跳 b 有 $\Theta(V_b)<\chi_b$。因为每个较小的序数都可用 $V_b$ 的子集上的预良序编码，其关系可再编码成 $V_b$ 的子集。$\Theta(V_b)$ 本身也由 b 在 $V_{\ell(b)}$ 内唯一定义。

另一方面，对 $r=i\cdot k$，以

$$
 B=\{r(f)(b): f:b\to V_b\},\qquad
 \sigma=\min(\mathrm{Ord}\setminus B)
$$

记首个遗漏。第三节给定的 $f_x$ 还满足 $r(f_x)(b)=x$，因为 $r(A_j)\cap V_b=A_j$，而类函数 $\ell$ 在 $V_\lambda$ 内由固定公式给出。故 $C_b\subseteq B$。又 $r(t\mapsto\chi_t)(b)=\chi_b$，因而

$$
                        \chi_b<\sigma. \tag{5}
$$

此处函数只取 $t<b$ 的部分。严格不等式使用了 $\chi_b$ 本身也在 B 中。首个遗漏与测度秩的关系可参见 [旧稿 24](../../2026-12-25/obstructions/24-first-gap.zh-CN.md)，本节无须使用该稿的额外低图假设。

## 五　相同的局部求和式

若 $W\in C_b$ 是地面 b 上超滤，取第三节的 $f_W$，则对每个地面 $A\subseteq b$，

$$
 A\in W\quad\Longleftrightarrow\quad
      \{t:A\cap t\in f_W(t)\}\in D
       \quad\Longleftrightarrow\quad
      \{t:A\cap t\in f_W(t)\}\in U_b .
$$

第一步用 $A\in C_b$ 和公式搬运，第二步用 $r(f_W)(b)=W$。在 D 及 $U_b$ 几乎处处，局部值均为 t 上超滤。虽然 D 与 $U_b$ 不同，它们对这组同时给出的局部求和产生同一个地面值。这不说明它们对一切函数有相同读数。

## 六　已知界限

可以先将 $\ell(t)$ 取到足够大的可定义高度，一次覆盖多个较低高度的计算。例如选择 $\Theta(V_t)+\omega^2\cdot2$，便能在同一版力迫中用各个有限 $m\ge 2$ 的高度 $\Theta(V_t)+\omega\cdot m$ 分别计算第一遗漏。相邻的第一遗漏严格递增，因为下一高度不仅能保留上一高度的全部定义，还能定义上一高度的可定义闭包及首个遗漏。预留有限秩以写下满足关系即已足够。

本篇没有证明全体地面 $b\to b$ 的商序良基，也未从 (4) 推出所有地面函数商都满足通常的超幂定理。尤其是新超滤 D 在外部对新增可数列不完备，故不能直接调用那样的完备性论证。
