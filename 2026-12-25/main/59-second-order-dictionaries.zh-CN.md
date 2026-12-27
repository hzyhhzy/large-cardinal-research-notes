# 59　把全部二阶反射一起搬走

> [历史记录](README.md) · [最新结论及适用范围](../README.zh-CN.md)。文中关于哪些问题仍未解决的说明只反映写作当时的进度。

本篇继承[第 58 篇](58-cuts.zh-CN.md)的插空方法，但把「每轮还剩平稳多」提升到一个更完整的组合条件。得到的高处表也保留这个条件。低处方案没有一行命中另一行端点的要求。

## 一　只用一句判据

对封闭高度 $\lambda$ 及由较小封闭高度组成的 $D\subseteq\lambda$，写 $E(\lambda,D)$ 表示：

> 给 $V_\lambda$ 增添任意一个子集作为谓词。任意一个在这里为真的二阶句子，都在某个 $\alpha\in D$ 处为真，谓词截到 $V_\alpha$。

二阶量词取遍相应秩段的所有真实子集，语法是普通有限公式。多个谓词可用不同的有限标签合并。这里明确允许一阶与二阶量词交错。没有必要在无选择环境中把交错的句子化成前束二阶量词形式。[另一种有限层约定](../extensions/33-second-order-reflection.zh-CN.md)只使用类量词在前的公式，下文采用一个更直接的有限层约定。

低处仍取[第 56 篇](56-many-dictionaries.zh-CN.md)前两条的作用表。新增的唯一要求是

$$
\exists\lambda\in D_0\quad\forall\xi<\lambda\quad
E(\lambda,D_\xi\cap\lambda),
\qquad D_\xi=\{i:r^\xi_i=i\}.
$$

取这样的最小 $\lambda$。高处的 $Z_{\rm all}(h)$ 指 $Z_{\operatorname{Inc}}(h)$，再要求在目标 $H=e(h)$ 对每行的新不动下标集都满足 $E$。

**定理。** 一份上述低处表给出

$$
V_L\models Z_{\rm all}(r^0_0),\qquad
V_{r^0_0}\models\exists h\,Z_{\rm all}(h).
$$

## 二　切成两半仍可通过每次测试

固定所有带一个附加谓词的二阶句子的有效枚举 $\varphi_0,\varphi_1,\ldots$。记 $B_n(\lambda,D)$ 为只测试前 $n$ 句，但仍对每个附加谓词测试。$E$ 就是全部 $B_n$。

对每个固定的 $n$，有一个具体二阶句子 $\Psi_n(D)$ 在 $V_\lambda$ 上表达 $B_n(\lambda,D)$。取以下有限合取：

$$
\bigwedge_{i<n}\ \forall X\
\bigl(\varphi_i(X)\ \to\ \exists\alpha\in D\
    (V_\alpha,\in,X\cap V_\alpha)\models\varphi_i\bigr).
$$

严格较低的截段有真实的幂集可用，末项可在 $V_\lambda$ 内写成一阶判断。没有在 $V_\lambda$ 里使用它自身的二阶真值谓词。

令

$$
R_n=\{\alpha\in D:B_n(\alpha,D\cap\alpha)\}.
$$

$R_n$ 递减。按句子的实际编码递归取严格递增的自然数 $m_k$，令 $m_0=0$，使 $m_{k+1}$ 大到包含将 $\Psi_{m_k}(D)$ 与前 $m_k$ 个句子中的任意一个合取、并打包谓词所得的所有句子。必要时把恒真句也列入。令

$$
T_k=R_{m_k}\setminus R_{m_{k+1}}.
$$

则 $B_{m_k}(\lambda,T_k)$ 成立。确实，对任一要测试的 $\varphi_i(X)$，由 $E(\lambda,D)$，有 $\alpha\in D$ 同时反射 $\Psi_{m_k}$ 和 $\varphi_i$。取最小这样的 $\alpha$。若它仍属于 $R_{m_{k+1}}$，则在 $\alpha$ 内又能反射同一合取到更低的 $D$ 成员，矛盾。

故

