# 用普通 extendible 与一个跨高度嵌入代替 Vopěnka 基数

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

这份稿子把 [08](08-all-games.md) 的上界降低。以下均以手稿 *A canonical model of set theory*、[02](02-external-games.md) 和 [07](07-descent.md) 的论证为条件。沿用 07 的一阶运算 $F$ 和 [06](06-weak-strategies.md) 第 1 节的获胜弱准策略定义。

## 1. 假设和结论

在 ZFC 中，取不可达 $\mu$。记 $E$ 为在 $V_\mu$ 中计算的通常的 extendible 基数，$E_1$ 为 $E$ 中又是 $E$ 的极限点的那些。假设

1. $E_1$ 在 $\mu$ 中无界。
2. 有 $t<\mu$ 是 $E$ 的极限点，且有

$$
     j:V_{\mu+\omega}\longrightarrow V_{\nu+\omega},
     \qquad j(\mu)=\nu,\quad\operatorname{crit}(j)=t,\quad j(t)>\mu
                                                               \tag{1}
$$

   初等。最后一个不等式可减为 $j(t)>t$。$\nu$ 自动不可达。

则有高度 $\mu$ 的传递模型 $W$ 满足

$$
   \mathrm{ZF}+\mathrm{DC}+\mathrm{AD}_{\mathbb R}
       +\text{有真类多个 extendible}
       +\text{任意集合上的普遍弱准确定性}.                                  \tag{2}
$$

它对外部可数列闭，且相对于 $V_\mu$ 在某个小于 $\mu$ 的不可达处有覆盖和逼近。

一组直观的充分条件是，$\mu$ 在外层是 extendible，且其下无界多个 extendible 本身是 extendible 的极限。这些基数在 $V_\mu$ 中仍 extendible，因为 $V_\mu$ 为 $\Sigma_2$ 正确，而对一个固定高度存在所需秩嵌入是 $\Sigma_2$。取其中任意一个为 $t$ 即可。这里只谈一个基数以下的分布。下文不为整个下降列要求带谓词的 extendibility。

## 2. 共同小样本与极限交

取外层 $V_\rho$，$\rho$ 不可达，$R\subseteq V_\rho$ 是同高度的传递 ZF 模型。按 [10](10-cover.md) 的约定，在外层不可达 $d<\rho$ 处，内部小指空集或在 $R$ 中有从某个 $R_\xi$ 到该集的满射，$\xi<d$。外部小指基数 $<d$。简写 $R$ 的这两条性质为「$d$ 处覆盖和逼近」。以下用的三条事实都在外层 ZFC 中证明。

**(a) 提高门槛。** 若 $R$ 在 $d$ 处有两性质，则对每个外层不可达 $e$，$d<e<\rho$，它在 $e$ 处也有两性质。逼近直接。为覆盖给定的 $\sigma\subseteq R$，$|\sigma|<e$，取 $Z=R_\gamma$ 包含它作为子集。对 $Z$ 指定可数语言的任意外部结构。可以得到

$$
    \sigma\subseteq C\subseteq Z,\qquad
    |C|<e,\qquad C\prec Z,\qquad C\in R.                           \tag{3}
$$

结构包含 $\in$。从 $\sigma$ 出发作 $d$ 步递增闭包。每一步加入一组 Skolem 函数的值，并为当前集合的每个基数 $<d$ 的子集加入一个在 $R$ 中小的覆盖，与 $Z$ 取交。限步取并。由于 $e$ 正则强极限，每步及最后的并大小都 $<e$。对任意 $R$ 中的 $d$-小测试集 $a$，$a\cap C$ 基数 $<d$，由 $d$ 正则它已包含在某一阶段。因此有 $Y\in R$ 满足 $a\cap C\subseteq Y\subseteq C$，即 $a\cap C=a\cap Y\in R$。逼近给 (3)。非空情形下，$C$ 的成员关系外延，其传递坍缩在 $R$ 中，因外层大小 $<e$ 故秩 $<e$。用坍缩的逆得到内部小性，定义域不足整个低秩时把其余点送到一个固定元素即可。空集直接处理。

**(b) 后继合成。** 设 $D\subseteq R\subseteq V_\rho$ 都是同高度的传递 ZF 模型，$D_\gamma\in R$ 对一切 $\gamma<\rho$ 成立。若 $R$ 相对于 $V_\rho$ 在 $d$ 处有两性质，$D$ 相对于 $R$ 在 $d$ 处也有两性质，则 $D$ 相对于 $V_\rho$ 也有两性质。覆盖先用 $R$，把所得集合与一个足够高的 $D_\gamma$ 取交，再用 $D$。逼近时，若 $A\subseteq D_\gamma$ 被 $D$ 逼近，则对每个 $R$ 中的小测试集 $a$，在 $D$ 中有小集 $Y$ 覆盖 $a\cap D_\gamma$，于是 $A\cap a=(A\cap Y)\cap a\in R$。先由 $R$ 的逼近得 $A\in R$，再由第二个逼近得 $A\in D$。

