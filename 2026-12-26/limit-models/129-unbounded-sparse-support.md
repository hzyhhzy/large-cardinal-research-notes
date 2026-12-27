# 任意高处读取稀疏支撑与有限生成模型

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

这是 [127](127-global-stationary-spectrum.md) 在 [迭代 36](../iterations/36-stationary-indices.md) 各个判据上的应用。在同一外层 ZFC 中，固定原底集 $X=V_{\lambda+1}$ 和 proper 见证 $J$，记

$$
 M=L(X),\quad N=M[J],\quad P=L(X_*),\quad G=P[k],\quad
 s=q^J_{\omega,\omega+\omega}|P .
$$

原始根 $v_i$ 和任意 $P$ 上的真见证 $z\in N$ 都指低码在 $X_*$、临界列上确界为 $\lambda_*$ 的图。作生成参数时用 $H_*$ 上的集合图，取序数值时用 proper 延拓。记 $D_A=M[\vec v_A]$。
取任一外层无限基数 $\beta\ge |X|+|X_*|+|\Theta|$，令 $\chi=(2^\beta)^+$。对传递 ZF 内模型 $M\subseteq R\subseteq N$，按 127 的 $M$ 规范分割令

$$
 C_R^\chi=\{\xi<\chi:B^\chi_\xi\text{ 在 }R\text{ 中平稳}\}.
$$

以下公式在每个这样的 $\chi$ 上成立。

**定理。** 有

$$
 \boxed{\begin{aligned}
  C_{D_A}^\chi&=\chi\cap Y_A,
       &Y_A&=\bigcap_{i\in A}v_i[\mathrm{Ord}],\\
  C_{M[z_0,\ldots,z_{m-1}]}^\chi
       &=\{\xi<\chi:(\forall i<m)\ z_i(s(\xi))=s(\xi)\}.
 \end{aligned}}                                                    \tag{1}
$$

对任意原底见证 $u$，首次极限见证 $z\in N$，分别有

$$
  u|H\in R\iff C_R^\chi\subseteq\operatorname{Fix}u,\qquad
  z|H_*\in R\iff s[C_R^\chi]\subseteq\operatorname{Fix}z.
                                                                    \tag{2}
$$

当 $z\cdot z=k$ 时第二个右端等价于 $C_R^\chi\subseteq z[\mathrm{Ord}]$。
特别地，(1) 所列模型的 $C_R^\chi$ 全是某一固定类的初段。对任意 $R$ 没有由 (2) 直接断言这一点。

## 1　整个序数类上的计算

每一有限阶段至首次极限的映射 $I_i$ 以及 $s,v_i,k$ 都固定 $\chi$。这可用 127 §1 的外层计数，定义域分别只需 $X$ 或 $X_*$ 的有限幂。对 $z$ 同理，因为 [主 28](../main/28-finite-support.md) 提供一个共同的有限混合模型 $O_r$，这些见证在其中有标准种子计算。

以下等式在所有序数上成立，第一项甚至在所有 $M$ 成员上成立。

$$
 \begin{gathered}
     v_i I_{i+1}=I_i,\qquad
       v_j(v_i(\xi))=(k\cdot v_i)(v_j(\xi))\quad(i<j),\\
     z(s(\xi))=s_1(z(\xi))\quad(z\cdot z=k),\qquad
            z(\xi)=k(\xi)\ \Longleftrightarrow\
                          \xi\in z[\mathrm{Ord}].
 \end{gathered}                                                     \tag{3}
$$

第一式要注意有界作用与 proper 延拓的区别。取主 28 的混合极限 $H_{i+1}:N\to O_{i+1}$，限制在 $M$ 为 $I_{i+1}$，把 $J_i|H$ 送到 $v_i|H_*$。proper 超幂对任一集合的求值由该参数统一定义，故在全 $M$ 上有

$$
       v_i(I_{i+1}(a))=I_{i+1}(J_i(a))=I_i(a).
