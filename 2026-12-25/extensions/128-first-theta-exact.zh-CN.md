# 128　正模型第一次失去序数幂集的长度界，恰好在 Berkeley 本身

> [分组索引与勘误](README.md) · [研究总览](../README.zh-CN.md)

**定理。** 在[第 90 篇](../main/90-club-without-powerset.zh-CN.md)或[第 125 篇](125-one-uplift.zh-CN.md)的条件模型 $N$ 中，$\mathcal P(\alpha)$ 对每个序数 $\alpha$ 都是集合，而且

$$
 N\models\quad
 \Theta(\mathcal P(\alpha))\text{ 存在}\ \Longleftrightarrow\ \alpha<\lambda .
$$

这里 $\lambda$ 正是模型中的 club Berkeley 基数。所谓 $\Theta(Y)$ 存在，是说有某个序数不是 $Y$ 的任何子集的函数像。取最小的这个序数即得 $\Theta(Y)$。本篇尤其说明

$$
 N\models\quad
 \forall\gamma\in\mathrm{Ord}\quad
 \exists f:\mathcal P(\lambda)\rightharpoonup\gamma\text{ 满射}.
$$

这比[第 95 篇](../main/95-ordinal-powers.zh-CN.md)末尾的某个序数要精确。证明没有假定 $N$ 中所有超滤组成集合。每个固定高度上只需把真正会用到的自图限制收进同一个集合。接着可以用[第 127 篇](127-one-closed-height.zh-CN.md)的低处同迹和贪心覆盖，不过每一轮用独立的乘积，下一轮容纳本轮的全部值。因而不需要一个封闭于整套乘积的高度。

## 1　外部条件和内部集合

令 $W=V_H\models\mathrm{ZF}$，$X=V_{\lambda+1}$，$\lambda<H$。按第 90 篇，从 $W$ 中的 $\mathrm{OD}_X$ 部分满射取出

$$
 N=\{z:\exists g\in\mathrm{OD}_X\
     [g:X\rightharpoonup\operatorname{tc}(\{z\})\text{ 满射}]\},
 \qquad K=\mathrm{Ord}\cap N.
$$

$\mathrm{OD}_X$ 允许有限多个序数和 $X$ 中的参数。用第 90 篇的名字约定，每个名字是一对 $(\xi,x)$，$\xi$ 为序数，$x\in X$。$X$ 的有限多个输入可合并成一个。$N$ 和 $X$ 均由 $\lambda$ 在 $W$ 中定义。$N$ 传递，满足去掉幂集但保留完整分离、替代与收集的理论，含 $X$。特别地，每个 $N$ 的元素都是 $\mathrm{OD}_X$，而 $N$ 对其元素的 $\mathrm{OD}_X$ 子集封闭。

所用的外部回应条件只有如下这条。给定有限多个 $X$ 的元素和有限多个 $H$ 以下的序数，存在

$$
 t:W\longrightarrow W
$$

初等，固定 $\lambda$ 和全部给定参数，临界点低于 $\lambda$。第 90、125 篇均给出这条。故可让 $t$ 固定任意有限多个 $\mathrm{OD}_X$ 对象。又有 $t(N)=N$，而且 $t$ 在 $N$ 上的限制初等。这不要求整张限制图属于 $N$。

第 95 篇已得，若 $\eta<K$，则 $B_\eta=\mathcal P(\eta)^N\in N$。本篇将此结论作为起点。

## 2　不用选择的覆盖和统一限制

有两个由名字得到的闭合事实。

**(a)** 对每个 $\eta<K$ 都有部分满射 $g_\eta:X\rightharpoonup B_\eta$，而且可以令 $g_\eta$ 由 $\eta,\lambda$ 在 $W$ 中统一定义。取能定义这样一个覆盖的最小序数名字，在该名字下保留所有产生合格覆盖的 $X$ 参数，把参数和实际输入并作一个 $X$ 元素。如此得到的图是 $X\times B_\eta$ 的 $\mathrm{OD}_X$ 子集，故属于 $N$。允许全部参数同时参与，没有选出一个参数。

**(b)** 给定 $I\in N$，若 $W$ 中有 $\mathrm{OD}_X$ 函数 $f:I\to N$，则 $f\in N$。确实，每个 $i$ 的 $f(i)$ 都有传递闭包覆盖。与 (a) 相同，取最小可用名字并保留全部低参数，统一得到一份 $X$ 对相应传递闭包的覆盖。给 $i$ 的输入由 $I$ 的已有覆盖提供。把各输入与有限个标签合并成一个 $X$ 元素，就能覆盖整张函数图的传递闭包，包括有序对本身及其中的有限辅助集。整个构造是 $\mathrm{OD}_X$。特别地，$W$ 中由这些参数定义的 $\omega$ 长 $K$ 以下序数列属于 $N$，所以它的上确界仍小于 $K$。

