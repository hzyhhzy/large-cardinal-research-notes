# 96　外移时延伸整个谓词，而不是只延伸一个真值

> [分组索引与勘误](README.md) · [研究总览](../README.zh-CN.md)

沿用[第 95 篇](95-class-clubs.zh-CN.md)的两类背景，不要求选择公理。以下是比单纯给出许多正确高度更强的候选。给一个低处谓词后，高处使用的谓词由这一次的图产生，不能事后另给任意高处谓词要求它保持。

## 96.1　一份支持会带出什么谓词

设 $P\subseteq V_\lambda$，$G$ 是它和 $C$ 的一份可重复限制，$\delta=\sup G[\lambda]$。令

$$
P_G=\bigcup_{\xi<\lambda}G(P\cap V_\xi)\ \subseteq V_\delta.
$$

则

$$
\begin{aligned}
G&:(V_\lambda,\in,P)\longrightarrow(V_\delta,\in,P_G)\quad\text{初等},\\
(V_\lambda,\in,P)&\prec(V_\delta,\in,P_G).
\end{aligned}
$$

取一次延伸 $e$，记 $H=e(\lambda)$。$P_G=e(P)\cap V_\delta$，因为相应截段在 $\delta$ 内共尾。把 [90.1](90-fixed-bounds.zh-CN.md) 的有限公式表论证用于带 $P$ 的语言，得 $(V_\delta,\in,P_G)\prec(V_H,\in,e(P))$，从而第一式成立。带谓词的反射仍可用，因为 $\lambda$ 封闭。

再用所有内图都保留 $P$，把 [93.1](93-truth-heights.zh-CN.md) 的论证用于这个语言。于是 $(V_\kappa,\in,P\cap V_\kappa)\prec(V_\lambda,\in,P)$。沿 $G$ 搬运，使用 $G(\kappa)=\lambda$ 和 $G(P\cap V_\kappa)=P$，就有第二式。

## 96.2　候选 $L$

对每个 $P,C$ 及每个闭无界序数类 $D$，要求有一个无界类 $B\subseteq D$ 和一个类 $P^*$，使

* 每个 $\delta\in B$ 都由某份可重复限制 $G$ 实现，且 $P_G=P^*\cap V_\delta$；
* 若 $\delta<\varepsilon$ 都属于 $B$，则

  $$
  (V_\delta,\in,P^*\cap V_\delta)\prec
  (V_\varepsilon,\in,P^*\cap V_\varepsilon).
  $$

不同高度上的图不必形成链，只有它们产生的谓词彼此兼容。强求不同的 $G$ 直接一致会连 $\delta$ 也一起钉死。这里也不要求跨输入选择任何一族图。记整条条件为 $L(\lambda)$，包括 $\lambda$ 封闭。

## 96.3　从集合自图到真正的全宇宙自嵌入

由 96.1 和取并，每个 $P$ 都有一个真正的类延伸 $P^*$，满足

$$
(V_\lambda,\in,P)\prec(V,\in,P^*).
$$

这条初等性按逐公式理解，也有由 $B$ 给出的真值类。

特别地，任一初等自图 $j:V_\lambda\to V_\lambda$ 都有一个类初等嵌入

$$
J:V\longrightarrow V,\qquad J\restriction V_\lambda=j.
$$

只须把其图作为 $P$。函数性、全域性和每个公式的保持条件都传给 $P^*$。也可以把一个自图、它保持的任意低处谓词和有关等式一起编码。由此产生的全宇宙自图保持**同时产生**的谓词。

由于 $\lambda$ 已经 totally Reinhardt，可在 $\lambda$ 中平稳多个临界点处获得这种全宇宙自嵌入。仅从单独延伸每一张低图，还不能断言同一临界点的像在整个序数类中无界。低图的像都小于 $\lambda$。

## 96.4　多一个谓词使模型下界也往上一级

对任意 $A\subseteq V_\lambda$，取 $P$ 同时编码 $A$ 和 $(V_\lambda,\in,A)$ 的整张一阶真值表。给定低处闭无界 $C$，按 96.2 取 $P^*,B$，挑其中一份 $G$ 和 $\delta$，$\kappa=\operatorname{crit}(G)\in C$。则

$$
\boxed{\quad
(V_\lambda,\operatorname{Def}(V_\lambda,P))
\models\mathsf{GB}^{-}_{\rm AC}+J^+(\kappa).
\quad}
$$

首先忘去谓词立即给出 $J^+(\lambda)$。其次在 $(V,\in,P^*)$ 中，每个用 $P^*$ 及集合参数定义的闭无界类，都是背景中的真正的类，故满足 $J(\lambda)$ 规定的相交条件。按 95.3 的做法，把带谓词的每个定义公式分别作为一个闭无界挑战。由 $B$ 的真值类同时传到 $(V_\delta,\in,P_G)$，再沿 $G$ 拉回，得所有用 $P$ 和集合参数定义的闭无界类都满足所需条件。这正是所写模型的 $J(\kappa)$。最后，这个模型已经有宇宙的一阶真值类，由 $P$ 解码后忘去 $A$ 即得。于是由 95.2 有 $J^+(\kappa)$。

这里 $A$ 任意，且所有这些模型的集合部分相同。变动的是类部分和临界点。不能因此说同一 $\kappa$ 对所有外部闭无界集都有效。

## 96.5　现有禁区

不能在定义中把 $P^*$ 改成任意预先指定的类。即使它与 $P$ 在 $V_\lambda$ 上相同，也可能在 $\lambda$ 处新增第一个有标记的点，破坏 96.1 的包含初等性。同样，不能要求不同低图的延伸统一使用一张给图的表，更不能让高处自图保留第 92 篇中的任意预定闭无界集。本篇尚未证明 $L$ 相容。
