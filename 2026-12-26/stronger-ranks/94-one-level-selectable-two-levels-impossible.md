# 94　入射图可选第一层截段，不可选第二层截段

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

设 [86](86-cover-by-maps-with-the-same-image-measure.md) 的 $\mathsf{Cover}(L,U)$。给定 $A\in U$，在每个 $a\in A$ 预先给出一个非空集合 $\mathcal F_a$，成员为临界点 $a$、把 $a$ 送到 $L$ 的初等图 $v:V_{a+\theta}\prec V_{L+\theta}$。可取某个已指定的入射子族，以下甚至不要求 $\mathcal F_a$ 的每张图都满足 $v(U_v)=U$。

对 $i=1,2$，记

$$
           J_i^v(X)=v(X)\cap V_{a+i}
                              \qquad(X\subseteq V_a).
$$

则在 $U$ 大集上**可以**每个高度选出一张实际出现的 $J_1^v$，而在任何 $U$ 大集上都**不能**每个高度选出一张实际出现的 $J_2^v$。二者的输入完全相同，只相差截段高度的一层。

## 一　第一层与测度等价

对 $x\subseteq V_a$ 和 $X\subseteq V_a$，有

$$
       x\in J_1^v(X)
            \iff\{\alpha<a:x\cap V_\alpha\in X\}\in U_v,
                                                               \tag{1}
$$

因为 $v(x)\cap V_a=x$。反向，$U_v$ 由检验 $a\in J_1^v(Y)$ 对 $Y\subseteq a$ 读出。因此选取第一层表等价于选取实际出现的 $U_v$。

这里可用 [19 第三节](19-separating-the-support-from-the-outer-map.md) 的关系表性质 $Q(L,U)$。任取 86 一张入射图 $t$。其源端满足 $Q(\operatorname{crit}(t),U_t)$，由该图自己的种子检验。因 $t(U_t)=U$，这个低秩性质可送到上端。

在 $U$ 几乎所有 $a$，有一张 $V_L$ 的低临界点初等自图固定 $a$。可取 $P(L,U)$ 中任意一次响应的一张图，保留其固定点集并去掉临界点以下的部分。因此对这些 $a$，每张候选测度都可由其 [旧稿 63](../../2026-12-25/main/63-countable-test.zh-CN.md) 的比较秩 $\rho_a$ 和一个 $a$ 的子集在同秩层内隔离。所用的 [旧稿 24 第二节](../../2026-12-25/obstructions/24-first-gap.zh-CN.md) 薄层论证只需任一实际外图 $v$，以及上述自图在 $L$ 以下一个足够高的固定秩段上的限制。按 $a$ 取远高于 $\Theta(V_{a+2})$ 的可定义极限高度即可。型的分组、同层隔离所用小收集都只涉及 $a,L$ 以上有限余量。

逐 $a$ 取这些候选测度的最小秩，再取在该层隔离某张候选的全部子集作为关系表的第 $a$ 项。由 $Q(L,U)$ 给出同一个 $Z\subseteq V_L$，使 $Z\cap V_a$ 在几乎处处是所需隔离集。此时相应测度已唯一确定。按 (1) 得到第一层所需的选取。这个论证没有选择一整列外图。

## 二　第二层读出完整的可数检验

对 $v\in\mathcal F_a$ 记

$$
  D^v_\eta=\{Y\subseteq a:\eta\in v(Y)\},\qquad
  s_0^v=a,\quad B^v_j=D^v_{s_j^v},\quad s_{j+1}^v=\rho_a(B^v_j).
$$

对 $Y\subseteq a$，作

$$
     Y^\#=\{B\in V_a:\ \alpha=\bigcup B\text{ 是封闭高度},
           \ B\in\mathcal W_\alpha,\ \rho_\alpha(B)\in Y\}.
$$

此处 $\alpha$ 为局部定义的变量，$\mathcal W_\alpha,\rho_\alpha$ 按旧稿 63 在高度 $\alpha$ 处重新计算，即其中的函数值上界也取 $\alpha$。这个定义可在 $V_a$ 中使用谓词 $Y$。于是对任意 $B\in\mathcal W_a$，

$$
        \boxed{\qquad
             Y\in D^v_{\rho_a(B)}
                      \iff B\in J_2^v(Y^\#).
               \qquad}                                         \tag{2}
$$

确实，$\bigcup B=a$，$B\subseteq\mathcal P(a)$ 故 $B\in V_{a+2}$，而 $v(Y^\#)$ 在 $V_L$ 上按同一公式和 $v(Y)$ 计算。因 $L$ 封闭，比较秩无误。各个 $D^v_\eta$ 的函数商由在 $\eta$ 处求值保序嵌入 $L$，所以均属于 $\mathcal W_a$。

由 $J_2^v$ 先读出 $B_0^v=U_v$，再按 (2) 递归得到整列 $B_j^v$。若在 $U$ 大集上选择了这种第二层表，便在这些 $a$ 上得到一列可数检验。把各处所选的检验列编码为一个 $V_L$ 上的函数图谓词。在 $P(L,U)$ 中对它取一张响应图 $z$。在所选大集内取 $a>\operatorname{crit}(z)$ 且 $z(a)=a$。因 $z$ 保持该谓词，它固定第 $a$ 项及其中每张超滤，违反旧稿 63 第五节。

因此在第一节选取一张实际的测度后，若再把 $\mathcal F_a$ 限于实现它的那些图，第二层的不可能性仍然成立。不能把它归因于同一处有多张不同的临界点测度。