**(c) 极限合成。** 设 $\langle R_i:i<\zeta\rangle$ 都是上面的模型，$\zeta\le d$，每层在 $d$ 处有覆盖和逼近。设 $D=\bigcap_{i<\zeta}R_i$ 已经是同高度的传递 ZF 模型。那么对每个外层不可达 $e$，$d<e<\rho$，$D$ 有 $e$ 处覆盖和逼近。

确实，给 $\sigma\subseteq Z=D_\gamma$，$|\sigma|<d$。与 (a) 同样构造 $C\prec Z$，但只须每步在某一 $R_i$ 中取一个小覆盖并与 $Z$ 取交，把各个 $i$ 在 $d$ 步中都排进共尾多次。这里 $Z\in D$。由于每步大小 $<d$，最后 $|C|\le d$。对 $R_i$ 的任一小测试集，测试集与 $C$ 的交在某个足够晚的第 $i$ 层覆盖时已稳定。由各自逼近，$C\in D$，仍由坍缩，$C$ 在 $D$ 中 $e$-小。这已足够证明 $D$ 的 $e$-逼近，具体地，若 $A\subseteq D_\gamma$ 被 $D$ 在 $e$ 处逼近，给每个第 $i$ 层 $d$-小测试集 $a$，把上述覆盖用于 $\sigma=a\cap D_\gamma$，由 $A\cap a=(A\cap C)\cap a\in R_i$ 得 $A\in R_i$。对每个 $i$ 都如此。最后要覆盖任意大小 $<e$ 的 $\sigma$，在 (a) 的每步对每个 $<d$ 子集分别在**每一层**加入一个小覆盖并与 $D_\gamma$ 取交。由 $\zeta\le d<e$，同样得到 $|C|<e$ 且 $C\in D$。外延坍缩给内部小性。

## 3. 低参数与普通 extendible 的继承

继续设 $R$ 在 $d$ 处有两性质。任一外层不可达 $\lambda$ 满足 $d<\lambda<\rho$ 时，$R_\lambda$ 在 $V_\lambda$ 中也有两性质，见 10 第 4 节。反过来，在这个高度上，参数

$$
                       (d,R\cap H(d^+))
$$