$$

第二式由 [迭代 17 §2](../iterations/17-ordinal-root-test.md) 的混合超幂把 $v_i$ 送到 $k\cdot v_i$，同样搬运 proper 超幂的求值。第三式中 $s_1$ 是从 $k_1=k\cdot k$ 开始的首次极限，限制在 $P$。在 $P[z]$ 作一次 $z$ 的扩展超幂，按 $z\cdot k=k_1$ 将 $G$ 送往 $P[k_1]$，其中内部定义的 $s$ 变为 $s_1$，所以第三式成立。末式直接是 iterate 17 §1 在 $P$ 上的等化子。

又 $s_1 k=s$，且 $s[\mathrm{Ord}]=\operatorname{Fix}k$ 由 [118](118-veblen-iteration.md) 在 $G$ 内应用。因此

$$
        z(s(\xi))=s(\xi)\quad\Longleftrightarrow\quad
                    z(\xi)=k(\xi)
             \quad\Longleftrightarrow\quad \xi\in z[\mathrm{Ord}]
                                                            \tag{4}
$$

对每一个 $k$ 的平方根都成立。

## 2　值域的交

对有限 $F\subset\omega$，令 $g_F$ 为指标小者在外的 $v_i$ 普通复合。由 (3)，当 $i<j$ 时，

$$
 v_i(\eta)\in v_j[\mathrm{Ord}]
   \ \Longleftrightarrow\
       (k\cdot v_i)(v_j(\eta))=(k\cdot v_i)(k(\eta))
   \ \Longleftrightarrow\
       \eta\in v_j[\mathrm{Ord}].
$$

这里也对 $k$ 及 $v_i$ 用了应用恒等式。剥去最小指标，得到 $g_F[\mathrm{Ord}]=Y_F$。

每个序数 $\xi$ 都落在某一 $I_m[\mathrm{Ord}]$，故由 (3) 只会被有限多个 $v_i$ 的值域漏掉。再有

$$
                    Y_\omega=I_0[\mathrm{Ord}].
$$

从右至左直接分解有限段。反向取 $\xi\in Y_\omega$，取充分晚的 $m$ 使 $J_m(\xi)=\xi$，并写成 $g_{[0,m)}(\eta)$。[主 26 §3](../main/26-independent-roots.md) 的 $h_m$ 固定组成 $g_{[0,m)}$ 的各生成参数，故固定 $\eta$。于是 $\eta\in I_m[\mathrm{Ord}]$，再用 (3) 即得。这里用到的每个序数最终固定及首次极限值域公式也见 127、118。

对余有限 $E$，由 [主 27](../main/27-expanded-sparse.md) 搬运上式，得

$$
       Y_E=I_0^E[\mathrm{Ord}]=\operatorname{Fix}(J_0^E).
$$

因 $E$ 余有限，$M_E=M,\ Q_E=D_E$。在各目标中计算 $v_i$ 的 proper 值只用低图参数和相同的 $P$，结果仍为原值。对一般 $A$ 有

$$
          Y_A=\bigcup\{Y_E:A\subseteq E,\ E\text{ 余有限}\},
                                                                    \tag{5}
$$

因为每个序数只有有限个遗漏指标。

## 3　高分割与两种判据

在 $P$ 中按同样公式取 $B^{*,\chi}_\eta$，并记 $C_s$ 为 $s|\chi$ 的极限闭点 club。于是

$$
          B^\chi_\xi\cap C_s=B^{*,\chi}_{s(\xi)}\cap C_s.
                                                                    \tag{6}
$$

