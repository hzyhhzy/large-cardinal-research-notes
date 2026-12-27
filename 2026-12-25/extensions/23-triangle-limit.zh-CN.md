# 23　三角图取并能添一行，不能制造下一次自检

> [分组索引与勘误](README.md) · [研究总览](../README.zh-CN.md)

沿用[第 21 篇](21-crossed-point.zh-CN.md)的记录、[第 22 篇](22-cut-and-transfer.zh-CN.md)的记号。以下只用第二行的一个被检点 $\mu$。这次要在原高度 $L$ 保留全部下标。

## 23.1　连续搬运

对 $s<t<L$ 作

$$
G_{s,t}=\ell_s^+(\ell_t),\qquad W_s=\ell_s(U).
$$

第一式可逐段计算。对 $u>t$，在 $V_{b_u}$ 中用 $\ell_s(\ell_t\restriction V_{b_u})$，它们彼此相容，取并得 $G_{s,t}$。第 22 篇的初等链说明该图对 $(V_L,\in,K)$ 初等。临界点为 $b_s$，把 $b_s$ 送到 $b_t$，在 $b_s$ 上导出的测度为 $W_s$。后一项只需把由限制图 $\ell_t$ 导出 $U$ 的定义沿 $\ell_s$ 搬运。

对 $s<t<u$ 有

$$
G_{s,t}\ell_s=\ell_t,\qquad
G_{s,t}G_{s,u}=G_{s,u},\qquad
G_{t,u}G_{s,t}=G_{s,u}.
$$

第一式是搬运求值公式和同行吸收。第二式是沿 $\ell_s$ 搬运 $\ell_t\ell_u=\ell_u$。最后先对 $G_{s,u}$ 应用 $G_{s,t}$，根据第一式得 $G_{s,t}^+(G_{s,u})=G_{t,u}$，再用第二式及搬运求值公式即得。所有计算都可以在三下标之后某个共同固定的 $V_{b_v}$ 进行。详情亦见[三角等式](../obstructions/06-absorption-no.zh-CN.md)。约定 $G_{s,s}$ 为恒等图。

由此对任意 $x\subseteq V_{b_s}$，有一项延伸

$$
x^\infty=\bigcup_{t\ge s}G_{s,t}(x)\subseteq V_L.
$$

各项互为截段。确实，若 $t<u$，则 $G_{t,u}$ 固定 $V_{b_t}$ 的各个元素，并把第 $t$ 项送到第 $u$ 项。且

$$
G_{v,w}^+(x^\infty)=x^\infty\qquad(s\le v<w).
$$

因为对 $t>w$，$G_{v,w}$ 固定 $b_t$，并由 $G_{s,t}=G_{v,t}G_{s,v}$ 和同首标吸收固定第 $t$ 项本身。更强地，对谓词 $x^\infty$ 的限制，$(V_{b_t},\in,K,G_{s,t}(x))$ 沿 $G_{t,u}$ 相对化得到一条按包含关系的初等链，其并为 $(V_L,\in,K,x^\infty)$。故 $G_{v,w}$ 对含新谓词的结构初等。可以把任意多项资料编码为同一个谓词，条件是它们原本已有一份在 $V_{b_s}$ 上的联合编码。

## 23.2　取第二行自身的早期图为谓词

取 $s=\mu$，此时 $b_s=\mu$。把

$$
R_\mu=(\ell_i\restriction V_\mu:i<\mu),\qquad
A_\mu=S\cap\mu
$$

分别视为 $V_\mu$ 中的三元关系和一元关系。取

$$
R_t=G_{\mu,t}(R_\mu),\qquad A_t=G_{\mu,t}(A_\mu).
$$

记各自的并为 $R,A$。$R_t$ 是 $V_{b_t}$ 上长度 $b_t$、临界点为 $d$ 的完整第二行，它保持该处的第一行谓词。$A_t$ 是其端点集。由 $A_\mu\in W_\mu$、$G_{\mu,t}(W_\mu)=W_t$ 得 $A_t\in W_t$。因而

$$
b_t\in G_{t,u}(A_t)=A_u\quad (u>t),\qquad b_t\in A .
$$

从而后一个截段中的所有下标 $i<b_t$ 的图都固定 $b_t$。由第 22 篇的初等链或逐条公式相对化，在并上得到一行对 $(V_L,\in,K)$ 初等的自图，临界点 $d$，同行吸收，端点集 $A$ 无界。使用旧图的三元组编码时，图的定义域、唯一性、吸收律和端点均可直接由截段判断。

对每个 $v\ge\mu$，$G_{v,t}$（$t>v$）是第三行。它的临界点为 $b_v$，保持整个 $K,R$，两条较低行在 $b_v$ 都有端点，第三行导出 $W_v$，且 $A\cap b_v\in W_v$。按 $t=v+1+i$ 重编号即可给出长度 $L$ 的行。这个构造没有保证第三行也有端点。

## 23.3　精确的损失

第二行 $R$ 在 $d$ 导出的测度仍为 $U$，因为最早的限制已经决定了它。记

$$
F_t(\xi)=(R_t)_\xi(U)\quad(\xi\in A_t)
$$

其余位置填空。对于 $u>t$，在 $R_u$ 中下标 $b_t$ 那张图对 $U$ 的取值为 $G_{t,u}(F_t)(b_t)$，因为 $G_{t,u}$ 固定 $U$。记并成的行在下标 $i$ 的图为 $q_i$。故

$$
q_{b_t}(U)=\Sigma_{W_t}F_t \ne W_t,
$$

等式可逐个代入 $X\subseteq b_t$，用 $G_{t,u}(X)\cap b_t=X$。不等式由对角集 $\{\xi:X\cap\xi\notin F_t(\xi)\}=X$ 给出。

特别地，

$$
\begin{aligned}
A\cap b_t\in q_{b_t}(U)
&\iff \{\xi\in A_t:A_t\cap\xi\in (R_t)_\xi(U)\}\in W_t\\
&\iff \{\xi\in S\cap\mu:S\cap\xi\in \ell_\xi(U)\}\in W_\mu .
\end{aligned}
$$

最后一步沿 $G_{\mu,t}$ 拉回。因此，若 $\mu$ 是**首个**通过第二行检验的点，所有新添的 $b_t$ 都不能通过第二行检验。不仅如此，因原截段 $R_\mu$ 没有任何通过点，各 $R_t$ 也都没有，故整条新行完全没有通过点。

于是得到一种严格的区分。原来的一次自检可以制造一条无界端点的新行和保存它的更晚行，且更晚行导出的测度支持它的端点。但若从首个通过点出发，新行用自己的测度检验时会处处失败。这里不存在把一份普通记录直接降到更小普通记录的反证。
