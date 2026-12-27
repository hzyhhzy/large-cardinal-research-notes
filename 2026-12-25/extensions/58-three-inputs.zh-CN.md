# 58　三次低处输入足以传递整个 $B^+$

> [分组索引与勘误](README.md) · [研究总览](../README.zh-CN.md)

在[主线第 62 篇](../main/62-predicate-extension.zh-CN.md)中，先给外层谓词 $Q$，再取一个统一高度 $\lambda$，然后对 $V_\lambda$ 上每个新谓词 $P$ 各自向上延长、选择一份作用表。这里说明如何用[第 52 篇](52-two-images.zh-CN.md)的双图对应把这整条新要求传到低处。第二张图固定首像的版本仍受两次返回的反证。

## 58.1　复杂度和模型下界

第 62 篇的 $B^+(L)$ 对应下列类量词：

$$
\forall Q\quad \exists \lambda\quad\forall P\quad\exists T\quad\forall C\qquad\psi.
$$

$\lambda$ 是单元素类编码的序数，$P$ 只在它表示 $V_\lambda$ 的子集时产生实际测试。$T$ 包括 $P$ 在高处的延长、整张有界作用记录、涉及的真值表。最后的 $C$ 检查平稳性。关于 $V_L$ 的大宇宙测试由 $T$ 中的满足关系验证，关于 $V_\lambda$ 中任意输入的测试只需集合变量。所有编码的细节如[第 56 篇第一节](56-dictionary-separation.zh-CN.md)。因此 $B^+$ 至多需要 $\Pi^1_5$。

于是已有

$$
B^+(L)+K_3(a,L,\varnothing)
\ \Longrightarrow\
 B^+(a)\ \land\
 V_a\models\mathrm{ZF}+\text{“满足 }B^+\text{ 的高度无界”}.
$$

第 52 篇给出 $\Pi^1_6$ 下传，空用最后一个存在量词即可。

## 58.2　只对实际问到的参数求解

更具体的耦合条件如下。取固定的 $a<L$。末局仍要满足第 52 篇的两图等式和第二像平稳。把挑战中的颜色、表和输入一并写进规则，而不要求高处先有一个对所有输入都有效的 $B^+(L)$。

1. 任给 $Q\subseteq V_a$，寻找高处 $\bar Q\subseteq V_L$、一个高度 $\lambda<L$ 和低处 $\mu<a$。它们分别作为 $A_1,B_1,D_1=\{\lambda\},Y_1=\{\mu\}$。末局必须保留 $g(\mu)=h(\lambda)$，只保留 $b>\lambda$ 的尾段。
2. 任给 $P\subseteq V_\mu$，找一个 $R\subseteq V_L$ 作为第二个上行答复。要求高处能对**这一次**输入 $(\bar Q,\lambda,R\cap V_\lambda)$ 给出第 62 篇要求的谓词延长、表和完整检验记录。把这一份记录作为 $D_2$，同时选好低处记录 $Y_2$。
3. 最后任给 $C\subseteq a$，找高处 $C'\subseteq L$，以 $A_3=C,B_3=C'$ 作末次上行。外加的 $x\in V_L$ 可在整份高处表选定之后与 $C$ 一起提交。这里只取 $p=\varnothing$，第一张图仍要满足 $(x,p,Q)\in g[V_a]$。

这样，$\mu$ 在 $P$ 之前确定；$Y_2$ 在检验平稳性的 $C$ 之前确定。末局还会强制 $R\subseteq V_\lambda$，因为 $g(P)\subseteq V_{g(\mu)}$ 和 $g(P)=h(R\cap V_b)$，拉回即有 $R\cap V_b\subseteq V_\lambda$，而合格 $b$ 无界。

由同样的真值比较，$Y_2$ 为低处 $(Q,\mu,P)$ 的合格记录，且 $C$ 任意。因此这个耦合条件本身也给出上节右边的全部结论。这里的 $V_a\prec V_L$ 是把任意参数与存在见证打包成 $x$，利用最后一张 $g$ 的捕获获得。

## 58.3　和直接从一部字典出发的区别

低处谓词 $Q$ 和后来的 $P$ 对应的高谓词可以随请求改变，因而[第 56 篇第三节](56-dictionary-separation.zh-CN.md)并不排除这种规则。该节却严格说明，只要把 $x$ 放在高处表给定之后，便能迫使 $g$ 不在给定表的有限复合中。若另要求 $g$ 保持那份表，则[第 57 篇](57-application-separation.zh-CN.md)连任意有限次应用和复合也一并排除。

第 62 篇原有的第一行虽能产生任意高的第二像，却未给出这样的任意 $x$ 覆盖。这里也未证明这条新规则在任何现有强公理之下可实现。