唯一决定 $R_\lambda$。这里 $H(d^+)$ 在外层计算。可用手稿 Theorem 3.8 或 [17 第 1 节](../main/17-club-recovery.md) 的同高证明。特别地，若 $k:V_{\lambda+\omega}\to V_{\lambda'+\omega}$ 非平凡初等，$k(\lambda)=\lambda'$，$\operatorname{crit}(k)>d$，$\lambda'<\rho$，则

$$
              k(R_\lambda)=R_{\lambda'},\qquad
              k\upharpoonright R_\alpha\in R\quad(\alpha<\lambda).
                                                                    \tag{4}
$$

这里第一式用低参数被固定和同高唯一性。第二式对图用 $d$-逼近。对 $R$ 内的任一小测试集，把测试集中的有序对投到第一坐标，只留 $R_\alpha$ 中的那些。取部分满射 $f$，定义域含在 $R_\xi$，$\xi<d$，值域为这一投影。$f\in R_\lambda$，故 $k(f)\in R$，由 $k$ 固定整个定义域逐点得到

$$
                 \{(f(u),k(f)(u)):u\in\operatorname{dom} f\}\in R.
$$

再与测试集取交即可。

另有一个低阶正确性事实，任一外层不可达 $\eta$，$d<\eta<\rho$，都有

$$
                            R_\eta\prec_{\Sigma_1} R.              \tag{5}
$$

给定来自 $R_\eta$ 的参数和一个 $\Delta_0$ 公式的存在见证，在足够高的 $Z=R_\gamma$ 中取 (3) 的 $C$，令 $e=\eta$，初始集合包含参数的整个传递闭包。$C$ 内有见证。在 $R$ 中把 $C$ 坍缩，参数不动，坍缩出的见证已在 $R_\eta$。这是 (5)，未假设 $R$ 有选择公理。

在 $V_\rho$ 内若 $\delta>d$ 是普通 extendible，且高于它的不可达无界，则它是 $R$ 的截段界，即在 $R$ 中 extendible 且 $R_\delta\prec_{\Sigma_3}R$。第一条由 (4) 对足够高的不可达秩作限制。为第二条，任一 $\Sigma_2$ 存在断言若在 $R$ 成立，取 (4) 中临界点 $\delta$ 的 $k$，令 $k(\delta)$ 超过该存在见证的秩。这个断言对原低参数在 $R_{k(\delta)}$ 成立，因为 $\Pi_1$ 向下保持。由 $k$ 的初等性在 $R_\delta$ 成立。反方向由 (5)。因此 $R_\delta\prec_{\Sigma_2}R$。对 $\Sigma_3$ 存在断言同理，此时 $\Pi_2$ 部分向 $R_{k(\delta)}$ 的保持使用 (5)，因为 $k(\delta)$ 在外层不可达。反方向用已经证明的 $\Sigma_2$ 正确性。这就得到了所需的 $\Sigma_3$ 正确性。

## 4. 低处把列作到 $t$

在外层对 $V_\mu$ 作 [08](08-all-games.md) 的递归

$$
       M_0=V_\mu,\qquad M_{s+1}=F(M_s),\qquad
       M_r=\bigcap_{s<r}M_s\quad(0<r\text{ 极限}),
$$

只需要列到 $t$。递增枚举 $E=\{\delta_i:i<\mu\}$，置 $d_s=\delta_{s+1}$。因为 $t$ 是不可达且是 $E$ 的极限点，对每个 $s<t$ 有 $d_s<t$。

归纳证明每个 $M_s$ 是对外部可数列闭的传递 ZF 模型，且相对于 $V_\mu$ 在 $d_s$ 处有覆盖和逼近。起始步直接。由第 3 节，在第 $s$ 层，高于 $d_s$ 的每个 $E$ 中成员都是截段界。所以 $E_1$ 的一个尾段给出无界多个 07 的选取点。在非起始层，AD 由 $M_1$ 的整数博弈策略和实数保持得到，故 $\mathrm{DC}_{\omega_1}$ 失败，如同 08 第 2 节。特别地，归纳假设保证每次可用 07。

后继步令 $d=d_{s+1}$。由第 2 节 (a)，$M_s$ 在 $d$ 处有两性质。07 给出 $M_{s+1}$ 的 ZF 和可数闭性，并给出 $M_{s+1}$ 相对于 $M_s$ 的 $d$-逼近。在此处也有 $d$-覆盖。若 $\sigma\in M_s$，$\sigma\subseteq M_{s+1}$，并有 $M_s$ 的秩 $<d$ 的小性来源，取充分高的选取点 $\lambda$，在 07 的 $U_\lambda$ 中，$d$ 仍 extendible，所以 $\sigma$ 大小 $<d$。用手稿 Theorem 3.7 的覆盖，取

$$
           \sigma\subseteq Y\in N^{U_\lambda}=(M_{s+1})_\lambda
$$

以及其中的小性见证。二者在 $M_{s+1}$ 中。由第 2 节 (b) 得所需的后继结论。

在极限 $r\le t$，由 08 第 4 节的外部同时反射证明，$M_r$ 是 ZF 模型。这里只用 $\mu$ 的不可达性和固定公式 $F$。具体地，对每个 $\gamma<\mu$ 取高于 $\gamma+r+\omega$ 的 $\alpha<\mu$ 同时满足 $(M_i)_\alpha\prec M_i$，$i<r$。在每个 $M_i$ 中从 $(M_i)_\alpha$ 起对递归的尾段用同一公式，得到 $(M_r)_\alpha$，故 $(M_r)_\gamma\in M_r$。对交模型再作一次外部反射，利用这些秩截段的满足关系得到分离、替换，幂集由截段直接取得。可数列闭性由交保持。令 $d=\delta_r$，则 $r\le d$，且对所有 $s<r$ 都有 $d_s<d$。第 2 节 (a)、(c) 在 $e=d_r$ 给出交模型的两性质。

不需要这些层作为一个谓词被某个临界点保持。整条长度 $t+1$ 的列只是 $V_{\mu+\omega}$ 中的一个集合。

## 5. 升到高处，给低游戏找证书

把上述列用 (1) 送到

$$
               \langle R_s:s\le j(t)\rangle
                      =j(\langle M_s:s\le t\rangle).
$$

各层现在是 $V_\nu$ 的内模型。前面已验证的每层 ZF、可数闭性、07 的输入假设和后继公式，以及极限交按初等性成立。这些都是对集合结构的断言，所需的满足关系可在列上方有限多个秩中计算。对每个 $s<t$，$j(s)=s$，故

$$
                          R_s=j(M_s).
$$

这个等式并未要求 $R_s$ 是某个事先在外层定义的真类模型的截段。只用 $d_s<t$，故 $j$ 固定 $d_s$ 和 $M_s\cap H(d_s^+)$。于是 $R_s$ 在 $V_\nu$ 中有 $d_s$ 处覆盖和逼近。由截段及同高唯一性，

$$
                   (R_s)_\mu=M_s,\qquad
                   j\upharpoonright X\in R_s\quad(X\in M_s).       \tag{6}
$$

第二式可直接对 $R_s$ 用 (4) 的图逼近证明。具体地，给 $R_s$ 内部的 $d_s$-小测试集，把其中有序对的首坐标投到 $X$，取 $R_s$ 内部的部分满射 $f$，其秩小于 $\mu$。由第一式 $f\in M_s$，所以 $j(f)\in R_s$。这就足够检验图的逼近。

令 $W=M_t$，$R=R_t$。取 (6) 的交，得到

$$
        R_\mu=W,\qquad j\upharpoonright X\in R\quad(X\in W).       \tag{7}
$$

还有一件重要的事。虽然直接传递 $d_t$ 会得到 $j(d_t)>\mu$，但 $R$ 在 $V_\nu$ 中另有低于 $\mu$ 的覆盖和逼近。对所有 $s<t$，把 $R_s$ 的门槛提高到 $t$，然后对长度 $t$ 的列用第 2 节 (c)，可取任意外层不可达 $e$ 满足 $t<e<\mu$。这里 $t$ 为不可达，因它是 (1) 的临界点。

给 $W$ 中任意非空 $X$ 与 $A\subseteq X^\omega$。由下降性和 (7)，

$$
        j(X),j(A)\in R_{j(t)}\subseteq R_{t+1}=F(R),
        \qquad b=j\upharpoonright X\in R.
$$

双方的可数列闭性及 $j$ 固定自然数给出 $A=(b^\omega)^{-1}j(A)$。于是 07 给出 $R$ 内该游戏某方的获胜弱准策略。

## 6. 把证书压回低处

下面的压缩对任何在不可达 $\mu$ 以下已有第 2 节 (a) 所需覆盖和逼近的 $R$ 成立。把刚取得的策略、全部辅助材料、$X,A$ 及其传递闭包所需对象放到充分高的 $R_\gamma$ 中。具体地，可先在 $R$ 中把策略写成有限历史到非空的「落子与新记忆」对集合的表，配一个记忆集。可在无关历史上填入任意固定落子与记忆，以取得全表。

在第 2 节 (3) 取上界为 $\mu$，要覆盖的初始集含策略表及其记忆集作为元素，并含 $\{X,A\}$ 的整个传递闭包作为子集。该初始集大小 $<\mu$。得 $C\in R$，$|C|<\mu$，$C\prec R_\gamma$。其传递坍缩在 $R$ 中且秩 $<\mu$。坍缩固定 $X,A$ 和其传递闭包的每一元。坍缩后的策略表和记忆集在 $R_\mu=W$。

验证策略时只用有限历史。每一条由坍缩后记忆集及 $X$ 的元素组成的有限历史都可由逆坍缩送回 $C$。原表对此有非空答复集，$C$ 中有答复。故新表在要求的每处都有合法答复。若新表在 $W$ 有反例对局，把记忆沿逆坍缩逐项送回，得到 $R$ 中反驳原表的对局。实际落子不动，胜负不动。这不要求 $C$ 对可数列闭，也不要求坍缩后的结构正确判定所有无限对局。因此 $W$ 有普遍弱准确定性。

最后，$W$ 有真类多个 extendible 和 07 的输入性质，由第 3、4 节。由 [11](11-fixed-point.md) 的 (1) 得

$$
                         \mathcal P(\eta)^W=\mathcal P(\eta)^{F(W)}
                         \quad(\eta<\mu).
$$

$\mathrm{AD}_{\mathbb R}$ 也可直接看出。在 $R$ 里 $j$ 固定整个实数游戏及其获胜集，因为其秩低于 $t$。所以游戏在 $F(R)$ 中，有普通获胜策略。此策略秩低于 $\mu$，故已在 $W$ 中。有效性由各方对实数列一致。

## 7. 边界

这比 [08](08-all-games.md) 少了对整列的带谓词反射。代价是 (7) 中的高层 $R$ 与低层 $W$ 高度不同。第 6 节给出序数集的一致性，单凭此处的论证没有把 $F(W)$ 与 $W$ 的全部集合等同起来。若要使用 [25](25-closed-virtual-berkeley.md) 中不动点模型的进一步应用，仍须另证等号。
