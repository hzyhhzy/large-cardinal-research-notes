# 56　完整余量处也有共尾多的真实实现

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

本篇把 [55](55-cofinal-true-extensions-at-a-fixed-target.md) 推至原 [10](10-outer-measure.md) 的完整高度。此时整个实现关系超出了目标能量化的范围，不能在 55 中直接代入端点。下面通过从一张真实图逐步得到其他真实图，避免搬运那个关系。

## 一　结论

设 $10(d)$，仍取它的最小目标 $L$ 和相应的

$$
                   p:V_\theta\prec V_\Lambda,\qquad
        \theta=d+\omega\cdot2,\qquad\Lambda=L+\omega\cdot2,
        \qquad\operatorname{crit}(p)=d,\quad p(d)=L .
$$

采用 55 第一节的 $s_i,B_i$ 及 $K=K_d$，特别地 $B_0=D$。固定任意 $n<\omega$、$Y\in B_n$。在所有同样满足 10 的
$e:V_\theta\prec V_\Lambda$ 中，即使要求

$$
                         B_i^e=B_i\ (i<n),\qquad Y\in B_n^e ,
$$

仍有

$$
                               \sup_e R(B_n^e)=K .              \tag{1}
$$

这些图的临界点为 $d$，目标仍为 $L$。因此 $n=0$ 时，在第一实现目标本身，保留任意一项指定大集，真实支撑测度的秩仍共尾。$n>0$ 时，先前测度完全保留，还保留 $p(Z)\cap s_n$ 对每个 $Z\subseteq d$ 的值，按 55 第一节的初段读取。第一节的结论逐个 $n,Y$ 成立。

## 二　在完整高度上一次产生新图

写 $\theta_j=d+\omega+j,\ \Lambda_j=L+\omega+j$，其中 $j<\omega$。暂用 $a$ 表示任意一张上述高度的真实图，满足 10。取

$$
            t:V_\theta\prec V_\theta,\qquad t(d)=d,
            \qquad F_{t\restriction V_d}\in B_0^a .
$$

在外部定义

$$
                     q=a^+(t)=\bigcup_{j<\omega}a(t\restriction V_{\theta_j}).
$$

这是 $V_\Lambda$ 上的初等自图。为免误用任意秩段上初等图的并，直接对每个固定公式 $\varphi$ 验证。在 $V_\theta$ 中以下断言成立，所有 $V_{\theta_j}$ 中的有限输入 $\vec x$ 都满足

$$
                 \varphi(\vec x)\ \longleftrightarrow\
                  \varphi((t\restriction V_{\theta_j})(\vec x)).
$$

此处两边的公式在**整个** $V_\theta$ 中解释。把该断言连同参数 $t\restriction V_{\theta_j},\theta_j$ 沿 $a$ 搬运，就得在整个 $V_\Lambda$ 中对全部 $V_{\Lambda_j}$ 输入所需的等式。不同 $j$ 的限制相容，所以并图初等。又 $q(L)=L$，由固定点集条件有 $q(d)=d$。于是 $q$ 固定每个 $\theta_j,\Lambda_j$。

再令

$$
                     a'=q^+(a)=\bigcup_{j<\omega}q(a\restriction V_{\theta_j}).
$$

这是另一张 $V_\theta\to V_\Lambda$ 的初等图。对上面同一个检验，将左边换成 $V_\theta\models\varphi(\vec x)$，右边换成 $\varphi((a\restriction V_{\theta_j})(\vec x))$，在 $V_\Lambda$ 中沿 $q$ 搬运即可。左边使用的 $V_\theta$ 是目标内的一个集合且被 $q$ 固定。故新图也是临界点 $d$，且 $a'(d)=L$。通过有界截段中的定义逐项得到

$$
                     B_i^{a'}=q(B_i^a),\qquad s_i^{a'}=q(s_i^a).
                                                               \tag{2}
$$

