# 在 I0 界内把弱准策略的记忆降到走子板，得到 $K_0$ 中的 $W$ 测度

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

**条件与结论。** 外层为 ZFC 加 I0，$\lambda$ 是临界列的上确界。这里 $W$ 取 [09](09-i0-low-ranks.md) 的下降列极限模型，令

$$
     B=\{b\subseteq W:\forall\xi<\lambda\ (b\cap V_\xi\in W)\},
                      \qquad K_0=L(B).
$$

这次 $W$ 的取法有别于 [主稿 10](../main/10-canonical-transfer.md) 中的 $N^{V_\lambda}$。沿用 09 的输入和证明，包括外部的 canonical 模型手稿、[02](02-external-games.md)、[07](07-descent.md) 及 [08](08-all-games.md)。以下不依赖 [11](11-fixed-point.md) 的不动点判据。反射使用 [Cramer, Definition 3.2, Theorem 3.7](https://sites.math.rutgers.edu/~ssc127/papers/i0reflection.pdf#page=20)。

则在 $K_0$ 中，长度 $\omega$、字母表为 $W$、获胜集任意的博弈都有一方的获胜弱准策略。每一轮裁判应答所用的记忆可取自 $W$，整个策略有一个 $B$ 元素作为代码。进一步

$$
  \mu_W=\{A\in K_0:A\subseteq[W]^{\le\omega}
                        \text{ 且 }A\text{ 包含外部 club}\}
                    \quad\text{属于 }K_0.                         \tag{1}
$$

它是正规、细、可数完备的超滤子。与 [主稿 12](../main/12-determinacy-with-i0.md) 相同的 $D=K_0[k]$ 构造也保留这些结论。以下先证明所需的记忆界。

## 1. 在可数共尾的截段上限制记忆

令 $M$ 满足 ZF、DC、普遍弱准确定性以及 [07](07-descent.md) 的输入。写 $M_\eta=V_\eta^M$。在 $M$ 中设 $\gamma$ 为可数共尾的极限序数，且 07 的截段界在 $\gamma$ 下无界。任取

$$
                       A\subseteq (M_\gamma)^\omega,\qquad A\in M .
$$

**引理。** 在 $M$ 中，以 $A$ 为 I 的获胜集的博弈某方有获胜弱准策略，允许的「记忆与走子」关系可编码为 $M_\gamma$ 的子集。

选该方的一份获胜弱准策略 $\Sigma\in M$。不预设对其记忆集的秩界。取序列 $\langle\beta_n:n<\omega\rangle$ 在 $\gamma$ 内严格递增共尾，每个 $\beta_n$ 为截段界。取充分高的选取点 $\theta>\gamma$ 使 $A,\Sigma$ 及全部辅助资料都在 $M_\theta$。用 07 第 2 节的 Woodin 迭代

$$
                  Q=Q_\theta,\qquad G\subseteq Q\text{ 泛型},
                  \qquad U=(M[G])_\theta .
$$

这里 $Q$ 可数闭，$U$ 满足 ZFC，且

$$
              U_{\beta_n}=(M[G_{\beta_n}])_{\beta_n},
              \qquad Q_{\beta_n}\subseteq M_{\beta_n}.             \tag{2}
$$

迭代的初段用标准的完全投影 $p\mapsto p\upharpoonright\beta_n$。若 $r\le p\upharpoonright\beta_n$，则可把 $p$ 的该初段换成 $r$，接上其余原名，得到 $p$ 的一个加强。初段加强保留了尾部各坐标所需的强迫断言。支撑规则允许这个拼接，因在 $\beta_n$ 内用的是一个合法初段，在任何更高的直极限界处新加的初段仍有界。AC 时用平凡强迫，上述约定也适用。

在 $U$ 中给 $\Sigma$ 的裁判固定选择，得到该方普通获胜策略 $\sigma$。全强迫未增添地面元素的可数列，所以它在 $M[G]$ 里仍获胜。策略图写作局面与下一着所成的有序对，因 $\gamma$ 是极限，有

$$
                             \sigma\subseteq M_\gamma .
$$

取

$$
            Z_n=M_{\beta_n+1},\qquad
            \sigma_n=\sigma\cap Z_n .
$$

由于 $\beta_n+2<\beta_{n+1}$，由 (2) 知 $\sigma_n\in M[G_{\beta_{n+1}}]$。存在地面关系

$$
                 R_n\subseteq Z_n\times Q_{\beta_{n+1}}
$$

满足

$$
      \sigma_n=\{z\in Z_n:\exists p\in G_{\beta_{n+1}}\ ((z,p)\in R_n)\}.
                                                                    \tag{3}
$$

从该初段的任一名字取强迫 $z$ 属于该名字的全部条件即可。

要点是可把**整列** $R_n$ 取在 $M$。地面候选集

$$
              \bigl\langle \mathcal P^M(Z_n\times Q_{\beta_{n+1}})
                                      :n<\omega\bigr\rangle
$$

是 $M_\theta$ 中的一个集合，拿到 $U$ 中按 (3) 给每个 $n$ 选一项。将各 $G_{\beta_{n+1}}$ 显式作为参数即可检验 (3)。所选序列是 $M[G]$ 中的地面元素可数列，故由可数闭性和 DC 属于 $M$。于是取 $q\in G$ 强迫 (3) 右端对所有 $n$ 的并是一份指定方的普通获胜策略，记这份具体并名为 $\dot\sigma$。使用的是这一个名字及一次真值引理，无需假定对任意名字的统一选取原则。

## 2. 只让裁判加强有界初段

在 $M$ 中保存固定参数 $q,\langle R_n:n<\omega\rangle$。把初始记忆设为特殊空记号，代表 $q$。其它记忆为

$$
       (m,r),\qquad r\in Q_{\beta_m},\qquad
                      r\le q\upharpoonright\beta_m .
$$

每个这样的记忆属于 $M_\gamma$，代表全条件 $p(m,r)$，即将 $q$ 初段换成 $r$，尾部仍用 $q$ 原名。

在当前有限局面 $t$、当前记忆所代表的全条件 $p$ 下，向裁判索取任一新的记忆 $(m',r')$ 及落子 $y\in M_\gamma$，要求

$$
             p(m',r')\le p,\qquad
             p(m',r')\Vdash\dot\sigma(\check t)=\check y .
                                                                    \tag{4}
$$

有旧指标时要求 $m'$ 至少为旧指标。输出 $y$ 并保存新记忆。

为证请求非空，取 $p$ 以下的一个全条件 $u$ 及一个 $y$，使 $z=(t,y)$ 和某个 $n$、某个 $v\in Q_{\beta_{n+1}}$ 满足

$$
                    (z,v)\in R_n,\qquad
                    u\upharpoonright\beta_{n+1}\le v .
$$

这是由于 $p$ 强迫 $\dot\sigma$ 在 $t$ 有值且该值的图点来自 (3)。可在含 $p$ 的泛型中取见证 $v$，再在全滤子中取同时加强 $p$ 和已补平凡尾段的 $v$ 的条件。这里是地面集合中的存在问题，等价地也可直接用强迫关系。取 $m'\ge n+1$ 且不低于旧指标，置 $r'=u\upharpoonright\beta_{m'}$。所代表的新条件加强 $p$，因为 $p$ 在旧指标以后已经等于 $q$ 的尾部。同时它保留 $v$ 所给的 (3) 中的图点。又它加强 $q$，所以强迫这的确是唯一的下一着。这证明 (4) 可行。

任一遵守规则的完整对局给出全强迫的可数下降列。它的下界强迫该地面对局符合 $\dot\sigma$，因而该局获胜。在全过程中只要求下界存在于全 $Q$，不要求它仍由有界记忆表示。最后 (4) 给出的关系在 $M$ 中按分离形成，所有项仅含有限个 $M_\gamma$ 的元素，因此关系本身是 $M_\gamma$ 的子集。高参数只用于在 $M$ 中构造这个关系，读取策略时不需这些参数。引理得证。

## 3. 从小端的记忆界回到 $K_0$

在 [09](09-i0-low-ranks.md) 第 4 节，递归谓词 $P$ 可在 $V_{\lambda+1}$ 内无参数指定，每个分量都保 $P$。所以 [主稿 10](../main/10-canonical-transfer.md) 的低秩识别仍给出

$$
                V_\lambda^{K_0}=W,\qquad V_{\lambda+1}^{K_0}=B.
$$

任一外部可数列 $(w_n)$，$w_n\in W$，都有 $B$ 中的平码。对每个固定 $\xi<\lambda$，它在秩 $\xi$ 的截段只用秩有界的 $w_n$ 及其标记，属于 $W$，因 09 的可数闭性相对于 $V_\lambda$ 成立。对可数列 $(b_n)$，$b_n\in B$，同样把每个 $b_n$ 的元素逐个带标记即可。所以走子板为 $W$、记忆也在 $W$ 上的任一策略代码，其合法性与获胜性对 $K_0$ 和外部绝对。这些判据只需遍历 $B$ 中的可数列代码、全部有限记录及各下一步应答。也仍有 $K_0\models\mathrm{DC}$，证明同主稿 10。

若有 $A\subseteq W^\omega$ 属于 $K_0$ 而无这样的策略，照主稿 10 的定位在外部 $L(V_{\lambda+1})$ 的一个足够高 good 层中陈述失败。具体地，把 $A$ 按逐项标记换成 $B$ 的子集，记录其在 $L(B)$ 中的构造。坍缩时保留 $V_{\lambda+1}$ 的每个元素，因而固定这个子集。无策略是对 $B$ 中所有关系码的一次检验。可将 $P$ 的唯一递归、选取 $t_*$ 和确定 $W$ 所用满足关系作为记录一起给出。这些资料及所需的有界构造记录都由 $V_{\lambda+1}$ 满射覆盖，仍可把失败陈述放在 $\Theta$ 以下。

作 Cramer 逆极限反射，记小端高度为 $\gamma=\bar\lambda<\lambda$。由 09 第 4 节以及主稿 10 的小端论证

$$
            \bar W=W_\gamma,\qquad
            \bar B=\mathcal P^W(W_\gamma),\qquad
            W_\gamma\prec W,\qquad \operatorname{cf}(\gamma)=\omega .
$$

这里 $W_\xi=V_\xi^W$。初等性是 $(V_\gamma,\in,P\cap V_\gamma)\prec(V_\lambda,\in,P)$ 对第 $t_*$ 行的相对化。小端的构造记录在 $W$ 中可由相同传递基底和层数重建，故相应的 $\bar A\subseteq (W_\gamma)^\omega$ 属于 $W$。

现在在 $M=W$ 中使用第 1 节。$\gamma$ 的外部可数共尾列属于 $V_\lambda$，故属于 $W$。07 的截段界在 $\gamma$ 下无界，因为 $W_\gamma\prec W$ 且 $W$ 中有无界多个这样的界。这些界所要求的 $\Sigma_3$ 正确性在 $W_\gamma$ 与在 $W$ 间一致，extendible 的断言也一致。引理给出 $W$ 中的一份获胜关系码，它就是 $\bar B$ 的元素。小端所有 $W_\gamma$ 上可数的对局和记忆记录均已在 $W$ 中，可使用同一个码检验。所以这与反射下来的失败冲突。

若把 $K_0$ 换为主稿 10 的带外部 club 谓词模型 $K$，同样证明适用。小端对 $\bar W$ 的外部 club 谓词在 $W$ 中有相同解释，由 09 第 3 节保证。这里没有要求小端对 $\bar B$ 的 club 谓词进入那次构造。

## 4. 测度和保留

对 $A\subseteq[W]^{\le\omega}$，考虑双方轮流报 $W$ 中一元，I 以值域属于 $A$ 为胜的游戏。在 $K_0$ 中用上面的结论获得一方的弱准策略。在外层固定裁判即得普通策略，因实际可数记录都绝对，所以仍获胜。对任一非空可数且对策略封闭的子板，都可使对手枚举它，得整局值域恰为该子板。这样的子板包含一个外部 club。因此

$$
  A\text{ 含外部 club}\quad\Longleftrightarrow\quad
     \text{I 在该值域游戏上有一个 $B$ 编码的获胜弱准策略}.
$$

右端可在 $K_0$ 内检验，分离即得 (1)。超滤性、细性、可数完备及对角正规性由外部 club 和二分直接传递。

主稿 12 的模型 $D=K_0[k]$ 满足 $\mathcal P^D(B)=\mathcal P^{K_0}(B)$。任一 $D$ 中 $W$ 上的获胜集及 $[W]^{\le\omega}$ 的子集都可按前述方式编码为 $B$ 的子集，故与 $K_0$ 相同。原有策略和测度于是都可用，在 $D$ 中的对角族仍可用外部 club 法则检验。故在所列输入下，得到同一个 $D$ 满足

$$
 \mathrm{ZF}+\mathrm{DC}+\mathrm{AD}_{\mathbb R}
 +\mathrm{I0}(\lambda)+
 \exists k:V_{\lambda+2}\longrightarrow V_{\lambda+2}
             \text{ 初等，临界点小于 }\lambda
$$

以及 $V_\lambda$ 板的弱准确定性和 $[V_\lambda]^{\le\omega}$ 上的正规细可数完备超滤子。

对 $W$ 可满射到的任何非空板 $Y$，也可逐字拉回获胜集，将对手的每一着用裁判索取原像，每次己方落子再映回。于是这些板同样有弱准确定性。相应的测度可用直接像推前，见 [limit-models/02](../limit-models/02-small-boards.md) 第 1 节。

**尚未覆盖。** 全部 $B$ 板上的游戏仍不在这个证明范围内。$\sigma\subseteq M_\gamma$ 是第 1 节逐段分解的关键。若改成 $\sigma\subseteq\mathcal P^M(M_\gamma)$，一个图点本身可能已经不能装进任何小于 $\gamma$ 的有界片段。也没有证明第一个手稿模型 $N^{V_\lambda}$ 自身满足第 1 节的全部假设。