整张 $M$ 表在 $\mathrm{HOD}^M\subseteq G$ 中，且每一 $I_i$ 把它送往 $P$ 表，因定义只用 $\chi$，而 $I_i(\chi)=\chi$。由 [Schlutzenberg 引理 6.4](https://arxiv.org/pdf/2006.01077#page=32)，$s$ 的扩展作用在这张表上的值亦然。两边各块的点都在 $G$ 中有可数共尾序列，所以在 $C_s$ 内都被固定，这就给出 (6)。

若 $z|H_*\in R$，则 $z|\chi\in R$，因 proper 求值可对 $P$ 内部的超幂代表计算。对 $\xi\in C_R^\chi$，在 (6) 交集中取 $z|\chi$ 的极限闭点，在 $P$ 中有可数共尾序列，故该点被 $z$ 固定。于是 $z(s(\xi))=s(\xi)$。同理或直接用 127，$u|H\in R$ 蕴含 $u$ 固定 $C_R^\chi$。

反向，$C_R^\chi\supseteq C_N^\chi=\operatorname{Fix}J\cap\chi$。故 $C_R^\chi\cap\Theta$ 在 $\Theta$ 无界，$s$ 也将其送到 $\Theta$ 中一个无界集。这两个集合都在 $R$ 内，所以由相应的低码和无界不动点可在 $R$ 中恢复见证，见 [30](30-stationary-generation.md)、iterate 36 §1。结合 (4) 得 (2)。

若 $i\in A$，以 $v_i$ 用 (2) 得 $C_{D_A}^\chi\subseteq Y_A$。另一方面，对 (5) 的每个 $E$，由 $D_E=M[J_0^E]$ 和 127 得 $\chi\cap Y_E=C_{D_E}^\chi\subseteq C_{D_A}^\chi$。得到 (1) 第一行。

## 4　有限生成的精确式

令 $w$ 为 $k,z_0,\ldots,z_{m-1}$ 的普通复合在 $H_*$ 上得到的见证。由 [迭代 15 §1](../iterations/15-finite-lifts-and-forcing.md) 及 iterate 36 §4，

$$
       P[w]=P[k,z_0,\ldots,z_{m-1}],\qquad
       M[z_0,\ldots,z_{m-1}]=P[w][\vec x].
$$

利用 $H_r(\chi)=\chi$，把 127 的单见证判据搬到含这些图的 $O_r$ 内，得

$$
     B^{*,\chi}_{s(\xi)}\text{ 在 }P[w]\text{ 中平稳}
                     \iff w(s(\xi))=s(\xi).
$$

这里可直接说明为何在任意高处仍能用普通复合。若 $d,e:P\to P$ 均 proper，写 $a_d=d|V_{\lambda_*}^P,\ a_e=e|V_{\lambda_*}^P$，令 $a=(d\circ e)|V_{\lambda_*}^P$。每个 $b\in X_*$ 都可写成

$$
                         b=(d\circ e)(f)(a)
$$

其中 $f:X_*\to X_*$ 属 $P$。确实先用适当化后的种子表示，值域可限制到 $X_*$，于是 $f\in H_*$，而适当化在 $H_*$ 上不变。特别 $d(a_e)$ 和 $a_d$ 都有此表示。另一方面任意 $x\in P$ 可写成 $d(g)(a_d)$，再写 $g=e(h)(a_e)$。得

$$
                   x=(d\circ e)(h)(d(a_e))(a_d).
$$

用前述两份表示作函数代入，即 $x=(d\circ e)(f')(a)$。故适当化的因子图在 $P$ 上满，必为恒等。这证明普通复合本身 proper。此论证在原始 $M$ 及有限复合上完全一样，所用的是 [Schlutzenberg 命题 3.5、推论 4.3](https://arxiv.org/pdf/2006.01077) 的种子表示及有界图保持。

于是 $w$ 固定 $s(\xi)$ 正好等价于每个 $z_i$ 固定该点，因为 $k$ 已经固定。由 iterate 36 §4 的逐 stem 上界证明，加入 $\vec x$ 保持 $\chi$ 的平稳集。各 stem 只用 $X_*$ 参数，在 $\chi$ 共尾的这种函数不存在。最后由 (6) 获得 (1) 第二行。
