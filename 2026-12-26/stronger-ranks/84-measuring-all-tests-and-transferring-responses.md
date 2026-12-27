# 84　共同支撑下的整族取样，以及两次响应之间的传递

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

[82](82-positive-return-and-well-founded-expressions.md) 的单向规则还能一次取样所有低处表达式。另有一条简单的传递法则。高处的第一族只要在第二族中能读到全码，第二族的共同临界点上就已经有相对于真外测度的正集保持。

## 一　用一张超滤同时处理所有表达式

设 $\mathsf{Trace}(d)$，取任一响应 $K$，用 82 的 $\lambda,U,D$。在 $V_d$ 中写 $\mathcal I$ 为所有 $V_\lambda$ 上满足 07 两式、跳点集属于 $U$ 的族，不固定输入。对每个 $H\in\mathcal I$，记 $c(H)$ 为其共同临界点。

有一张由真外图导出的 $\mathcal I$ 上超滤 $W$，满足

* $c_*W=U$。
* 对每个 $X\subseteq V_\lambda$，保持 $X$ 的 $H$ 在 $W$ 下几乎处处。对每个以 $U$ 中成员作叶子的良基表达式 $T$，$E_T(H)\in U$ 在 $W$ 下几乎处处。
* 对 $V_\lambda$ 内的集合编号的既有大集族，$W$ 封闭取交。若几乎处处 $f(H)\in V_{c(H)}$，则 $f$ 几乎处处常值。对任意几乎处处非空且 $\mathcal Z_H\subseteq\mathcal P(V_{c(H)})$ 的表，有 $Z\subseteq V_\lambda$ 使 $Z\cap V_{c(H)}\in\mathcal Z_H$ 几乎处处。

证明中，把 $\lambda$ 上的全部表达式都按 82 第五节提升到 $d$。这些低处树码的全体在 $V_d$ 中。故

$$
                     Y=S_K\cap\bigcap_T E_{T^+}(K)\in D
$$

由 $D$ 的小秩编号交封闭性成立。按正集保持取 $j\in K$ 使 $b=j(\lambda)$ 且 $Y\cap b\in j(U)$。取 $H_b$ 为全部早图在 $V_b$ 的限制。于是 $H_b\in j(\mathcal I)$ 并且对每个低处的 $X,T$ 满足

$$
                 H_b\text{ 保持 }j(X),\qquad
                 E_{j(T)}(H_b)\in j(U).
$$

令 $W=\{Z\subseteq\mathcal I:H_b\in j(Z)\}$。因为 $c(H_b)=\lambda$，有第一项和通常的正规性。对最后的表，只要在 $j(\vec{\mathcal Z})(H_b)$ 中取一项 $Z\subseteq V_\lambda$，用 $j(Z)\cap V_\lambda=Z$。全部资料的秩在 $d$ 以下。

与 [11](11-normal-measure-on-families.md) 的取样不同，此处每个被取样的 $H$ 一开始就以**同一张** $U$ 作为首跳支撑。$W$ 也给 $\mathsf{Test}(\lambda)$ 的全部表达式细性。这里没有把真值从逐项 $W$ 几乎处处交换成某一个 $H$ 通过全部表达式。

## 二　两次响应的传递

保留在 $d$ 处对 $K$ 的正集保持。取另一族 $K'$，只要求满足 07 两式、$S'\in D$，并保持 $K$ 的 [09 外码](09-external-coding.md)、$S_K$ 和它的聚点集作谓词。用 $a,B$ 表示 $K'$ 的共同临界点及导出测度。则

$$
             a\in S_K\cap\operatorname{Lim}(S_K),\qquad
             H=\{i\restriction V_a:i\in K,\ i(\lambda)<a\}
$$

有跳点集属于 $B$，并满足

$$
                         Y\in B\Longrightarrow\Phi_H(Y)\in B .
                                                               \tag{1}
$$

若 $K$ 保持 $X\subseteq V_d$，则 $H$ 保持 $X\cap V_a$。$B$ 由 $K'$ 的任一成员在 $V_{a+\omega\cdot2}$ 的限制实现。

事实上，三个大集 $S',S_K,\operatorname{Lim}(S_K)$ 有公共点。由保持谓词，$a$ 也属于后两项，从而 $S'$ 的每个成员都属于后两项。对 $j\in K'$ 和 $b=j(a)$，取 $K$ 在 $b$ 的同类早期截断族 $H_b$。有

$$
                              j(H)=H_b .
$$

因为在 $a,b$ 这种本身是跳点又是聚点的地方，09 整张图码的截断恰好编码该处的早期族。每张早图的下一跳仍未越过截点，且早图固定截点。$j$ 把前一个码送到后一个码。顺便有 $j(S_K\cap a)=S_K\cap b$，故 $S_H\in B$。

对 $Y\subseteq a$，置 $P(Y)=\bigcup_{j\in K'}j(Y)$。则

$$
                   P(Y)\cap b=j(Y),\qquad
                   Y\in B\Longleftrightarrow P(Y)\in D .
$$

第一式由截断。对第二式，任取 $j<k$ 于 $K'$，由 $j(k(Y))=k(Y)$ 得

$$
                  j(a)\in k(Y)\iff a\in k(Y)\iff Y\in B.
$$

故 $P(Y)$ 包含整个 $S'$ 或与其不交，且 $S'\in D$。现在

$$
    \Phi_K(P(Y))\cap b=\Phi_{H_b}(j(Y))=j(\Phi_H(Y)),
                  \qquad
    \Phi_K(P(Y))=P(\Phi_H(Y)).
$$

若 $Y\in B$，由原来在 $d$ 处的正集保持，等式左端属于 $D$，故右端给出 (1)。

同样的论证可同时用于任何给定的 $V_\nu$ 编号的第一轮响应表，$\nu<d$。把 $\nu$、各码及跳点与聚点集联合标记。$K'$ 的共同临界点大于 $\nu$，故各项都得到同一个 $a,B$ 上的结论。

## 三　先给一小批任意高处输入

仍在 $\mathsf{Trace}(d)$ 下。对任意 $I\in V_d$ 和一张表 $(A_t\subseteq V_d:t\in I)$，有一份 $K'$ 和相应的 $a,B$ 使每个 $A_t\cap V_a$ 都有一族满足 (1) 的响应，共用真实外测度 $B$。$a$ 还可落入任意预先指定的闭无界集。

对每个 $t$，用 09 把合格响应的图码组成一个非空的 $V_{d+1}$ 子集。对整张表用 [28 第二节](28-bounded-sequences.md) 的小收集论证。这只需外图 $p$，给出 $\nu<d$ 和由 $V_\nu$ 的子集编号的一批有效码，命中每个 $t$ 的候选集。对这张给定的码表用第二节即可。额外闭无界集也可以一并放入第二次输入。

第二节并没有要求 $K'$ 自己保持正集。因而传递的困难不在让同一低处支撑工作多次，而在让预先标记的响应表涵盖 $a$ 上的全部输入。第三节所用的 $I$ 必须在 $V_d$ 内，不能取 $I=V_{d+1}$。