$$
T=\bigcup_{k\ {\rm even}}T_k,\qquad D\setminus T
$$

各自满足 $E$。同样用有限合取可知满足 $E$ 的集合与任意闭无界集的交仍满足 $E$，只需额外反射该闭无界集的无界性。所有这些操作都由 $D,\lambda$ 规范确定。

## 三　保住最小高度

在第 $\xi$ 行，$0<\xi<\lambda$，把第二节用于 $D=D_\xi\cap\lambda$。用 $T$ 作[插空规则](58-cuts.zh-CN.md)中的保留下标。对于任意 $s<\lambda$，把所得 $F_f$ 在 $[s,\lambda)$ 上使用，其余恒等，设对应作用为 $u$。下列集合仍满足 $E$ 且逐点被 $u$ 固定：

$$
R=(D\setminus T)\cap C_f\setminus(s+1).
$$

因为其中的 $\alpha$ 是不动下标、$s+\alpha=\alpha$，且 $F_f$ 在漏掉的闭包点上取连续值。

令 $\mathcal D=(D_\eta\cap\lambda:\eta<\lambda)$。假设 $u(\lambda)>\lambda$。因 $u$ 保持第零行，$\lambda\in u(\mathcal D)_0$。现证明对任意 $\eta<\lambda$ 都有 $E(\lambda,u(\mathcal D)_\eta\cap\lambda)$。

固定 $\eta<\lambda$、$i$ 和任一 $X\subseteq V_\lambda$，使 $(V_\lambda,\in,X)\models\varphi_i$。用 $E(\lambda,R)$ 把以下三项一起反射到 $\alpha\in R$。

1. $\varphi_i(X)$ 为真。
2. 高度超过 $\eta$。可用编码 $\eta$ 的单点谓词要求它非空。
3. 对每个行号 $\nu$，由当前谓词编码的第 $\nu$ 行满足 $\Psi_{i+1}$。

第三项仅是一个固定的二阶句子，因为 $i$ 已固定。截断联合谓词会精确截取到所有 $\nu<\alpha$ 的 $D_\nu\cap\alpha$。于是

$$
\forall\nu<\alpha\quad B_{i+1}(\alpha,\mathcal D_\nu\cap\alpha).
$$

这是对真实较低集合结构的判断。因 $u(\alpha)=\alpha$，沿 $u$ 搬运后，有

$$
\forall\nu<\alpha\quad B_{i+1}(\alpha,u(\mathcal D)_\nu\cap\alpha).
$$

在目标中取 $\nu=\eta$，对已经为真的 $\varphi_i(X\cap V_\alpha)$ 使用这个有限测试，就在 $u(\mathcal D)_\eta\cap\alpha$ 得到所需反射点。没有假定 $u(X)=X$，也没有要求 $u(\eta)=\eta$。

所以 $\lambda$ 成了 $u(\mathcal D)$ 中严格较早的合格高度，与原最小性沿 $u$ 的像冲突。故 $u(\lambda)=\lambda$。

## 四　完成和限度

照[第 58 篇第四节](58-cuts.zh-CN.md)搬运。新不动下标集包含 $T$ 的尾段，因此仍满足 $E$，第零行则直接用原不动下标集的截断。每行的 $T$ 仅依赖本行记录和 $\lambda$，后行会保持它。这比从所有行的联合数据里挑出 $T$ 更重要，后一种挑法并不自动保留行间的相容条件。

给定任意自然数 $m$，本篇的反射条件还能逐次推出[第 58 篇](58-cuts.zh-CN.md)的各行第 $m$ 次筛选结果在 $\lambda$ 以下满足 $E$。归纳步把要求反射的句子、当前行的筛选条件和所有行前一轮结果平稳的判断合并。有限轮筛选是否在某个严格较低的高度发生可用较低秩段的完整满足关系检查。任意一个有限轮数都可这样处理，不能直接改为一个关于全高度全部二阶真理的谓词。

本篇既没有给出外部真实嵌入测到某一行的不动下标集，也没有给出所有染色的统一选择函数。所证为条件定理，不是相容性上界。
