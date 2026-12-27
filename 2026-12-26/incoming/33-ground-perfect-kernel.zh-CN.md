# 33　任何指定一层都可首先出现新超滤，且有地面真图的无孤点子族

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

只用 [29](29-true-cofinal-forks.zh-CN.md) 的第一条方程和 S 无界。固定 $\beta<b<C<T$、i、c、$r=i\cdot c$ 及一个自然数 n。记 $Y_0\subseteq V_b$ 为任意事前指定的类。

## 一　地面的结论

令 $\mathcal Z$ 为 29 式 (1) 中对 $n,Y_0$ 的全部真图。对 $z\in\mathcal Z$ 写

$$
      P_z=z(P_C):V_{b+1}\longrightarrow V_{C+1},\qquad
      m(z)=z(s_{n+1}^\beta)=\rho_b(z(D_n^\beta)).
$$

它们都在同一个 $V_T$ 上给出真实现，$P_z$ 为 $z\cdot(c|V_T)$ 的限制。由 29，前 n 张标准种子超滤都固定为给定的 $D_j^b$，$j<n$。第 n 个种子位置仍为 $s_n^b$。

**定理。** 有一族 $\mathcal Z^*\subseteq\mathcal Z$，含 $i|V_T$，使得对任意 $z\in\mathcal Z^*$ 及任意 $Y\subseteq V_b$，

$$
       \boxed{\displaystyle
             \sup\{m(z'):z'\in\mathcal Z^*,\
                             P_{z'}(Y)=P_z(Y)\}=K_b .}
\tag{1}
$$

这里 z 本身可已经是改变过第 n 项的任何留下的真图。本式允许重复对新的 z 使用，而非每次回到同一原图。可按 [29 第五节](29-true-cofinal-forks.zh-CN.md) 的截面编码，令 Y 同时表示任一由 $V_b$ 的子集索引的地面类族。

## 二　证明

取 $\mathcal Z_0=\mathcal Z$。在后继步，从 $\mathcal Z_\alpha$ 中删除那些 z，使存在一个 Y，令 (1) 左侧以 $\mathcal Z_\alpha$ 计算时严格小于 $K_b$。极限取交，直到稳定，所得记为 $\mathcal Z^*$。整个递归是 $V_\lambda$ 中的集合构造。

反设 $i|V_T$ 在从 $\alpha$ 到 $\alpha+1$ 时第一次被删除。取一次见证该删除的 Y，则 $P_i(Y)=r(Y)$。令 $\gamma$ 为使

$$
       \mu_\gamma=\sup\{m(z'):z'\in\mathcal Z_\gamma,\
                                      P_{z'}(Y)=r(Y)\}<K_b
$$

的最小阶段。它存在且 $\gamma\le\alpha$。这里没有假定原来的删除阶段 $\alpha$ 能由低参数定义。

用 29 第四节的 $\mathcal H_n$。确定整个递归的参数都在其中，尤其有整张 $i|B_n^\beta$、$Y_0,r(Y_0)$ 和 $P_C$。又 $Y,r(Y)\in\mathcal H_n$，所以 $\gamma,\mu_\gamma\in\mathcal H_n$。因此

$$
            \mu_\gamma\in\mathcal H_n\cap K_b=s_{n+1}^b .
$$

然而此时 $i|V_T$ 仍在 $\mathcal Z_\gamma$ 中，它的 m 值正好是 $s_{n+1}^b$。矛盾。稳定即给出 (1)。

若另有第二条方程，可从一开始加上 [29 第六节](29-true-cofinal-forks.zh-CN.md) 允许的旧图及共同见证 y。此时给出的真延伸改为 $z\cdot y$，其低段仍只由 $z,P_C$ 决定。同一删除过程完全适用。

## 三　以真图读数为条件

在 $\mathcal Z^*$ 上取形如

$$
            N(z,Y)=\{z'\in\mathcal Z^*:P_{z'}(Y)=P_z(Y)\}
$$

的非空邻域为条件，按包含缩小。有限个有共同点的邻域可用同一见证点和一个联合码细化。这里的无孤点指读数空间中的点没有孤点，不是说地面已经选出一棵有代表标记的完美二叉树。

对每个 $Y\subseteq V_b$，决定 $P_z(Y)$ 的条件稠密。从任一条件内取一张真图并把新 Y 加到原码即可。泛型滤子因而给出 $\Pi:(V_{b+1})^M\to(V_{C+1})^M$。共同有限读数均由一张真图见证，所以 $\Pi$ 全初等，临界点 b，$\Pi P_b=P_C$。前 n 张标准种子超滤等于地面的 $D_j^b$，因为真假可对每个 $X\subseteq b$ 在决定其读数的条件下检验。

第 n 项

$$
                 W=\{X\in\mathcal P(b)^M:s_n^b\in\Pi(X)\}
$$

不属于地面。给定任意地面候选 $W'$，由 (1) 每个邻域内都有真图 z 使 $z(D_n^\beta)\ne W'$。选一项 $X\subseteq b$ 区分这两张候选，在该邻域内进一步决定 $\Pi(X)=P_z(X)$ 即可将 $W'$ 永久排除。故排除每个地面候选的条件稠密。

对于任一地面 $I\subseteq V_b$ 与族 $(Y_x:x\in I)$，取一次决定联合码的条件。其内所有真图均满足

$$
              P_z(Y_x)=\Pi(Y_x)\qquad(x\in I)
$$

且其 m 值在 $K_b$ 共尾。所以该族的像既是地面集合，又有共尾高秩的真图同时实现。对于 $X$ 在 b 上的地面集合族，这也证明 W 的相应判断表属于地面。

## 四　与前文的关系

取 $n=0$ 就有一张新的、对地面正规且低秩索引完备的超滤。其正规性直接以 $\Pi$ 在 b 处求值证明，所有地面 $b\to b$ 函数的商也经 $[f]\mapsto\Pi(f)(b)$ 保序嵌入 C。若 $n>0$，本篇只对第 n 项断言新性和对地面 b 完备，未把较高种子也说成正规种子。

本文只使用真图邻域，未要求有 30 的同一条追加图列。[32](32-new-map-old-tests.zh-CN.md) 另外给出所有个别标准测试都来自地面而整图为新的情形。这里既未断言本力迫保留地面 b 的共尾性，也未假定它显式加入某条共尾首跳列。
