# 稀疏迭代与子列中间模型

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

用 [03](03-prikry-presentation.md) 的显式强迫与 [04](04-intermediate-models.md) 的交并计算。以下 $M_A$ 在 $A\subseteq\omega$ 无限时表示相应子列的中间模型。写 $j_n:M\to M$ 为有限阶段的 shift，$N=M[J]$，$k=j_\omega$，$G=P[k]$。不假定全体 $j_n$ 的序数作用都在 $M$ 中。

**主要结论。** 对每个严格递增 $f:\omega\to\omega$，令 $A=\operatorname{ran}f$，则有初等映射

$$
   \Pi_f:M\to M_A,\qquad
   \Pi_f(\lambda)=\lambda,\qquad
   \Pi_f(\vec x)=\vec x_A,\qquad
   \Pi_f(\kappa_n)=\kappa_{f(n)} .
$$

这些映射满足 $\Pi_f\circ\Pi_g=\Pi_{f\circ g}$。如果 $f$ 不恒等，临界点是 $\kappa_b$，其中 $b=\min(\omega\setminus A)$。每个模型 $M_A$ 都满足 $V=L(V_{\lambda+1})$，而且是从 $M$ 开始仅在遗漏位置 $n\notin A$ 使用 $j_n$、在保留位置取恒等的直极限。

## 1. 有限跳号

