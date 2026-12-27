# 24　孤立切点的直极限覆盖整个地面后继秩

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

承接 [23](23-full-height-append.zh-CN.md) 的两条方程、固定首跳点 b 和最大追加集 L。以下第一至三节是地面的 ZF 条件结论。第四节起取外部的力迫泛型。地面记作 M，$V_{b+1}^M$ 只使用原来的幂集。

这里沿用 [固定方程分支 08](../stronger-ranks/08-direct-limit.md) 的转移图。额外之处是 b 处本来就有一个向外图 $P_b$，追加集又能接受任意一个地面谓词，因而能够识别极限中的**全部地面类**。

## 一　每个节点本身就带有最后一站

取任一 L 节点 $(h_n,F_n)_{n<l}$。写

$$
 H_n=h_n|V_b,\qquad
 g_n=h_n(\beta),\qquad
 e_{nm}=H_n\cdot H_m,\qquad
 E_{nm}=e_{nm}|V_{g_n+1}\quad(n<m).
$$

定义

$$
 p_n=h_n(P_b):V_{g_n+1}\longrightarrow V_{b+1},
 \qquad N_n=p_n[V_{g_n+1}].
$$

此处的 $h_n$ 作用在完整的 $V_{b+\omega}$ 上。$p_n$ 初等，临界点是 $g_n$，且 $p_n(g_n)=b$。对每个 $X\in V_{g_n+1}$ 有

$$
 p_n(X)\cap V_{g_n}=X,\qquad
 p_n(X)\cap V_{g_m}=E_{nm}(X),\qquad
 p_m E_{nm}=p_n. \tag{1}
$$

第一式由临界点即得。对第二式，$h_m$ 固定每个 $P_b(Z)$，故

$$
               h_m(Z)=P_b(Z)\cap V_{g_m}
                       \qquad(Z\subseteq V_\beta).
$$

用 $h_n$ 搬运这个全称陈述。由于 $h_n(g_m)=g_m$ 而 $h_n(H_m)=e_{nm}$，得到第二式。此处 $H_m$ 的定义域 $V_b$ 已包含所需的全部输入。

为证最后一式，在原节点后追加首跳任意高的一项 k。两条方程给出 $E_{mk}E_{nm}=E_{nk}$，证明见上引 08 第一节。于是

$$
 p_m(E_{nm}(X))\cap V_{g_k}=E_{mk}(E_{nm}(X))
                    =E_{nk}(X)=p_n(X)\cap V_{g_k}.
$$

取遍可超过任意界的追加项即得。这个论证未选取任何无穷分支。

因此 $N_n\prec V_{b+1}$，$N_n\cap V_b=V_{g_n}$，$N_n\subset N_m$。这里严格包含由 $g_n\in V_{g_m}\setminus V_{g_n}$ 可知。每一站的传递坍缩是整个 $V_{g_n+1}$。

## 二　共同固定等价于已经落入某一站

用 $e_{nm}^+$ 表示转移在 $V_{b+1}$ 上的自然作用。它确为初等自图，因为 $h_n$ 可作用在 $h_m|V_{b+1}$ 上。对固定节点和其中的 n，有

$$
 Y\in N_n\quad\Longleftrightarrow\quad
 e_{nm}^+(Y)=Y\ \text{对所有更长合法追加中的每个 }m>n
 \quad (Y\subseteq V_b). \tag{2}
$$

正向是将“$h_m$ 固定每个 $P_b(Z)$”沿 $h_n$ 搬运。反向只要有共尾高的 m 能满足等式。此时

$$
       Y\cap V_{g_m}=E_{nm}(Y\cap V_{g_n})
                      =p_n(Y\cap V_{g_n})\cap V_{g_m}.
$$

所以 $Y=p_n(Y\cap V_{g_n})$。在任一固定的首跳共尾分支上，也可只检验该分支的 m。

特别地，由 [23 的式 (4)](23-full-height-append.zh-CN.md) 得 $F_n\in N_n$。一旦某个谓词问过一次，它就自动属于其后每一站，所有后来转移都固定它。因此无需重复登记旧谓词。

## 三　旧图、旧向外图及新首跳的准确位置

若 $i<n$，则 $H_i\in N_n$，因为第二条方程给出 $e_{nm}^+(H_i)=H_i$。将 $p_i$ 以关系

$$
       C_i=\{(X,y):X\in V_{g_i+1},\ y\in p_i(X)\}\subseteq V_b
$$