现在在 $N$ 中为每个指定的 $\eta<K$ 给出一个集合 $G_\eta$，容纳所有固定 $\eta$ 的外部回应在 $B_\eta$ 上的限制。对 $x\in X$，用一个 $q\in X$ 所编码的 $V_\lambda$ 自图定义

$$
 q^+(x)=\bigcup_{\xi<\lambda}q(x\cap V_\xi).
$$

无效编码可舍去。对一个给定的 $q$，要求存在 $u:B_\eta\to B_\eta$，满足对每个 $x\in\operatorname{dom}(g_\eta)$，

$$
 q^+(x)\in\operatorname{dom}(g_\eta),\qquad
 u(g_\eta(x))=g_\eta(q^+(x)).
\tag{1}
$$

这样的 $u$ 唯一。用分离、替代得到全部这些 $u$ 所成的集合 $G_\eta\in N$。这里不要求每个 $u$ 真由初等自图给出。

若 $t$ 是第 1 节的回应且 $t(\eta)=\eta$，则 $t(g_\eta)=g_\eta$。$q=t\restriction V_\lambda$ 的图可编码在 $X$ 中，且 $q^+(x)=t(x)$，因 $t[\lambda]$ 共尾于 $\lambda$。因此实际的 $t\restriction B_\eta$ 是 (1) 的解，在 $G_\eta$ 中。若 $\eta$ 取遍一条被 $t$ 逐项固定的内部序列，且相应 $g_\eta$ 的列在 $N$ 中，则全部这些限制还可以用同一个 $q$ 在 $N$ 中同时取出。

## 3　给下一轮留出足够空间

反设 $N$ 中存在 $\Omega_0=\Theta(B_\lambda)$。有 $\lambda<\Omega_0<K$。前一个严格不等式由单点集编码 $\lambda$ 即得。现在对每个 $n$，已得 $\Omega_n<K$ 后，按下列方法在 $N$ 中计算由 $G_{\Omega_n}$ 指定的对象。

对 $i\le\Omega_n$ 令 $\mathcal U_i^n$ 为一批 $i$ 上的超滤。取所有形如

$$
 D=\{A\subseteq i:\beta\in u(A)\},\qquad
 u\in G_{\Omega_n},\quad\beta<\Omega_n
\tag{2}
$$

而且真是超滤的对象。这里和下文子集、函数及商序型都按 $N$ 计算。它们是一族集合，因 (2) 所用输入已经组成集合。

沿 $i\le\Omega_n$ 递归，取

$$
 P_i^n=\prod_{\xi<i}\theta_\xi^n,\qquad
 \theta_i^n=\sup\big(\{2\}\cup
 \{\operatorname{otp}(P_i^n/D)+1:
      D\in\mathcal U_i^n,\ P_i^n/D\text{ 良序}\}\big).
$$

全部乘积由序数幂集编码，每个有定义的商序型以替代收集。$\theta_i^n$ 因而是一个 $N$ 内的序数。定义

$$
 \Omega_{n+1}=\sup\big(\{\Omega_n+1\}\cup
                \{\theta_i^n+1:i\le\Omega_n\}\big)<K.
$$

用 (a) 在 $W$ 中统一求下一轮的 $g_{\Omega_{n+1}}$。整条递归在 $W$ 内从 $\lambda,\Omega_0$ 定义。由 (b)，所有相关表的 $\omega$ 列都在 $N$ 中，且

$$
 \Omega_*=\sup_{n<\omega}\Omega_n<K.
$$

从现在起对外部回应 $t$ 都要求固定上述参数与表，因它们为有限多个 $\mathrm{OD}_X$ 对象而办得到。自然数不动，因此各轮的 $\Omega_n$、$G_{\Omega_n}$、$\theta^n$ 等均不动。第 2 节还给出 $t\restriction\Omega_*\in N$，例如从 $G_{\Omega_*}$ 中拿到对 $B_{\Omega_*}$ 的作用，再限制到那些本身为序数的元素。

## 4　为什么这些超滤已经够用

对 $D\in\mathcal U_{\Omega_n}^n$，商良序时记 $r_n(D)=\operatorname{otp}(P_{\Omega_n}^n/D)$，其余不记值。总有

