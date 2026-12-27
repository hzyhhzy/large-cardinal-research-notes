# 44　共同支撑与逐层分歧可在同一批真图中反复进行

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

[43](43-cofinal-normalized-forks.zh-CN.md) 第一节的上确界表可以换成整张低处关系表。由此把 [34](34-simultaneous-kernel.zh-CN.md) 的删除办法移到同时有高图支撑的真图族。本篇的可保留参数先在选族之前给定，不声称所有动态高参数都可以保留。

## 一　只记录足够恢复各层的序数

在 b 以下采用 43 的 $\mathcal N_g$，仍允许该篇所列的附加要求。对其中每张 $\ell$ 定义

$$
          v(\ell)=\langle \ell(s_{j+1}^\beta):j<\omega\rangle,\qquad
          T_g=\{v(\ell):\ell\in\mathcal N_g\}.
$$

若有候选，则 $T_g\subseteq K_g^\omega$。无候选取空集。这些序数就是 $p_\ell=\ell(P_b)$ 依次取得的标准漏点，因为 $\beta$ 处可用 i 或任意更晚的图开始种子递归。每个 $T_g$ 都在 $V_b$，故整张 $g\mapsto T_g$ 的函数图可编码到 $V_b$ 的一个子集，纵使计算 $\mathcal N_g$ 本身需要更高参数。

对两张同 g 候选，若 $v(\ell),v(\ell')$ 在 n 以前相同，则

$$
                         \ell|B_n^\beta=\ell'|B_n^\beta .
\tag{1}
$$

事实上 $x=i(f)(s_n^\beta)$ 时，$\ell(x)=i(f)(\ell(s_n^\beta))$，因 $\ell$ 固定 $P_b(f)$。对 $n=0$，所用的像种子就是共同的 g。因而只保留 n 个序数，也同时保留全部较早种子测度和这整座低处闭包上的作用。

## 二　同一地面族的每一层均可继续分歧

**定理。** D 几乎所有 $g<b$ 都有非空 $\mathcal A_g\subseteq\mathcal N_g$，使每个 $\ell\in\mathcal A_g$ 和每个 $n<\omega$ 均满足

$$
       \sup\{\ell'(s_{n+1}^\beta):\ell'\in\mathcal A_g,\
                  \ell'|B_n^\beta=\ell|B_n^\beta\}=K_g .
\tag{2}
$$

对固定 g，在 $T_g$ 上递减删除。若当前集合中的 v 对某个 n，所有与 v 在 n 以前相同的成员的第 n 项在 $K_g$ 有界，就删除 v。极限取交，直至稳定。该过程及稳定集均可在 $V_b$ 内计算，因为 $T_g\in V_b$ 且 b 封闭。记稳定集为 $C_g$。

由 [41 第四节](41-capturing-prescribed-classes.zh-CN.md)，在 D 几乎所有 g 处可选 $\ell\in\mathcal N_g$，另外把第一节的整张函数图收进 $M_\ell$。此时

$$
             T_g\in H_0,\quad
             H_n=\{p_\ell(f)(s_n^g): f:g\to V_g\},\qquad
             s_n^g=\ell(s_n^\beta).
$$

因为捕获的函数在 g 处的值是 $p_\ell$ 对其 g 截段在 g 处的求值。又 $H_0\subseteq H_n$，且 $v(\ell)|n\in H_n$，由 [旧稿 25](../../2026-12-25/obstructions/25-canonical-regular-ladder.zh-CN.md) 的初段性和复合表示可见。每个 $H_n$ 在 $V_b$ 中对其有限参数的唯一定义封闭，并有

$$
                        H_n\cap K_g=s_{n+1}^g .
$$

假如 $v(\ell)$ 在某个阶段因 n 被删，取第一次使这个固定 n、固定前缀的上确界低于 $K_g$ 的阶段。该阶段及上确界在 $H_n$ 中，因为这里只用 $T_g,g,n$ 和固定前缀作为参数。故这个上确界严格低于 $s_{n+1}^g$。此时 $v(\ell)$ 仍在，却已有读数 $s_{n+1}^g$，矛盾。因此 $C_g$ 非空。取所有 $\ell\in\mathcal N_g$ 且 $v(\ell)\in C_g$ 的成员，利用 (1) 即得 (2)。

## 三　指定 b、d 的结果

如 43 第二节，沿 r 在 b 处取值。对任给 $Y\subseteq V_b$ 得一批 $V_\Gamma$ 上的地面真图 z，均有

$$
\begin{gathered}
      \operatorname{crit}(z)=\beta,\qquad z(\beta)=b,\qquad
      z|V_{\beta+1}=P_b,\qquad p_z=z(P_d),\\
      p_z(Y)=r(Y),\qquad z(P_d(X))=P_d(X)\quad(X\subseteq V_\beta).
\end{gathered}
$$

这一批图对每一成员、每个 n 满足 (2) 的 b 版本。更高处仍有 43 的整族初等图，共同临界点 b，首跳共尾于 d，逐一固定 $p_z[V_{b+1}]$，并同时受指定的 $r(E_j)$ 支撑。可要求更高图把 $r(D)$ 本身当作对象固定。地面谓词 Y 可一次编码一整族截面，高图不因在族内反复作有限多次分歧而损失高度。

本篇没有断言原来的 $i|V_\Gamma$ 在这批图内。所得非空稳定集允许以某个 z 的当前前缀为起点，不能擅自把该前缀指定成原来 i 的全部低阶种子。