编码，则 $C_i\in N_n$。事实上把 $E_{in}$ 的同类编码沿 $p_n$ 搬运，所得恰是 $C_i$，这里用到 $V_{g_i+1}$ 被 $p_n$ 逐点固定及 (1)。同理 $P_b$ 的图码属于每站，因为 $p_n(h_n(Z))=P_b(Z)$ 对每个 $Z\subseteq V_\beta$ 都成立。

反过来，若 $j\ge n$ 是同列一项，则 $H_j,C_j\notin N_n$。从各自的图码都能在 $V_{b+1}$ 中唯一定义 $g_j$，但 $g_j\notin N_n$。对 $C_j$ 可直接从关系第一坐标的无界秩读出 $g_j$，不需另给定义域。

旧图在后站的作用也相容。对 $i<n$ 和 $Y\in V_{g_n+1}$，

$$
                 h_i(p_n(Y))=p_n(h_i(Y)).
$$

因为 $g_n$ 被 $h_i$ 固定，$p_n$ 将 $H_i|V_{g_n}$ 送到 $H_i$，而由图和子集计算自然延伸在后继秩结构中可以一阶表述。

## 四　整个地面后继秩

令条件为从空列出发、每步都在 L 中的有限历史，按末尾延长排序。取外部 M 泛型分支，仍记各项为 $(h_n,F_n)$。则

$$
          \sup_{n<\omega}g_n=b,\qquad
          \bigcup_{n<\omega}N_n=V_{b+1}^M. \tag{3}
$$

首个等式用逐界的稠密集。对每个地面 $Y\subseteq V_b$，要求某次新登记 $F_n=Y$ 是稠密的，第二节给出末式。由 (1)，整个系统

$$
       ((V_{g_n+1})^M,E_{nm})_{n<m<\omega}
$$

的通常直极限通过 $p_n$ 同构于 $(V_{b+1}^M,\in)$。特别地，直极限良基，新宇宙中即使加入了低秩新集合，也不会改变这里识别出的旧结构。

对每个地面 $I\in V_b$ 和地面中给定的族 $(Y_x:x\in I)$，其中 $Y_x\subseteq V_b$，可把带标签关系作一次提问，再取 $I\in V_{g_n}$。于是此族每个 $Y_x$ 同时属于 $N_n$，且全部正确投影。这里没有要求外部新增的族也有共同的一站。

## 五　一个对地面正规、分段可以还原的超滤

在外部定义

$$
 D=\{Y\in\mathcal P(b)^M:\text{从某个 } n \text{ 起总有 }g_n\in Y\}.
$$

对 $Y\in N_n$ 且 $Y\subseteq b$，所有 $m>n$ 满足

$$
                 g_m\in Y\quad\Longleftrightarrow\quad g_n\in Y,
$$

因为 $e_{nm}^+$ 固定 Y 而 $e_{nm}(g_n)=g_m$。故 D 是地面布尔代数上的非主超滤。对任一地面回归函数 $f:Y\to b$ 且 $Y\in D$，同时捕获 $f,Y$ 后有 $f(g_m)=e_{nm}(f(g_n))=f(g_n)$，故有地面常值纤维属于 D。若 $I\in V_b^M$，地面族 $(Y_x:x\in I)$ 的各项都在 D，则它们的交也在 D，由第四节末的同时捕获可知。每个地面 club 也在 D 中，例如捕获后利用 $g_n$ 为该 club 的极限点。

对每一站，在地面取 $U_n=h_n(U)$。有精确等式

$$
 \begin{split}
      X\in U_n&\ \Longleftrightarrow\
          g_n\in p_n(X)\ \Longleftrightarrow\ p_n(X)\in D
                     \qquad(X\subseteq g_n),\\
      X\in U_n&\ \Longleftrightarrow\ E_{nm}(X)\in U_m .
 \end{split}\tag{4}
$$

首步用 $U=\{Z\subseteq\beta:\beta\in P_b(Z)\}$。第二步用 $p_n(X)\in N_n$。末式由 (1) 得到。这是对成员关系的拉回，未把它改为高秩等式 $e_{nm}(U_n)=U_m$。

每个 $H_i$ 都有 $\operatorname{Fix}(H_i)\in D$，因为 $h_i(g_m)=g_m$ 对 $m>i$ 成立。这样得到的是一张支持整条新列的**外部**超滤。未证明它属于地面，更未将它认作 [固定方程分支 04](../stronger-ranks/04-one-power-set.md) 指定的 $i(U)$。它不可能对外部所有可数列完备，因为各地面尾段 $b\setminus(g_n+1)$ 属于 D，而其外部交为空。