令 $\sigma_n$ 为跳过 $n$ 的递增枚举。下列事实来自 [Schlutzenberg 引理 4.1、定理 4.2 证明的 Claims 7–8 及引理 6.4](https://arxiv.org/pdf/2006.01077)。

* $j_n$ 固定 $X_*,k\restriction\Theta,i_*$，故保持 $G$ 及其上由这些参数定义的 Prikry 强迫，限制到 $G$ 是初等自嵌入。$G$ 的每个元素被所有充分晚的 $j_n$ 固定。
* $j_n(x_m)=x_{\sigma_n(m)}$。若 $m<n$，则 $x_m\in\operatorname{ran}I_{m+1}$，由 Claim 8 固定。若 $m\ge n$，则 $j_n(i_m)=i_{m+1}$，而 $I_{m+1}\restriction X$ 是从 $i_{m+1}$ 统一计算低秩直极限得到的，故被送到 $I_{m+2}\restriction X$。代入 $x_m=I_{m+1}(i_m)$ 即可。
* 对 $n\le m$ 有 $j_n\circ j_m=j_{m+1}\circ j_n$。对需要的任意单个参数，取引理 4.1 中足够大的共同不变 hull $H_s$。$j_m\restriction H_s$ 由其低秩图 $i_m$ 及固定下标 $s$ 唯一确定，故 $j_n$ 把它送到 $j_{m+1}\restriction H_s$。这里 $j_n(i_m)=i_{m+1}$ 可以从 $j_n(i_n)=i_{n+1}$ 出发，逐次应用自应用递推。

若 $f$ 只漏有限多个 $b_0<\cdots<b_{r-1}$，则

$$
 J_f=j_{b_{r-1}}\circ\cdots\circ j_{b_0}.
$$

它把 $\vec x$ 送到 $\vec x_A$，并把 $\kappa_n$ 送到 $\kappa_{f(n)}$。有限情形满足 $J_f\circ J_g=J_{f\circ g}$，因为 $\sigma_n\circ\sigma_m=\sigma_{m+1}\circ\sigma_n$ 对 $n\le m$ 成立，且以上嵌入满足同样关系。具体可把一个新左因子 $\sigma_n$ 依次推过所有下标至少为 $n$ 的原左因子，它们的下标加一，得到按漏项排序的标准形。逐个处理左侧各因子即可。

## 2. 在旧模型上逐点稳定

对 $z\in G$，选 $r$ 使所有 $j_n$ 在 $n\ge r$ 时固定 $z$。则有限跳号的 $J_f(z)$ 只依赖 $f\restriction r$。事实上令 $u$ 为把这个前缀按连续整数继续枚举的函数，$f=u\circ v$，其中 $v$ 固定前 $r$ 位。$v$ 所漏项均不小于 $r$，故 $J_v(z)=z$。

于是任意严格递增 $f$ 都给出在 $G$ 上的映射 $K_f$，即取任意足够长前缀的有限跳号延拓所给出的稳定值。对有限参数可同时按一个前缀计算，故 $K_f:G\to G$ 初等。并且

$$
  K_f\circ K_g=K_{f\circ g}.
$$

确实可先在 $z$ 处稳定 $g$ 及 $f\circ g$ 所需的前缀，再在 $K_g(z)$ 处稳定 $f$ 并覆盖这些前缀的 $g$-像。

## 3. 沿泛型提升

记经过 $\vec x$ 和 $\vec x_A$ 的滤子为 $H,H_A$。对任意 $p\in H$，

$$
  K_f(p)\in H_A .
$$

这是因为任意足够长前缀的有限跳号延拓 $u$ 都满足 $J_u(p)=K_f(p)$，且该条件经过 $\vec x_{\operatorname{ran}u}$。对每个给定的序列位置，可以要求前缀覆盖它，故 stem 和所有尾集要求对 $\vec x_A$ 都成立。

由此定义

$$
  \Pi_f(\tau_H)=K_f(\tau)_{H_A}\qquad (\tau\in G)
$$

得到良定义的初等嵌入 $M\to M_A$，因为每个为真的断言有 $H$ 中的条件强迫它，再用 $K_f$ 搬到 $H_A$ 中的条件即可。这也表明 $H$ 被送到 $H_A$，而 $K_f$ 是 $\Pi_f$ 在 $G$ 上的限制。$\Pi_f(\lambda)=\lambda$ 且 $M_A\models V=L(V_{\lambda+1})$ 随即成立。

若 $B=\operatorname{ran}g$，则 $\Pi_f$ 把 $H_B$ 送到 $H_{f[B]}$，因为 $B\subseteq\omega$ 被固定。把在 $H_B$ 处的名字求值搬运，得到 $\Pi_f\circ\Pi_g=\Pi_{f\circ g}$。临界点及临界点列上的作用可以直接用第 2 节在序数上的稳定值计算。有限跳号时提升结果就是 $J_f$，因为两者在 $G$ 上相同且都把 $H$ 送到 $H_A$。

## 4. 直极限

令 $f_n$ 枚举 $A\cup n$。则 $M_{A\cup n}=M_A$，且

$$
 \Pi_{f_n}=
 \begin{cases}
   \Pi_{f_{n+1}}\circ j_n & n\notin A,\\
   \Pi_{f_{n+1}} & n\in A.
 \end{cases}
$$

又有

$$
  M_A=\bigcup_{n<\omega}\operatorname{ran}\Pi_{f_n}.
$$

因为给定 $z=\tau(\vec x_A)$ 且 $\tau\in G$，选 $n$ 充分大使 $K_{f_n}(\tau)=\tau$。按 $f_n^{-1}[A]$ 抽取原序列并在该子列上求 $\tau$ 的值，所得元素在 $\Pi_{f_n}$ 下的像就是 $z$。因此 $M_A$ 确为上述稀疏系统的传递直极限。整个论证对无限保留集 $A$ 成立，不能把 $A$ 取空，后者回到升高 $\lambda$ 的完整极限迭代。

## 5. 序数像上的精确界限

若 $A$ 余无限，对 $\gamma<\Theta$ 令 $R_f(\gamma)=\Pi_f\,''\gamma$。该集合及相应限制图均属于 $M$，因为在 $N$ 中可用有限跳号的逐点稳定计算序数作用，且 $\Pi_f(\gamma)<\Theta$，$N$ 与 $M$ 在 $\Theta$ 以下各有界序数关系上一致。则

$$
   z\in M,\quad z\subseteq R_f(\gamma)
   \quad\Longrightarrow\quad
   \bigl(z\in M_A\ \Longleftrightarrow\ |z|^M<\lambda\bigr).
$$

首先，$R_f(\gamma)$ 包含在每个 $\Pi_{f_n}$ 的值域中，因为 $f$ 可经 $f_n$ 分解。当 $|z|^M<\lambda$ 时取 $n$ 使 $\operatorname{crit}(\Pi_{f_n})>|z|^M$，沿受限逆映射拉回一个短枚举后再用 $\Pi_{f_n}$ 搬运，可得 $z\in M_A$。这些逆像序数都小于 $\Theta$，而所用有界限制图在 $M$ 中。

若 $z\in M_A$ 且序型至少为 $\lambda$，可先取最初 $\lambda$ 项。由第 4 节对充分大的 $n$，有 $z=\Pi_{f_n}(w)$。$z$ 的递增枚举 $h$ 也在值域中，定义域为 $\lambda$。令 $b$ 为 $\Pi_{f_n}$ 的临界点，则 $b<\lambda$，但 $h(b)\in z$ 又在 $\Pi_{f_n}$ 值域中。按 $h$ 的唯一逆像计算便得 $b$ 在值域中，矛盾。

特别 $R_f(\lambda)\subseteq\lambda$ 的大小是 $\lambda$，其中任何大小小于 $\lambda$ 的子集都在 $M_A$ 中，但不含 $M_A$ 的任何 $\lambda$ 块。$R_f(\lambda)$ 上的每个可数序列也在 $M_A$，因可搬运短序列本身。所以 $({}^\omega\lambda)^{M_A}$ 在 $M$ 里包含 $({}^\omega R_f(\lambda))^M$ 这整个满分支子空间，尽管 $M_A$ 严格小于 $M$。这解释了直接用完美集性质排除此种中间模型的困难。没有推出 I0 矛盾。
