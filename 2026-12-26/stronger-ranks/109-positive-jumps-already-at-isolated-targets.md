# 109　孤立跳点已经给出大集，同时保持整张第一幂集图的自图

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

[06](06-factorization.md) 考察了一批自图是否可同时引出大集。[15](15-supported-sets-and-the-measure.md) 给出了原首跳集的自聚点处的计算。这里的第一步只用严格有序的两张图，所以即使是**第一个**首跳也能作出同样的大集。接着把这一步独立成一个原则。

## 一　记号和一次大集检验

沿用 [103](103-two-jumps-and-a-square-of-actual-embeddings.md) 的 $\xi=\omega\cdot2+1$、$\nu=\omega\cdot3$。取封闭高度 $a<b$。对 $P:V_{a+1}\to V_{b+1}$ 令

$$
 \begin{split}
 T_0(b,a,P)=\{\gamma<b:\ &\exists v:V_b\prec V_b,\quad
             \operatorname{crit}(v)=a,\quad v(a)=\gamma,\\
             &(\forall X\subseteq V_a)\quad v^+(P(X))=P(X)\}.
 \end{split}
$$

其中 $v^+(Y)=\bigcup_{\eta<b}v(Y\cap V_\eta)$。把 $P$ 作为一个谓词时，总用

$$
                  C_P=\{\langle X,y\rangle:y\in P(X)\}
                             \ \subseteq V_b
$$

表示，空截面也由要求的定义域解码。对 $n\ge1$，可将 $T_0$ 的自图改成 $V_{b+n}$ 上固定 $b$ 的初等自图，保持的 $P(X)$ 成为集合参数。暂记这些更小的集合为 $S_n(b,a,P)$。

设 $h,k$ 是同一封闭高度 $L$ 上共临界点 $a$ 的两张初等自图，

$$
     b=h(a)<k(a)=c,\qquad
     h(k(X))=k(X)\quad(X\subseteq V_a).
$$

这给 $h(X)=k(X)\cap V_b$，故 $D=U_h=U_k$。令 $P_h=h\restriction V_{a+1}$，同样定义 $P_k$。则

$$
       T_0(b,a,P_h)\in h(D),\qquad
                   \bigcap_{n\ge1} S_n(b,a,P_h)\in h(D).                 \tag{1}
$$

事实上 $e=h\cdot k$ 的临界点为 $b$，将 $b$ 送到 $c$，$U_e=h(D)$。因为 $e$ 固定 $V_{a+1}$ 中各项，

$$
              e(P_h)(X)=e(h(X))=h(k(X))=k(X),
$$

故 $e(P_h)=P_k$。在 $c$ 处 $h$ 固定 $c$ 及所有 $P_k(X)$，其相应截段给出 $b\in T_0(c,a,P_k)$ 和每个 $b\in S_n(c,a,P_k)$。沿 $e$ 的种子 $b$ 即得 (1)。

若要把 $n$ 改成一般的 $\tau<b$，还需核对自图所到的高度。此时 $e(\tau)=\tau$，$h$ 未必固定 $c+\tau$。对后一个问题可先选 $\eta$ 为一处高于 $c+\tau$ 的 $h$ 固定点，若有这样的点，便可用 $h\restriction V_\eta$ 见证“在某个至少 $c+\tau$ 的高度上”这一较弱版本。两张图本身已足以对所有被 $h$ 固定的 $\tau<b$ 作原算式，特别包括 $\omega\cdot m+n$。在首跳无界、满足 07 第一式的族中，更晚首跳总可提供较弱版本所需的 $\eta$。

## 二　单张跨过自己首跳的图

记 $\mathsf W_0(a,b,p)$ 表示下列要求。各高度封闭，

$$
 \begin{gathered}
       p:V_{b+\nu+1}\prec V_{\Delta+\nu+1},\qquad
       \operatorname{crit}(p)=a,\quad p(a)=b,\quad p(b)=\Delta,\\
       P=p\restriction V_{a+1},\qquad D=U_p,\qquad P(a,D),
                      \qquad T_0(b,a,P)\in p(D).
 \end{gathered}                                                        \tag{2}
$$

这里 $P(a,D)$ 仍表示 19 的支撑条件，单独的字母 $P$ 是第一幂集上的图。$p$ 的定义域越过它在 $a$ 处的首跳。无需另给在 $b$ 处互相相容的一族自图，也未要求各张 $v$ 的固定点集在 $p(D)$ 大。

由 [107](107-fixed-predicates-with-internal-responses.md) 的 $\mathsf{Span}$，每个首跳 $b=h(a)$ 处均有

$$
                    V_L\models\mathsf W_0(a,b,h\restriction V_{b+\nu+1}).
$$

这是 (1) 和 107 第三节的直接应用。下一篇还会证明，所有有限阶的额外真值要求可同时成立。

## 三　推出同一来源上的大量方块

反过来，若有 (2)，取 $\gamma\in T_0(b,a,P)$，以 $v$ 见证。则

$$
             r=v\restriction V_{a+\xi},\qquad
             p'=p\restriction V_{\gamma+\nu+1}
$$

见证 $\mathsf{Fork}^+(a,\gamma,r,p')$。确实，$\gamma$ 由 $v$ 的临界点性质和初等性封闭，且 $p(\gamma)>b$。因 $v^+(P(X))=P(X)$ 而 $P(X)\cap V_a=X$，有

$$
       v(X)=P(X)\cap V_\gamma,\qquad
       \gamma\in P(Y)\iff a\in P(Y)\quad(Y\subseteq a).
$$

后一式用 $v(a)=\gamma$ 和谓词保持。这两条正是方块所需的额外等式。于是

$$
     \{\gamma<b: V_\Delta\models
                   \exists r,p'\ \mathsf{Fork}^+(a,\gamma,r,p')\}\in p(D).
$$

每个 $p'$ 的目标 $p(\gamma)+\nu+1<\Delta$，所以确在这座传递模型内。

此外 $p:V_b\prec V_\Delta$ 指其限制给出的嵌入，且 $V_a\prec V_b$ 按实际包含成立。对任意 $\beta<a$，从 $V_\Delta$ 中存在来源高度大于 $\beta$ 的方块，沿第一张图和第二个初等包含依次反射，得到 $V_a$ 中有无界多个这样的来源高度。这里无需把 $V_b\prec V_\Delta$ 当成实际包含。故

$$
                \mathsf{Span}\Longrightarrow
                     \mathsf W_0\Longrightarrow \mathsf{Fork}^+
$$

均给出传递集合模型。该链尚未给出任何一项原则的独立相容性证明。
