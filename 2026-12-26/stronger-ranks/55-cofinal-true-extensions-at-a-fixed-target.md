# 55　固定目标和已知种子后，下一张真实测度的秩仍共尾

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

此处有一条与 [20](20-virtual-support-at-the-first-target.md) 互补的结论。那里得到共尾高秩的非真实正规测度。这里保持同一目标 $L$，在每个严格短于原图的余量上，也得到共尾高秩的**真实**正规测度。它们甚至可以保留给定的全部有限个先前种子测度而改变下一张。

## 一　结论与记号

设 $10(d)$，取原图

$$
                   p:V_{d+\omega\cdot2}\prec V_{L+\omega\cdot2},
                         \qquad \operatorname{crit}(p)=d,\quad p(d)=L .
$$

仍取 20 的最小目标，使用 28 的模型和 54 的编码。按[旧稿 25](../../2026-12-25/obstructions/25-canonical-regular-ladder.zh-CN.md) 定义

$$
   s_0=d,\qquad B_i=\{Y\subseteq d:s_i\in p(Y)\},\qquad
                    s_{i+1}=R(B_i).
$$

其中 $B_0=D$。对另一张定义在至少 $V_{d+1}$ 上的图 $e$ 用 $B_i^e,s_i^e$ 表示同一递归的结果。若只需有限步，定义只涉及这些步。

**定理。** 取任意 $1\le \tau<\omega\cdot2$、$n<\omega$、$Y\in B_n$。有

$$
                       e:V_{d+\tau}\prec V_{L+\tau},
                          \qquad \operatorname{crit}(e)=d,\quad e(d)=L
$$

使以下各项同时成立。
* $P(d,B_0^e),Q(d,B_0^e)$。
* 对 $i<n$ 有 $B_i^e=B_i$，因而 $s_i^e=s_i$ 对 $i\le n$ 成立。
* $Y\in B_n^e$，且 $s_{n+1}^e=R(B_n^e)$ 可在 $K=K_d$ 中任意高。

特别地 $n=0$ 时，得到同一个 $L$ 上的真实支撑测度，秩在 $K$ 共尾。$n>0$ 时，可以要求原正规测度 $D$ 整张不变。若 $n>0$，还自动有

$$
                    e(Z)\cap s_n=p(Z)\cap s_n\qquad(Z\subseteq d).
$$

事实上 $B_{n-1}$ 的函数商在 $s_n$ 以下逐序号读出所有种子 $\eta<s_n$ 的测度，见旧稿 25 第三、四节。为使新图也有相同的初段读取，只需第五节的附加关系。

本定理没有在 $\tau=\omega\cdot2$ 这个端点下结论，也没有为不同 $n$ 的要求构造一张同时适用的新图。

## 二　额外的低秩关系可以保持

选一个 $\nu<\omega\cdot2$，足够大，使

$$
                          \nu>\tau+10,\qquad \nu>\omega .
$$

若 $\tau$ 有限也可如此取。令 $\mathcal R\subseteq\mathscr U_d^{n+1}$ 为所有由第一节所要求的 $e$ 得到的有限元组，先不指定前缀、$Y$ 或最后的高秩，只要求 $B_0^e$ 满足 $P,Q$。这张关系属于 $V_{d+\omega}$，且在 $V_{L+\nu}$ 中仅由 $d,L,\tau,n$ 定义。见证图和相应集合满足关系均有足够余量。可用固定标签将其他有限个同样秩低且在同一高度由这些参数定义的关系一并保存。

以下把 [54](54-the-fork-at-the-exact-rank.md) 的 $G$ 扩充到还记下 $\mathscr U_d$ 及

$$
                  \{(B,C)\in\mathscr U_d\times\mathcal A:
                                              R(B)=r(C)\}.
$$

这部分仍在 $T_p$，以有限组 $f_j:d\to V_d$ 表示。额外的 $\mathcal R$ **不假设**在 $T_p$，另作处理。

## 三　保留真实实现关系的图族非空

在 $V_L$ 中考虑初等自图 $t:V_{d+\nu}\prec V_{d+\nu}$ 的下列要求。临界点小于 $d$，固定 $d,G,\mathcal R$、每个 $f_j$ 和 $Y$，还固定 $B_0,\ldots,B_n$ 每一张测度。

不能直接用 [24](24-finite-ordinal-parameters.md) 要求固定 $\mathcal R$，因为它用到了目标 $L$ 的外部实现。先用 24 取一张非平凡的 $q_0:V_{d+\nu}\prec V_{d+\nu}$，临界点小于 $d$，固定 $d,D$、各 $f_j$ 与 $Y$。这只需先取一张高度充分的图再限制，且 $\nu$ 自动固定。由 $q_0(D)=D$ 得 $F_{q_0\restriction V_d}\in D$。令

$$
                             q=p(q_0).
$$

这是 $V_{L+\nu}$ 上的初等自图，固定 $L,d$，因而固定外部定义的 $\mathcal R$。也固定 $Y,f_j$，由表示式还固定 $G$。这里对 $p$ 的使用合法，因为 $q_0$ 的图只比 $d+\nu$ 高出有限层。