$$
 r_n(D)<\theta_{\Omega_n}^n<\Omega_{n+1}.
$$

对于第 3 节的任一 $t$，若 $r_n(D)$ 有定义，且 $t(r_n(D))=r_n(D)$，则 $t(D)=D$。这里需检查[第 127 篇移动引理](127-one-closed-height.zh-CN.md)仍适用，因为没有给所有超滤统一上界。令 $E=t(D)$，若 $E\ne D$，则 $S=\{i<\Omega_n:t(i)>i\}\in E$。当 $i\in S$ 时，局部超滤

$$
 w_i=\{A\subseteq i:i\in t(A)\}
$$

恰属于 $\mathcal U_i^n$，见 (1)、(2)。$P_i^n/w_i$ 通过 $[f]\mapsto t(f)(i)$ 保序嵌入序数，所以是良序。这个检验可在外部作，对传递的 $N$ 仍成立。由定义 $\ell(i)=\operatorname{otp}(P_i^n/w_i)<\theta_i^n$。对每个 $f\in P_{\Omega_n}^n$，在 $S$ 上令 $g_f(i)$ 为 $[f\restriction i]$ 在这个局部良序中的序号，其他位置将 $g_f(i)$ 和 $\ell(i)$ 均填零。由于整张 $t\restriction B_{\Omega_n}$ 在 $N$ 中，全部局部超滤、$\ell$ 和 $g_f$ 均可在 $N$ 内计算。比较集给出

$$
 [f]_D\longmapsto[g_f]_E
$$

的保序单射，像严格低于 $[\ell]_E$，所以 $r_n(D)<r_n(E)=t(r_n(D))$，矛盾。

反过来，对 $\beta<\Omega_n$，取

$$
 D_\beta^n=\{A\subseteq\Omega_n:\beta\in t(A)\}.
$$

它属于 $\mathcal U_{\Omega_n}^n$，商良序由 $[f]\mapsto t(f)(\beta)$ 证得。因此对每个 $\beta<\Omega_n$，都有

$$
 w_n(\beta)=r_n(D_\beta^n)<\theta_{\Omega_n}^n.
\tag{3}
$$

整列 $w_n$ 在 $N$ 中，可由 (1) 和共同的 $q$ 计算。无需把外部回应本身作为 $N$ 中的对象。

## 5　所有表留在模型中

以下递归和轨迹条件均由 $N$ 内的集合运算定义。令 $\mathcal F=\prod_{n<\omega}\theta_{\Omega_n}^n$。对 $\lambda\le a<\Omega_0$，按序数递归作以下各表。

* $Q_a$ 由严格递增的 $s:\Omega_*\to\Omega_*$ 组成，要求 $s(\lambda)=\lambda$，$s[\Omega_n]\subseteq\Omega_n$ 且 $s[\theta_{\Omega_n}^n]\subseteq\theta_{\Omega_n}^n$，并且 $\operatorname{cp}(s)<\lambda$。另外，当 $\lambda\le k<a$、$F\in\mathcal F$、$m_k(F)$ 有定义，且 $s(k)=k$、$s\circ F=F$ 时，要求 $s(m_k(F))=m_k(F)$。
* 给 $F\in\mathcal F$，令 $T_a(F)$ 为那些 $s\in Q_a$，对所有 $n$ 和 $D\in\mathcal U_{\Omega_n}^n$ 满足

  $$
  r_n(D)=F(n)\quad\Longrightarrow\quad
  \operatorname{Fix}(s)\cap\Omega_n\in D .
  $$

* $m_a(F)$ 是 $T_a(F)$ 所有图的最小临界点，空时暂时不记值。

候选函数图和 $\mathcal F$ 都由序数幂集取得。所有递归中只引用更低位置的表。

给 $a,F$，取 $t$ 如第 3 节，并使它固定 $a,F$ 和上述全表。这一步只用到 $a,F$ 和表都是 $N$ 的元素，因而都有 $\mathrm{OD}_X$ 名字。逐项保持低位置的求值说明 $s=t\restriction\Omega_*$ 属于 $Q_a$。对每个被测试的 $D$，第 4 节说明 $t(D)=D$。在 $N$ 中递归定义

$$
 i\in A\quad\Longleftrightarrow\quad i\notin t(A\cap i)
 \qquad(i<\Omega_n),
$$

其中使用的是 $t\restriction B_{\Omega_n}\in N$。在 $s(i)>i$ 的位置，$i\in t(A\cap i)$ 与 $i\in t(A)$ 等价。故 $A$ 与 $t(A)$ 在所有移动点上相反，迫使 $\operatorname{Fix}(s)\cap\Omega_n\in D$。这证明 $T_a(F)$ 非空，所有 $m_a(F)$ 均有定义。

