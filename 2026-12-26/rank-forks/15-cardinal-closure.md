# 15　第二次最终常值与基数大小

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

本篇在 [14](14-exact-tail-recovery.md) 的 $S$ 里计算。其 $\theta$ 是强不可达基数，$T(\theta)=V_\theta^S$。有传递模型

$$
       T(\theta)=P_0\supsetneq P_1\supsetneq\cdots\supsetneq P,
$$

以及初等映射 $L_n:P_n\to P_{n+1}$，其直接极限为 $P$，初始图是 $i:T(\theta)\to P$。记 $l_n=L_n\restriction P$，用同一符号表示其在序数上的作用。序数都低于 $\theta$。本篇的大小、正则性若未特别标明，均按 $S$ 计算。

## 1　再取一次最终常值

记各层的直接极限映射为 $D_n:P_n\to P$，$D_0=i$。由 [13 (4)](13-internal-shifts.md)，对每个 $\gamma<\theta$ 有最终固定性 $l_n(\gamma)=\gamma$。故可在 $S$ 中定义

$$
        i'(\gamma)=D_n(\gamma)\quad(n\text{ 充分晚}).
$$

对 $P$ 的成员同样可定义。它在序数上严格递增，并满足

$$
 \boxed{ |i'(\gamma)|^S=|\gamma|^S,\qquad
          i'(i(\gamma))=i(i(\gamma)). } \tag{1}
$$

第一式对无限 $\gamma$ 是因为 $i'(\gamma)$ 以下的每个序数都在某个充分晚的层低于 $\gamma$，故 $\omega\times\gamma$ 可部分满射到 $i'(\gamma)$。另一方向由不减性。有限情形直接成立。第二式因为 $i(\gamma)$ 从一开始就被所有 $l_n$ 固定。

还可识别 $i'$ 的来源。在原来的 $V_Z$ 内，取 [14 §3](14-exact-tail-recovery.md) 的 $\kappa$ 高系统而只看序数作用，其最终常值序数像就是 $I\restriction\kappa$，从第 1 层开始所有 $q_m$ 固定 $\kappa$，且 $I(\kappa)=\kappa$。沿 $J$ 搬运，

$$
          i'\restriction\theta=J(I\restriction\kappa).
$$

特别这张序数图在 $U=J(T(\theta))$ 中，因为 $I\restriction\kappa\in T(\theta)$。$P=U\cap V_\theta$。但 (1) 中的第一个大小等式是在 $S$ 中证明的，不能无条件读作 $U$ 的基数等式。

若 $\lambda<\theta$ 是不可数基数，$\sup i'[\lambda]=\lambda$。若还满足 $\operatorname{cf}^S(\lambda)>\omega$，则 $i'(\lambda)=\lambda$。前者直接用 (1)，后者对 $\xi<i'(\lambda)$ 看从充分晚的层起的可数条代表，全部在 $\lambda$ 以下，由某个 $\gamma<\lambda$ 严格界住，故 $\xi<i'(\gamma)<\lambda$。

## 2　原图对基数的作用

对每个无限基数 $\mu<\theta$，置

$$
         h(\mu)=|i(\mu)|^S.
$$

若 $\alpha<\theta$，有 $|i(\alpha)|^S=h(|\alpha|^S)$，只须将原来的双射沿 $i$ 取像，再用 $P\subseteq T(\theta)$。于是 (1) 给出

$$
      \mu\le h(\mu),\qquad h(h(\mu))=h(\mu).
$$

$h$ 也非降。并且

$$
         \boxed{ h(\mu)=\mu\quad\Longleftrightarrow\quad
                  i((\mu^+)^S)=(\mu^+)^S .} \tag{2}
$$

反向由严格递增立即得到。正向中 $i(\mu)<(\mu^+)^S$，且 $(\mu^+)^S$ 也必为 $P$ 的基数。于是 $i((\mu^+)^S)$ 是 $P$ 里 $i(\mu)$ 的后继基数，至多为 $(\mu^+)^S$，结合不减性得等号。特别地，在任意高处都能取到 $i$ 固定的后继基数，只要用 $h(\mu)$ 代入 (2)。

也可从第一张图直接计算 $h$。令 $g(\mu)=|L_0(\mu)|^S$，则

$$
        h(\mu)=\sup_{n<\omega}g^n(\mu).
$$

由 $l_r\circ l_s=l_{s+1}\circ l_r$ 对 $r\le s$ 成立，第 0 层的 $\mu$ 在第 $n$ 层的代表恰为 $l_0^n(\mu)$。于是 $i(\mu)$ 以下的序数被这些代表的前段的可数并覆盖，每个这样的前段又能单射到 $i(\mu)$。在 $S$ 中可用选择公理计算可数并的大小。用 $L_0$ 搬运双射可得 $|l_0^n(\mu)|^S=g^n(\mu)$。

## 3　不动点和封闭点

由 [13 (4)](13-internal-shifts.md) 在序数上有 $\operatorname{Fix}(l_0)=i[\theta]$。对不可数基数 $\lambda$，若 $\operatorname{cf}^S(\lambda)>\omega$，则

$$
       l_0(\lambda)=\lambda\quad\Longleftrightarrow\quad
       i(\lambda)=\lambda .
$$

若 $l_0$ 固定 $\lambda$，它在 $i$ 的像中，所以 $i(\lambda)=i'(\lambda)=\lambda$。反向由 $l_0\circ i=i$。对任意 $\xi<\theta$，$l_0(\xi)\le i(\xi)$，因为 $i(\xi)$ 本身为 $l_0$ 的不动点。故在前述同一条件下还有

$$
      l_0[\lambda]\subseteq\lambda
          \quad\Longleftrightarrow\quad i[\lambda]\subseteq\lambda .
$$

只需证明正向。对每个无限基数 $\mu<\lambda$，所有 $l_0^n(\mu)$ 低于 $\lambda$，它们的大小也在 $\lambda$ 中有共同严格上界。由第 2 节的可数上确界公式，$h(\mu)<\lambda$。因而 $\xi<\lambda$ 时 $i(\xi)<\lambda$。

这些结论并未给出 $U$ 中逐点支配 $l_0$ 或 $i$ 的 $\theta\to\theta$ 函数。事实上这种函数不可能存在。按 [09 §3](09-same-height.md) 在 $U$ 中把 $\theta$ 以下共尾性 $\omega$ 的点分成 $I(\delta)$ 个平稳集。考虑 $U$ 的初等自图 $J(q_1\restriction T(\theta))$。它固定 $\theta$，在 $\theta$ 以下作用为 $l_1$，临界点 $d_1<I(\delta)$。取 $I(\delta)$ 长分割的像中第 $d_1$ 项。若 $U$ 有函数支配 $l_0$，先单调化再迭代两次就能支配 $l_1$，因为

$$
      l_1(\xi)\le l_1(l_0(\xi))=l_0(l_0(\xi)).
$$

相应的极限封闭点 club 在 $U$ 中，会与该分割项相交。交点的共尾性在 $U$ 中为 $\omega$，故被这张图固定。这与 $d_1$ 不在序数像中矛盾。用 $I(\delta)$ 作长度在 $U$ 中合法，因为 $\theta=J(\kappa)$ 在 $U$ 中正则且 $I(\delta)<\theta$。
