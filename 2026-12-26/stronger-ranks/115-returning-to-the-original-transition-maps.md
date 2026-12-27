# 115　在每个首跳区间内得到可返回原作用的测度序列

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

假设 $\mathsf{Span}(d,L,H)$，写 $S$ 为首跳集，$D=U_h$ 为共同测度。目标是使 [112](112-higher-extensions-force-higher-measure-ranks.md) 的最小化仍能接回原始的 [08](08-direct-limit.md) 过渡。后文将据此在许多不同的传递模型上同时使用一张图。

## 一　换一个起点

对 $h\in H$，记 $A=h(d)$，$D_A=h(D)$。下标相同但图不同时暂保留 $h$ 为隐含参数，不预设这些 $D_A$ 唯一。取

$$
            H^h=\{h\cdot k:k\in H,\ k(d)>A\}.
$$

它在 $V_L$ 上具有临界点 $A$，首跳集是 $S\setminus(A+1)$，共同测度为 $D_A$，且满足 07 两式。第一式对有界输入和足够长的有界图段作 $h$ 像即得，第二式用应用的左分配律。又有 $P(A,D_A)$，由 $h$ 搬运 $P(d,D)$。故

$$
                        \mathsf{Span}(A,L,H^h)
$$

也成立。特别是需要任意先给的序数长度 $\tau<L$ 时，可先把起点换到大于 $\tau$ 的一处。

在原族中对 $h<k$ 写 $T=k(d)$，

$$
       P^0=E_{hk}=(h\cdot k)\restriction V_{A+1}:V_{A+1}\prec V_{T+1}.
$$

$E_{hk}$ 在 $A$ 处导出 $D_A$。当有 $h<k<l$ 时，08 的三角式为

$$
                         E_{kl}E_{hk}=E_{hl}.                          \tag{1}
$$

## 二　在区间 $(A,T)$ 内最小化

由 [111 第四节](111-height-spectra-and-a-unique-critical-limit.md)，先在 $H^h$ 中取首跳 $T$，有跨越的外图 $p^0$ 见证

$$
                         \mathsf Z_{\rm cof}(A,T,p^0),
               \qquad p^0\restriction V_{A+1}=P^0 .
$$

现在取 $A<b\le T$ 使有 $p$ 满足 $\mathsf Z_K(A,b,p)$，并加两项条件：

$$
 \begin{gathered}
        P=p\restriction V_{A+1},\qquad
        P(X)=P^0(X)\cap V_b\quad(X\subseteq V_A),\\
        \exists R:V_{b+1}\prec V_{T+1},\quad
              R\circ P=P^0.
 \end{gathered}                                                       \tag{2}
$$

$b=T$ 时用恒等的 $R$，其余情形要求 $\operatorname{crit}(R)=b,\ R(b)=T$。初始处 $p^0$ 已合格，且数据可取在 $V_L$ 内。所有参选的 $p$ 也只在 $V_L$ 内取。

取满足 (2) 的**最小** $b$。这足以重作 112 的每一步。事实上若 $v$ 在 $(b,A,P)$ 处给出 111 的任一候选，写 $\gamma=v(A)$，则

$$
        P_v=v\restriction V_{A+1}=P^0(\cdot)\cap V_\gamma,\qquad
        E=v(P):V_{\gamma+1}\prec V_{b+1},\qquad E P_v=P .
$$

最后一式来自 $v(P(X))=P(X)$。因此一旦低端的
$v\restriction V_{\gamma+\nu+1}$ 见证 $\mathsf Z_K$，就连同 $R E$ 见证更小的 (2)。这里 $R E$ 的临界点是 $\gamma$，把 $\gamma$ 送到 $T$。这正好排除了 112 证明所需的所有低端成功情形。

## 三　可共用的真实秩

于是对 $p(D_A)$ 大集的 $\gamma\in(A,b)$，令