## 6　不同高处作用一定有不同的低处轨迹

在 $N$ 中称满足下列条件的严格递增映射 $e:\Omega_*\to\Omega_*$ 为许可轨迹。它固定 $\lambda$ 并将每个 $\Omega_n$、每个 $\theta_{\Omega_n}^n$ 以下分别送到同一界以下。还要求

1. 对一切 $a,F$，有 $m_{e(a)}(e\circ F)=e(m_a(F))$。
2. 有一列 $w_n:\Omega_n\to\theta_{\Omega_n}^n$，对一切 $a,F$，存在 $u\in Q_{e(a)}$ 使

   $$
   \operatorname{cp}(u)=e(m_a(F)),\qquad
   \forall n\ \forall\beta<\Omega_n\quad
   w_n(\beta)=F(n)\Longrightarrow u(\beta)=\beta.
   \tag{4}
   $$

这允许先用分离取得全部许可轨迹。每个固定全表的外部回应 $t$ 给出一张这样的 $e=t\restriction\Omega_*$。第一条由初等性成立。第二条用 (3)，选一张 $s\in T_a(F)$ 使其临界点为 $m_a(F)$，令 $u=t(s)$。于是 $u\in Q_{e(a)}$。若 $w_n(\beta)=F(n)$，则 $\operatorname{Fix}(s)\cap\Omega_n\in D_\beta^n$，即 $u(\beta)=\beta$。

设 $d,e$ 为许可轨迹且 $d\restriction\lambda=e\restriction\lambda$。若有 $\lambda\le h<\Omega_0$ 使 $k=d(h)<e(h)=L$，则用 $e$ 的见证递归取

$$
 \beta_0=k,\qquad F(n)=w_n(\beta_n),\qquad
 \beta_{n+1}=d(F(n)).
$$

$\beta_n<\Omega_n$ 时，有 $\beta_{n+1}<\theta_{\Omega_n}^n<\Omega_{n+1}$。所以 $F$ 是一个内部合法输入。取 (4) 中对应 $h,F$ 的 $u$。它固定每个 $\beta_n$，从而固定 $k$ 和 $d\circ F$ 的每一项。因 $k<L$，$u\in Q_L$ 必须固定

$$
 m_k(d\circ F)=d(m_h(F))=e(m_h(F)).
$$

右边正是 $u$ 的临界点，矛盾。交换 $d,e$ 即知，对 $\Omega_0$ 以下的每个位置，所有许可轨迹的输出由 $\lambda$ 以下的轨迹唯一决定。

## 7　最后的覆盖

在 $N$ 内对 $[\lambda,\Omega_0)$ 做[第 127 篇](127-one-closed-height.zh-CN.md)的贪心覆盖。每次选最小的未覆盖点 $a_\xi$，覆盖该点和所有许可轨迹在该点的输出。若选了 $\lambda$ 步，就有一条内部严格递增列。取外部回应 $t$，再要求它固定整条列。其临界点 $c<\lambda$，其在 $\Omega_*$ 的轨迹许可，故

$$
 a_{t(c)}=t(a_c)
$$

在第 $c$ 步已经被覆盖，不可能后来再被选中。故不足 $\lambda$ 步就覆盖了全部。

每一步的所有输出是 $\lambda^\lambda$ 的部分函数像，函数由许可轨迹集合与 $a_\xi$ 统一确定。这些轨迹输入、步骤编号以及初始 $\lambda$ 段均可用 $\lambda$ 的子集编码。因此 $N$ 内得到 $B_\lambda$ 到 $\Omega_0$ 的部分满射，矛盾。

最后，$\alpha<\lambda$ 时，封闭性已保证 $B_\alpha$ 的子集不能满射到 $\lambda$。也可直接在 $N$ 中用 Berkeley，要求临界点高过 $\alpha$ 的图固定该满射，于是每个输入都固定而值域内有被移动的临界点。对 $\alpha\ge\lambda$，只需 $B_\lambda\subseteq B_\alpha$。定理得证。

## 8　何处仍用到正模型

第一处是 (1) 给出一批**集合多**的候选限制，涵盖所有用于证明非空和打破贪心覆盖的自图。第二处是可以把整个递归在外面做完，而所有表又都在内部。无幂集的任意模型里，只知道每个必要的自图分别存在，未必能同时取得这样的集合，更不能默认对每一高度都能自行选一批。后续推广要解决的正是这两处。
