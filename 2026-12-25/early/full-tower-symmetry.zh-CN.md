# 全塔对称基数的反证检验

> [早期草稿](README.md) · 关于 ZF 中普通 Berkeley 的结论，以[后来的反证](https://github.com/hzyhhzy/large-cardinal-research/blob/dbd38d1d69f10c240b806e2f6db9d87e9e9def2d/berkeley/No-Berkeley.md)为准。

背景为无选择的二阶集合论，集合部分满足 ZF，允许带类参数分离、替代及初等类概括。以下在原候选公理下证明一个下降准则和一个同时逼近定理。尚未得到矛盾或相对一致性。

## 1　原候选

一个类谓词 $J(\xi,i,x,y)$ 编码 $j^\xi_i(x)=y$。层号 $\xi$ 和列号 $i$ 都遍历全体序数。$J_{<\xi}$ 将整个关系的第一坐标限制到 $\xi$ 以下。沿用[吸收塔定义](absorption-tower.zh-CN.md)，要求

$$
\begin{aligned}
j^\xi_i&:(V,\in,J_{<\xi})\longrightarrow(V,\in,J_{<\xi})\quad\text{初等},\\
\operatorname{crit}(j^\xi_i)&=\kappa_\xi>\xi,\qquad
\kappa_\xi<\kappa_\eta\quad(\xi<\eta),\\
j^\xi_i\circ j^\xi_t&=j^\xi_t\quad(i<t),\\
a^\xi_i&=j^\xi_i(\kappa_\xi),\qquad
a^\xi_{\kappa_\eta}=\kappa_\eta\quad(\xi<\eta).
\end{aligned}
$$

称 $\lambda>0$ 是共同终点，若 $\forall\xi<\lambda\ (a^\xi_\lambda=\lambda)$，记全体共同终点为 $A$。另给一个初等嵌入

$$
K:(V,\in,J)\longrightarrow(V,\in,J),\qquad
\Delta=\operatorname{crit}(K)\in A.
$$

$K$ 保持全部带层号的关系，不要求保持它自身。特别是

$$
K(j^\xi_i(x))=j^{K(\xi)}_{K(i)}(K(x)).
$$

以下称满足全部条件的 $(J,K)$ 为见证。涉及最小 $\Delta$ 的推论可统一理解为给定见证，另假设没有更小临界点的见证。明确的下降构造不需要对类作选择。

## 2　可以固定的高度

记 $\Delta_n=K^n(\Delta)$ 和 $L=\sup_{n<\omega}\Delta_n$。各 $\Delta_n$ 都在 $A$ 中，$K(L)=L$，而 $[\Delta,L)$ 上没有 $K$ 的不动点。后一断言由 $\Delta_n\le x<\Delta_{n+1}$ 推出 $K(x)\ge\Delta_{n+1}$ 得到。特别地，$K$ 搬动的第 $\Delta$ 层满足

$$
\Delta<\kappa_\Delta<\Delta_1,\qquad
K(\kappa_\Delta)=\kappa_{\Delta_1}>\Delta_1 .
$$

固定高度总可以取 $\theta=\kappa_L$。它大于 $L$，由 $J,L$ 定义，故被 $K$ 固定。对所有 $\eta<L$，均有 $a^\eta_\theta=\theta$。这并没有给出全塔在 $\theta$ 的截断，因为第 $L$ 层本身的临界点就等于 $\theta$。

对任何 $\theta$，定义封闭条件

$$
C(\theta)\iff \theta\text{ 为非零极限序数，且 }
\forall \xi,i<\theta\quad a^\xi_i<\theta.
$$

若 $C(\theta)$，则 $J$ 在 $V_\theta$ 上的限制确实给出一座内部全长塔。固定 $\xi,i<\theta$，对 $i<t<\theta$，$j^\xi_i$ 固定 $a^\xi_t$。这些高度在 $\theta$ 内共尾，且按包含形成带 $J_{<\xi}$ 的初等链。逐段限制后取并即可。初等链的证明见[前次文稿第 1 节](absorption-tower-obstruction.zh-CN.md)。这个论证只须 $j^\xi_i[\theta]\subseteq\theta$，不假定 $j^\xi_i(\theta)=\theta$。

若 $A$ 在 $L$ 以上有成员，取其中最小的 $\theta$。则 $K(\theta)=\theta$，且 $C(\theta)$，因为每行的跳跃值严格递增。把 $K,J$ 限制到 $V_\theta$ 就得到整个候选的集合模型。这里 $\theta$ 是临界点的初等像，具有保证带任意类参数替代的秩界性质，见[吸收塔定义第 3 节](absorption-tower.zh-CN.md)。一次截断本身没有给出无穷下降。

## 3　从一个局部见证压低全局临界点

记 $Q(\theta,d)$ 为集合语言公式，断言存在 $V_\theta$ 上的全长塔 $B$ 和保持全部 $B$ 的初等自嵌入 $k$，其临界点为 $d$，且 $d$ 是 $B$ 的共同终点。这里所有层号、列号均小于 $\theta$，各初等性由集合结构的满足关系检验。$B,k$ 不必是 $J,K$ 的限制。

**下降定理。** 若某个第零层跳跃高度 $\theta=a^0_t>\Delta$ 满足 $Q(\theta,\Delta)$，则全宇宙上有临界点为 $\kappa_0<\Delta$ 的新见证。

由于 $a^0_\Delta=\Delta$，有 $t>\Delta$。吸收式给出 $j^0_\Delta(\theta)=\theta$，又 $j^0_\Delta(\kappa_0)=\Delta$。由纯集合语言初等性拉回 $Q$ 即得 $Q(\theta,\kappa_0)$。

取局部见证 $(B_t,k_t)$。对 $u>t$ 使用[过渡映射](stationary-class-absorption.zh-CN.md)

$$
H^0_{tu}=\bigcup_\rho j^0_t(j^0_u\restriction V_\rho),\qquad
(B_u,k_u)=H^0_{tu}(B_t,k_t).
$$

过渡图的临界点为 $a^0_t$，将此点送到 $a^0_u$，并满足 $H^0_{uv}H^0_{tu}=H^0_{tv}$。过渡时，旧域内全部输入和输出逐点不变。各结构 $(V_{a^0_u},\in,B_u)$ 按包含构成初等链，因为相应的过渡图把整个谓词代码送到下一代码，在源域上却是恒等。对每个固定的较早层截断同理。故所有代码取并后，各层仍有要求的初等性，$\bigcup_u k_u$ 也保持整个新塔。每阶段都固定了参数 $\kappa_0$，所以新临界点和终点条件均保留。

**推论。** 若 $\Delta$ 最小，则

$$
\forall t>\Delta\ \neg Q(a^0_t,\Delta),
\qquad
\forall\theta>L\quad C(\theta)\Longrightarrow\theta\notin S_0,
\qquad S_0=\{t:a^0_t=t\}.
$$

第二式若失败，取最小反例。它由 $J,L$ 定义，故被 $K$ 固定，限制原见证后与第一式矛盾。实际上任何大于 $L$ 且满足 $C$ 的第零层跳跃值 $\theta=a^0_t$ 都有 $t=\theta$，否则 $t<\theta$ 违反封闭条件。特别地，最小情形必有 $\sup A=L$。$C$ 是闭无界类，但仍缺少 $S_0$ 与这个特定尾部闭无界类相交的证明。

## 4　固定同一高度和同一张图的逼近

固定 $\theta=\kappa_L$ 和 $k=K\restriction V_\theta$。对 $\eta<\Delta$，令 $X_\eta$ 为所有满足以下要求的集合代码 $B$。

1. $B$ 是 $V_\theta$ 上的全长塔。
2. $k:(V_\theta,\in,B)\to(V_\theta,\in,B)$ 初等。
3. $B_{<\eta}=J_{<\eta}\restriction V_\theta$，包括全部列和全部函数值。

**逼近定理。** 存在一个由给定见证唯一指定的序列 $(B_\eta)_{\eta<\Delta}$，满足 $B_\eta\in X_\eta$。此外 $K(B_\eta)=B_\eta$，这里是对集合代码施行全局 $K$。

首先 $U=\{Y\subseteq\Delta:\Delta\in K(Y)\}$ 为非主正规 $\Delta$ 完备超滤。由于 $K$ 保持 $J$，有 $K(A\cap\Delta)=A\cap K(\Delta)$，故 $A\cap\Delta\in U$，特别地在 $\Delta$ 内无界。对每个 $\eta$ 取 $\rho$ 为满足 $\eta<\rho<\Delta$ 的最小共同终点。令 $D=J\restriction V_\rho$ 为全部四个坐标限制到 $V_\rho$ 的代码。它在 $V_\rho$ 上是全长塔。

在第 $\eta$ 层，$\rho$ 和 $\theta$ 都是跳跃不动点，故可取

$$
B_\eta=H^\eta_{\rho\theta}(D).
$$

过渡图把 $\rho$ 送到 $\theta$，并对 $J_{<\eta}$ 初等，故 $B_\eta$ 为全长塔，且先前 $\eta$ 层与指定的原塔完全相同。由于 $D$ 的秩小于 $\Delta$，$K$ 固定 $D$。它也固定 $\eta,\rho,\theta$，而上述过渡值可从这几个参数及 $J$ 唯一地一阶定义。因此 $K(B_\eta)=B_\eta$。把带集合参数 $B_\eta$ 的初等性相对化到 $V_\theta$，即得条件 2。整个构造不需要从一族非空集合中另作选择。

实际上任给 $\gamma<\Delta$，还可以要求 $B_\eta$ 在 $V_\gamma$ 上与原塔所有层的限制相同，做法是取 $\rho>\max(\eta,\gamma)$。这是因为过渡映射逐点固定 $V_\rho$。

## 5　精确的极限障碍

这些 $X_\eta$ 递减，任意少于 $\Delta$ 个按序数编号的条件都可用一个 $B_\eta$ 同时满足。若 $\bigcap_{\eta<\Delta}X_\eta$ 有元素 $B$，则 $B$ 的前 $\Delta$ 层都包含原来的第 $\Delta$ 列，故 $Q(\theta,\Delta)$ 成立，下降定理适用。这里 $\theta=\kappa_L=a^0_{\kappa_L}$。

有一个更弱且精确的充分条件。设 $X=X_0$，令

$$
Y_\eta=\{B\in X:\forall\xi<\eta\quad a^\xi_\Delta(B)=\Delta\}.
$$

则 $X_\eta\subseteq Y_\eta$。$\bigcap_{\eta<\Delta}Y_\eta\ne\varnothing$ 恰好表示在固定的高度和固定的 $k$ 下可满足共同终点条件，已足够下降。

在最小情形，取 $b:\Delta\to X$ 为 $\eta\mapsto B_\eta$。把 $U$ 沿 $b$ 推前得到 $\Delta$ 完备超滤 $W$。每个 $X_\eta$ 和 $Y_\eta$ 都在 $W$ 中，但两族的全交均为空。定义

$$
r(B)=\min\{\xi<\Delta:a^\xi_\Delta(B)\ne\Delta\}.
$$

于是 $r(b(\eta))\ge\eta$。正规性只能迫使在测度一集上严格小于下标的函数取常值，这里方向恰好相反。

## 6　这组逼近的对角值必然失去原来的对称性

下面的反证不需要最小性。仍按第 4 节的原始取法，令 $\rho$ 是严格大于 $\eta$ 的第一个共同终点。$D$ 在自身高度内没有严格大于 $\eta$ 的共同终点，因为其内部判断完全等于 $A\cap\rho$。把这一集合语言事实沿 $H^\eta_{\rho\theta}$ 搬运，$\eta$ 不动，便得到

$$
A(B_\eta)\subseteq\eta+1.
$$

另一方面 $B_\eta$ 保留了前 $\eta$ 层，所以对 $0<\lambda\le\eta$，$\lambda$ 是它的共同终点当且仅当 $\lambda\in A$。于是有精确等式

$$
A(B_\eta)=A\cap(\eta+1).
$$

现在令 $b(\eta)=B_\eta$，取 $B^*=K(b)(\Delta)$。对上式的整个序列施行 $K$，使用 $K(\theta)=\theta$ 及 $K$ 对 $J$ 的初等性，可得

$$
A(B^*)=A\cap(\Delta+1),\qquad \max A(B^*)=\Delta.
$$

这一次前 $\Delta$ 层确实全部与指定的 $J$ 相同。然而“最大共同终点”在 $(V_\theta,\in,B^*)$ 中无参数可定义，任何保持该结构的初等自嵌入都必须固定 $\Delta$。所以原来的 $k$ **一定不保持** $B^*$，甚至换成任意临界点同为 $\Delta$ 的图也无济于事。实际保持 $B^*$ 的是 $K(k)$，其临界点 $K(\Delta)>\Delta$ 已不在 $A(B^*)$ 内。

还有更一般的限制。若改用任意 $\eta<\rho_\eta<\Delta$ 的共同终点作截断高度，写 $p(\eta)=\rho_\eta$，则对角值使用的源高度为 $\rho^*=K(p)(\Delta)$，满足 $\Delta<\rho^*<K(\Delta)$。若 $A\cap\rho^*$ 在 $\rho^*$ 内有界，取一个界 $\beta<\rho^*$。对角过渡图 $H^\Delta_{\rho^*\theta}$ 固定 $\beta$，故对角塔的全部共同终点仍以 $\beta$ 为界。它有共同终点 $\Delta$ 却没有 $K(\Delta)$，仍不可能由原图 $k$ 保持。因此走这条路线至少要在 $U$ 测度一的下标上取满足 $\sup(A\cap\rho_\eta)=\rho_\eta$ 的共同终点。这类点确实可取，因为 $A\cap\Delta$ 属于正规测度，其极限点集也属于该测度。是否足以解决相容性尚未证明。

因此当前反证可以集中在一个集合上的问题。能否利用过渡映射之间的额外相容性，找到一座由原来的 $k$ 保持、并使每层 $\xi<\Delta$ 的第 $\Delta$ 列都正确的塔？不同 $\eta$ 所用的过渡映射来自不同层，已有的复合公式只适用于同一层。