$$
  W_\gamma=
  \{\rho_\gamma(v(D_A)):v\text{ 在某个允许高度见证 111 式 (1)}\}.
$$

由 112，$W_\gamma$ 在 $K_\gamma$ 共尾，序型为 $K_\gamma$，且 $K_\gamma$ 外部的共尾性为 $\omega$。所以有一条取值于 $W_\gamma$ 的可数共尾列。对一条既有共尾列的每项取 $W_\gamma$ 中严格超过它的最小成员即可，不用分别选取见证图。

取这样的 $\gamma$ 及一张 $v$，则 $M=v(D_A)$ 满足 $P(\gamma,M)$，并有

$$
           J=R E:V_{\gamma+1}\prec V_{T+1},\qquad
                       U_J=M,\quad J(\gamma)=T.                        \tag{3}
$$

长于这一层的真图在 112 第二节也已给出，目标为 $b$，足以在 $\gamma$ 处使用 [114](114-regularity-with-additional-fixed-sequences.md)。式 (3) 则为了把低图延长到原来的首跳 $T$。

## 四　一张较早的图怎样固定这里的所有秩

记 $P_l$ 为 08 中来自 $l$ 的直极限映射，等价地在第一层上

$$
               P_l(Y)=\bigcup_{m>l} E_{lm}(Y).
$$

这也是 [107](107-fixed-predicates-with-internal-responses.md) 应用于 $H^l$ 的共同不动谓词对应。设 $l<h<k$，且 $Q=P_l(t)$，其中 $t$ 是 $V_{l(d)}$ 上的一张初等自图。按 08 和 107，$Q$ 是 $V_L$ 上的初等自图，且

$$
          Q\restriction V_A=E_{lh}(t)=u,\qquad
          Q\restriction V_T=E_{lk}(t)=P^0(u).
$$

记号 $P^0(u)$ 的 $u$ 指编码为谓词的整张图。因 (2)，有

$$
                         Q\restriction V_b=P(u).                       \tag{4}
$$

右侧是 $V_b$ 上的自图，故把左侧图截到 $V_b$ 时不会漏掉任何输入的输出。

若 $Q(D_A)=D_A$，则每一张 $v$ 都固定 (4) 右侧的整张图，于是与它交换，故

$$
                  Q(v(D_A))=v(D_A),\qquad Q(\gamma)=\gamma.
$$

第二式使用 $Q(A)=A$，这也可由固定 $D_A$ 推出。因此 $Q$ 逐点固定整个 $W_\gamma$，不要求固定这个集合本身。若最早的图直接为原始的共同不动谓词 $Q=\bigcup_{l\in H}l(t)$，$t:V_d\prec V_d$，则用 $E_{hk}(h(t))=k(t)$ 代替 (1)，同样的计算仍然成立。

## 五　首跳相同时的处理

定义

$$
             \lambda_A=\min\{\rho_A(h(D)):h\in H,\ h(d)=A\}.
$$

约定本区间的左端 $h$ 只在这个最小秩上取。若一张 $Q$ 固定 $A,\lambda_A$，它就固定所有这些 $h(D)$，由旧稿 63 的移动引理。因此可以对一切合格的 $h,k$、第二节的最小目标见证和第三节的 $\gamma$ 取全部可能性，然后只选**最小可行的 $\gamma$**。记 $\mathcal A(A,T)$ 为在这个 $\gamma$ 处第三节的所有可行可数共尾列。该族非空，且只要第四节的 $Q$ 固定 $A,\lambda_A$，它就逐项固定每一条这样的列。对当下单个区间临时取一组见证仍给出 (3)。

要注意，一般只知 $E_{hk}$ 在第一层上的三角式，不能在高一层写成 $E_{hk}(h(D))=k(D)$。在更大的定义域里实际有 $(h\cdot k)(h(D))=h(k(D))$。下篇专门处理怎样同时固定多个 $\lambda_A$。