在 $L$ 以下取一座由 $d$ 定义且高于 $K+\omega$ 及上述低处编码的极限高度 $\Gamma$，使 $q(\Gamma)=\Gamma$。考虑 $q_m=q^m(q\restriction V_\Gamma)$。每个 $q_m$ 仍固定 $G,\mathcal R,Y,d,f_j$，因为它们本来就在 $V_\Gamma$ 中且为 $q$ 所固定。对每个 $i\le n$，序数 $s_{i+1}$ 最终为所有尾图固定，故 $B_i$ 也最终固定，用原秩表的严格移动结论即可。取一个足够晚的 $q_m$ 限制到 $V_{d+\nu}$，就得到了所需候选。这证明了非空，未给真实实现关系使用额外的低处可定义性假设。

## 四　在任意指定的下一层分歧

对第三节的候选取临界点最小的 $t$。在 54 的编码结构上记诱导图为 $u$，再令 $v=p(t)$。则 $u$ 的序数作用满足

$$
                       u(R(B))=R(t(B))\qquad(B\in\mathscr U_d),
$$

由第二节加入的关系得到。对每个 $i\le n$，由 $t(B_i)=B_i$ 得 $F_{t\restriction V_d}\in B_i$。所以 $v(s_i)=s_i$。特别地 $v$ 固定 $d,L$，故也固定 $\mathcal R$。它以和第三节相同的方式固定 $G,Y,f_j$。

若 $v(s_{n+1})=s_{n+1}$，则 $v$ 固定全部 $B_i$ 对 $i\le n$。这是因为各自的 $R$ 秩已固定。此时 $v$ 固定定义第三节候选族所需的全部参数，因此固定所选 $t$ 的临界点，矛盾。由原秩的式子，有

$$
                         u(s_{n+1})=s_{n+1}<v(s_{n+1}).
$$

旧稿 25 第四节给

$$
                  \{p(f)(s_n):f:d\to V_d\}\cap K=s_{n+1}.
$$

对 $\beta<s_{n+1}$，取 $f:d\to d$ 满足 $p(f)(s_n)=\beta=[f]_{B_n}$。由 $v(s_n)=s_n$，

$$
                    v(\beta)=p(t(f))(s_n)<s_{n+1}.
$$

严格小于是因 $v(\beta)<K$，且它仍在上述生成集合中。故 $v(\beta)=[t(f)]_{B_n}=u(\beta)$。最后一个等号用 54 第四节的商序同构编码。对 $s_{n+1}$ 以上的 $\beta<K$，用 $\pi_\beta$ 读出 $s_{n+1}$，即得 $u(\beta)\ne v(\beta)$。

## 五　共尾性及截段保持

令 $z=u\circ v$ 作用在 $K$ 上，在低处的实际编码对象上则用 $w=t\circ(v\restriction V_{d+\nu})$。两者的序数秩相容，$R(w(B))=z(R(B))$。在 $K$ 中，

$$
                            \sup_{m<\omega}z^m(s_{n+1})=K .
$$

否则上确界 $\lambda<K$，这条有界列按 [28](28-bounded-sequences.md) 属于 $W'$，也属于 $H$。两图在这条列的上确界处连续，故 $z(\lambda)=\lambda$。两图都不减小序数，于是都固定 $\lambda$，与第四节的全尾分歧矛盾。

原元组 $(B_i:i\le n)$ 在 $\mathcal R$ 内。每个 $w^m$ 保持这张关系、固定 $Y$，并且当 $i<n$ 时固定 $B_i$。后一项因为 $v$ 已固定 $s_{i+1}$。故每个

$$
                   (B_0,\ldots,B_{n-1},w^m(B_n))
$$

仍有真实实现，最后一项含 $Y$，且秩恰好沿上列共尾。这一步没有选择一列图，只逐个断言真实实现的存在性。

若 $n>0$，在第二节定义 $\mathcal R$ 时，可再要求同一张实现图 $e$ 对每个 $\eta<s_n^e$ 都有 $f:d\to d$ 满足

$$
                      e(f)(s_{n-1}^e)=\eta .
$$

这是同一高度内可检验的条件，原图的限制满足它。故第三、四节及本节仍适用。函数商保序嵌入序数，故这些点的求值恰是 $[f]_{B_{n-1}^e}$。又 $B_{n-1}^e=B_{n-1}$，所以对任意 $Z\subseteq d$ 和 $\eta<s_n$，取该序号任一代表 $f$，即有

$$
       \eta\in e(Z)\quad\Longleftrightarrow\quad
          f^{-1}[Z]\in B_{n-1}\quad\Longleftrightarrow\quad \eta\in p(Z).
$$

这就证明了开头的截段等式。

本篇的共尾性只针对 $R$ 秩。对 $B_0^e$ 使用 20 第四节的函数 $g$，在固定目标处仍有 $[g]_{B_0^e}=\gamma_L$。故本篇和 20 测到的是同一秩高度内两种不同的行为。
