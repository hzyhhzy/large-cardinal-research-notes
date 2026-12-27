# 在外层限制第二幂集后，向确定性模型传递整秩嵌入

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

这里给出 [15](15-reflection-cost.md) 中假设的一条条件性上界。输入是 ZFC 中自然定义的一个点类上的初等自嵌入，**本文不主张已知其一致性，也不主张它由 I0 推出**。在原 canonical 模型中可得测度和整秩嵌入。在 [08](08-all-games.md) 的下降模型中还能同时取得普遍弱准确定性。两个结论都用到关于典范模型的手稿及 [02](02-external-games.md) 中的树生产论证。

## 1. 点类

在 ZFC 中取不可达基数的极限 $\lambda$，$\operatorname{cf}\lambda=\omega$，记

$$
                            D=V_\lambda,\qquad X=V_{\lambda+1}.
$$

对任意严格递增、共尾的 $\rho:\omega\to\lambda$，令 $C_\rho$ 为 $D^\omega$ 中满足下列条件的序列

$$
        z_n\subseteq V_{\rho(n)},\qquad z_{n+1}\cap V_{\rho(n)}=z_n .
$$

这是离散字母乘积中的闭集，$q_\rho(z)=\bigcup_n z_n$ 将它一一映到 $X$。在 $X$ 上取基本开集由指定有界截段给出的拓扑，这也是同胚。

定义 $\Gamma_\lambda$ 为满足下述条件的全部 $A\subseteq X$。对每个上述 $\rho$，

$$
                 \widehat A_\rho=\{z\in C_\rho:q_\rho(z)\in A\}
$$

在 $D^\omega$ 上有普遍 Baire 的树表示。确切说，对每个给定的强迫大小界，可选取两棵以 $D$ 为第一坐标、序数为辅助坐标的树，投影分别为 $\widehat A_\rho$ 及其在 $D^\omega$ 中的补集，且在界内任意强迫扩张中仍投为互补。这里不要求在一个树对上同时处理一切大小界，也不对强迫后的新序列预先指定真值。关于非可数字母时的用语，参见 [02 第 4 步](02-external-games.md)。

有

$$
                         X\subseteq\Gamma_\lambda,\qquad
                         X\in\Gamma_\lambda.
$$

后一条因 $C_\rho$ 闭。前一条用到对每个 $A\subseteq D$，在有效链上，

$$
         q_\rho(z)\in A
             \ \Longleftrightarrow\
          \exists n\ (z_n\in A\ \land\ \forall m\ge n\ z_m=z_n).
$$

右边给出闭集的可数并。真假两向都可用见证自然数列做有限检查，且在强迫扩张中仍互补。故 $\Gamma_\lambda$ 是传递集。其最大序数为 $\lambda+1$，因为 $\lambda\subseteq D$、$\{\lambda\}$ 对应单个闭点，二者的并属于点类。更大序数均非 $X$ 的子集。于是 $\lambda,D,X$ 在 $(\Gamma_\lambda,\in)$ 中可定义。辨认 $D$ 的一个办法是要求有包含所测元素的传递集和其上严格保成员次序的序数值函数，值域有界于 $\lambda$ 以下。若元素属于 $D$，这样的证据可在 $D$ 内取得。$X$ 则是由 $D$ 的所有子集组成的那个元素。

当外层有足够大的 Woodin 基数时，这个点类严格小于 $\mathcal P(X)$。取一个以 $2$ 为字母的无确定性博弈，记其赢集为 $H$。ZFC 中可沿所有策略的良序，逐个为每个策略保留一条尚未使用的反例对局。固定 $\rho$ 并置

$$
                 A=\{\{\rho(n):x(n)=1\}:x\in H\}.
$$