因此 $P(d,B_0^{a'})$ 成立，$a'$ 的确见证 10。$q$ 整图和 $a'$ 整图不需要是 $V_\Lambda$ 的成员。

## 三　全部有限次操作的秩界被每张可用图固定

在第二节的操作上另加两个条件，要求

$$
                         q(Y)=Y,\qquad q(B_i^a)=B_i^a\quad(i<n).
                                                               \tag{3}
$$

称此步可用。由 (2) 保留了原有前缀及 $Y\in B_n^a$。从 $a$ 开始，允许任意有限次可用操作，包括零次。令 $S_m(a)\subseteq K$ 为恰好 $m$ 步可达的图 $b$ 所给出的 $R(B_n^b)$ 的全体。在外部取

$$
                  \delta_a=\sup\{\beta+1:
                                    \beta\in\bigcup_{m<\omega}S_m(a)\}
                            \le K .                              \tag{4}
$$

这些是 $V_\Lambda$ 中的低秩集合和序数。

**关键等式。** 对任一步 $a'=q^+(a)$ 满足 (3)，有

$$
                         q(S_m(a))=S_m(a')\quad(m<\omega).
                                                               \tag{5}
$$

这里要验证整集合的像，仅有逐点像包含并不够。

对每个固定 $m$，$S_m(a)$ 可在 $V_\Lambda$ 中从 $d,L,Y,n$ 和 $a\restriction V_{\theta_{10m}}$ 唯一定义。先看 $m=0$，种子递归只使用 $a$ 在 $d$ 的子集上的值和既有的秩表，故余量足够。对后继步，只需说明给定 $a\restriction V_{\theta_{j+10}}$ 及 $t$ 就能判断这一步是否合法，并读出 $a'\restriction V_{\theta_j}$。确实，

$$
            a'\restriction V_{\theta_j}
                 =\big(a(t\restriction V_{\theta_{j+5}})\big)
                                     (a\restriction V_{\theta_j}).
$$

其中 $a\restriction V_{\theta_j}\in V_{\Lambda_{j+5}}$，而 $t\restriction V_{\theta_{j+5}}\in V_{\theta_{j+10}}$，使用通常的有序对编码留有余量。公式右端只用了给定截段。所有合法性条件也只需 $t$、$a$ 的低段和 $q$ 在 $V_{\Lambda_{j+5}}$ 的限制。在 $V_\Lambda$ 中能量化**全部** $t:V_\theta\prec V_\theta$，因为 $\theta$ 远低于 $L$。因此对每个固定的有限步数，反复应用该读法就得到所需定义。这里不在目标内重新判断完整图 $a$ 的初等性。每一步由第二节在外部保证产生真实图。

由 $q(a\restriction V_{\theta_{10m}})=a'\restriction V_{\theta_{10m}}$，可沿 $q$ 搬运这一固定长度的定义，得 (5)。又 $q$ 固定 $\omega$ 中每个数，所以把整张 $S_m(a)$ 表送到 $S_m(a')$ 表。由 (4)，

$$
                           q(\delta_a)=\delta_{a'}\le\delta_a .
$$

后一不等式只用从 $a'$ 继续做的每个有限过程都能在前面接上当前一步。序数不下降，故

$$
                           q(\delta_a)=\delta_a.                 \tag{6}
$$

## 四　用一个共同固定的上界反证

设 $\delta=\delta_p<K$。由零步情形 $s_{n+1}=R(B_n)<\delta$。使用 [54](54-the-fork-at-the-exact-rank.md) 第二节并按 55 第二节补充秩关系所得的低秩码 $G$，不加入实现关系 $\mathcal R$。把 $\delta$ 另编码成

$$
                         J_\delta=\{C\in\mathcal A:r(C)<\delta\}.
$$

取 $f_j:d\to V_d$ 表示 $G$ 中各项，均以 $d$ 为种子。这里不要求用这种函数表示 $J_\delta$。

在 $V_L$ 内取所有 $t:V_\theta\prec V_\theta$，要求临界点小于 $d$，固定

$$
                      d,\quad G,\quad J_\delta,\quad
                      Y,\quad\vec f,\quad B_0,\ldots,B_n .
$$

这些要求有候选。由 [24](24-finite-ordinal-parameters.md) 取高图固定各项及序数 $\delta$，再限制到 $V_\theta$。每张 $B_i$ 都可以用自己的秩和一个隔离集定义，$G$ 用 54 的允许参数，故这一调用只用了有限个序数和有限个 $X$ 输入。

取临界点最小的 $t$，令 $q=p^+(t)$。由 $t(B_i)=B_i$，固定点集 $F_{t\restriction V_d}$ 在每张 $B_i$ 中，故 $q(s_i)=s_i$ 对 $i\le n$ 成立。于是 $q$ 固定 $d$，并且在 $X$ 上与 $t$ 相同。特别地 $q(Y)=Y$，还固定各 $f_j$。它也固定 $G$，因为对每个相应的 $f_j$，

$$
                             q(p(f_j)(d))=p(t(f_j))(d).
$$

当 $i<n$ 时，$B_i$ 的秩 $s_{i+1}$ 已固定，所以 $q(B_i)=B_i$。这正好说明当前一步满足 (3)。由 (6)，$q(\delta)=\delta$，故 $q(J_\delta)=J_\delta$。

若 $q(s_{n+1})=s_{n+1}$，则 $q(B_n)=B_n$，故 $q$ 固定低图候选族及其最小临界点。但 $q$ 在 $V_d$ 上延长所选的 $t$，矛盾。因此

$$
                           q(s_{n+1})>s_{n+1}.
$$

另一方面，令 $u$ 是 $t$ 在 $G$ 的码结构上诱导的图，则

$$
                  u(s_{n+1})=s_{n+1},\qquad u(\delta)=\delta .
$$

第一式用 $t(B_n)=B_n$，第二式用 $t(J_\delta)=J_\delta$ 及预良序 $r$ 取遍 $K$。具体地，任取 $r$ 秩为 $\delta$ 的一个点，它的严格低秩点全体恰为 $J_\delta$，故其像也有同一秩。

最后 $u,q$ 在 $X$ 上相同，且都保持 54 的 $\Pi$。由 $s_{n+1}<\delta<K$，取 $x\in X$ 满足 $\pi_\delta(x)=s_{n+1}$。两图对该输入、下标及表都一致，迫使它们在 $s_{n+1}$ 上也一致，矛盾。因此 $\delta_p=K$，证明 (1)。

## 五　此处未得到的结论

1. (1) 给出了在完整高度上的新真实图。对任意指定的有限前缀可以改动下一张，不意味着任意一条每个有限前缀都可实现的无穷列有共同真实实现。
2. 由 [20](20-virtual-support-at-the-first-target.md) 已知非真实测度也可有共尾高秩。两族的 $R$ 秩共尾不保证它们有相同的其他函数商序号。
3. 第二节取并用到了源和目标有相应的极限余量，第三节只处理每次给定的有限长度。没有在 $V_\Lambda$ 中量化所有 $V_\Lambda$ 上的自图，或把整张 $p$ 当成其中的参数。