若 $A\in\Gamma_\lambda$，用 $x\mapsto\langle\{\rho(i):i<n,\ x(i)=1\}:n<\omega\rangle$ 代入树，给 $H$ 得到同样的互补树。由 [Neeman, Corollaries 6.7、6.10](https://www.math.ucla.edu/~ineeman/detLR.pdf#page=54) 如 02 第 4 步即得确定性，矛盾。

## 2. 传递定理

设 $W$ 是外层 ZFC 宇宙中的传递内模型，包含全部序数，满足 ZF，对外层可数列封闭。记 $W_\alpha=W\cap V_\alpha$。假设

1. $W$ 中任意字母表上的对局集合在外层有第 1 节所说的互补树，按该字母表解释。
2. 对某不可达 $\delta$，$W$ 相对于外层有 $\delta$-逼近。这里的内部小集指空集及由 $W$ 内某个 $W_\xi$、$\xi<\delta$ 满射得到的集合。
3. 在 $X$ 中可用固定的低参数 $p$ 定义 $W_\lambda$。
4. 有初等嵌入

$$
             j:(\Gamma_\lambda,\in)\longrightarrow(\Gamma_\lambda,\in),
        \qquad \delta<\operatorname{crit}(j)<\lambda,\quad j(p)=p.
$$

则

$$
   k=j\upharpoonright W_{\lambda+2}\ \in W,\qquad
   W\models k:V_{\lambda+2}\longrightarrow V_{\lambda+2}
       \text{ 初等，临界点为 }\operatorname{crit}(j).                 \tag{1}
$$

所有下标 $\lambda+2$ 处的量词均覆盖 $W$ 的全秩。不要求 $j$ 在 $\Gamma_\lambda$ 对象之外另有高层延拓。

### 2.1. 第二幂集的元素都在点类里

记 $B=W_{\lambda+1}$，$T=W_{\lambda+2}$。取任意 $A\in T$，故 $A\subseteq B$。给定 $\rho$，有 $\rho\in W$，因 $W$ 包含序数且可数闭。在 $W$ 中以 $W_\lambda$ 为字母表形成

$$
        H_\rho=\{z\in (W_\lambda)^\omega:z\in C_\rho,\ \bigcup_nz_n\in A\}.
$$

局面的有界秩测试对 $W$ 绝对，$W$ 的可数闭性保证这里测了所有外部的 $W_\lambda$ 序列。对 $z\in C_\rho$，若 $q_\rho(z)\in A$，则 $q_\rho(z)\in W$，从而其所有有界截段 $z_n$ 属于 $W_\lambda$。因此 $\widehat A_\rho$ 恰是将 $H_\rho$ 在 $D^\omega$ 上向外补为假的结果。

对 $H_\rho$ 用条件 1。逐字母将 $D$ 中不在 $W_\lambda$ 的元素换为空集，并且正树上要求原字母在 $W_\lambda$，负树允许在某一位出现不合格字母。这是用固定映射代入及并、交一个开闭条件的可数并或交，全过程可在任意扩张中解释，保留互补性。于是

$$
                                  T\subseteq\Gamma_\lambda.         \tag{2}
$$

尤其 $B\in\Gamma_\lambda$。

### 2.2. 点类中能辨认这个第二幂集

在 $X$ 中先由 $p$ 定义 $W_\lambda$，再在 $\Gamma_\lambda$ 中辨认

$$
      B=\{b\subseteq W_\lambda:
             \forall\alpha<\lambda\ (b\cap V_\alpha\in W_\lambda)\}.
$$

从右到左用 $W$ 对共尾可数多个截段的序列封闭。这里 $b\subseteq W_\lambda$ 保证 $b\in X$。由定义和条件 4，$j(W_\lambda)=W_\lambda$、$j(B)=B$。

给 $A\in\Gamma_\lambda$，有

$$
\begin{split}
 A\in T\quad\Longleftrightarrow\quad &
    A\subseteq B\quad\text{且对每个 }\xi<\delta\\
 &\text{及每个在 }W\text{ 中的 }f:W_\xi\to B,
                     \quad f^{-1}[A]\in W_\lambda.                 \tag{3}
\end{split}
$$

正向是分离，逆向用 $\delta$-逼近。对任一内部小测试集 $u$ 先截到 $u\cap B$，如非空仍是内部小集。取相应满射 $f$，由 $A\cap u=f[f^{-1}[A]]$ 得 $A\cap u\in W$。

(3) 右端完全可在 $(\Gamma_\lambda,\in)$ 中表述。给定 $\xi$，以 $b\in B$ 编码 $f$，规则为

$$
             f(z)=\{w\in W_\lambda:(z,w)\in b\},
                            \qquad z\in W_\xi .
$$

每个这样的 $b$ 都在 $W$ 中解出某个 $f$，无需标记空值。反过来每个 $f$ 在 $W$ 中由所有相应有序对的集合编码，此集合是 $W_\lambda$ 的子集。检验给定 $y\in B$ 是否为某个 $f(z)$，只需逐项检查上述等式。$f^{-1}[A]\in W_\lambda$ 写成有 $u\in W_\lambda$ 逐项满足相应的成员等价即可。完全无需在 $\Gamma_\lambda$ 中拥有高秩的函数图。

由 (2)、(3)，$T$ 是 $\Gamma_\lambda$ 中由固定参数定义的子结构，故 $k=j|T$ 是 $T$ 的初等自嵌入。此处只对公式作相对化，并没有断言 $T\in\Gamma_\lambda$。

### 2.3. 把整个映射送进 $W$

$k$ 的图由 $W$ 的元素组成。对任一内部小测试集，取其有序对部分的第一坐标投影，与 $T$ 相交，得 $u\subseteq T$。若非空，在 $W$ 中取满射 $f:W_\xi\to u$，$\xi<\delta$。现在需要的是比 (3) 高一层的编码。

用标记配对把 $z\in W_\xi$ 和 $b\in B$ 编成

$$
                  [z,b]=\{(0,z)\}\cup\{(1,w):w\in b\}\in B.
$$

在 $W$ 中形成

$$
                      a=\{[z,b]: z\in W_\xi,\ b\in f(z)\}\in T .
$$

已有 $j(a)\in T$。$j$ 固定 $W_\xi$ 及其每个成员，因为临界点以上才开始移动序数，且每个低秩的幂集都在域中。由 $T$ 上的初等性，对每个 $z\in W_\xi$，

$$
                      j(f(z))=\{b\in B:[z,b]\in j(a)\}.
$$

这个等式是在 $T$ 里传递逐点截面定义得到的，允许右端出现不在 $j[B]$ 中的元素。在 $W$ 中由 $f,j(a)$ 恢复 $k|u$。于是图在原测试集上的交属于 $W$。再用 $\delta$-逼近得 $k\in W$。集合满足关系的绝对性给出 (1)。

## 3. 两个应用

### 3.1. 整个 canonical 模型

假设外层 ZFC、有真类多个超紧基数，及 $\delta<\eta$ 两个 extendible 基数。取手稿中的 $N$。若在第 1 节的某个 $\lambda$ 有第 2 节的嵌入，且临界点大于 $\eta+\omega$，则

$$
 N\models\mathrm{ZF}+\mathrm{DC}+\mathrm{AD}_{\mathbb R}
       +\text{“}\omega_1\text{ 超紧”}
       +\text{“存在如 (1) 的嵌入”}.
$$

这里 $\omega_1$ 超紧采用每个集合上有正规细可数完备超滤子的表述。相关确定性和测度依手稿第 2 节，互补树依 [02](02-external-games.md)。覆盖和逼近由手稿 Theorem 3.7。在低不可达高度上截断这两项性质，用 [10 第 4 节](10-cover.md) 的论证。对任一不可达 $\xi\in(\eta,\lambda)$，在 $V_\xi$ 中 $N_\xi$ 是高度 $\xi$、截到 $V_\eta$ 为 $N_\eta$、具有这两项性质的唯一传递 ZF 模型。准确地说，模型本身作为 $V_\xi$ 的子集在外层量化，性质是相对于 $V_\xi$ 的。唯一性可用 [16 第 3 节](16-choiceless-descent.md) 的直接证明，$\eta$ 的 extendibility 在外层使用，不要求 $V_\xi$ 内知道它。

故在 $V_\lambda$ 中由 $p=(\delta,\eta,N_\eta)$ 定义这些模型并取并，得到 $N_\lambda$。每个被测模型及性质只涉及有界秩。于是条件 3 成立，临界点保证 $p$ 被固定。此应用使用外层全高度的 $N$。不需要假定它截到 $\lambda$ 与在 $V_\lambda$ 内另算的 canonical 模型相同。

### 3.2. 同时具有普遍弱准确定性的下降模型

假设外层 ZFC、$\theta$ 为 Vopěnka 基数，并在 $V_\theta$ 中有无界多个临界点，它们各自见证某个 $\lambda$ 处的第 2 节嵌入。这里 $\lambda$ 可随见证而变，$\Gamma_\lambda$ 与互补树均在 $V_\theta$ 计算。

按 [08](08-all-games.md) 在高度 $\theta$ 取得满足普遍弱准确定性的 $W=M_t$，选取 [10](10-cover.md) 中一个合用的 $\delta$，再在 $V_\theta$ 中选更大的 extendible 基数 $\eta$。由 $W\subseteq M_1=N^{V_\theta}$ 和 [02](02-external-games.md)，$W$ 中所有对局集合在 $V_\theta$ 中有相应的互补树。$W$ 在 $V_\theta$ 中可数闭，且具有 $\delta$-覆盖和逼近。按 3.1 的证明，对所有大于 $\eta+\omega$ 的临界点可用同样固定的低参数 $p=(\delta,\eta,W_\eta)$。在 $W$ 中得到真类多个临界点，给出相应高度的 (1)。因此同一传递模型满足

$$
 \mathrm{ZF}+\mathrm{DC}+\mathrm{AD}_{\mathbb R}
    +\text{普遍弱准确定性}
    +\text{真类多个 extendible}
    +\text{真类多个整秩 } V_{\lambda+2}\text{ 自嵌入高度}.
$$

最后一项要求临界点小于相应的 $\lambda$。若外层只给一个临界点但足够高，本论证也给一个相应的整秩嵌入。

## 4. 剩余的一致性问题

传递本身只用到了 (2) 和 (3)。因而允许把外层点类换成任何传递的 $\Delta$，满足

$$
 T\subseteq\Delta\subseteq\mathcal P(X),\qquad X\in\Delta,
$$

并要求 $j:(\Delta,\in,X)\to(\Delta,\in,X)$ 初等、临界点和低参数满足同样的条件。此时 $V_\lambda$ 可在 $X$ 中用最大序数辨认。第 1 节的好处是定义点类时不必预先知道 $W$。代价是对整个点类的初等性可能比仅在 $T$ 上的初等性强得多。由 I0 在 $L(X)$ 中有一个嵌入，不能直接推出它处理 $\Gamma_\lambda$ 的全部成员。特别是 [14](14-measure-sharp.md) 已经说明 $W$ 的 $T$ 中有相对于 $B$ 的 sharp 代码，而 $L(B)$ 自己不含它。
