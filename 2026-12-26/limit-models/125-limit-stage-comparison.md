# 同一起点扩张、保极限参数时，所有极限步有相同序数图

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

在 [123](123-same-iteration-fixed-sets.md) 之外，作以下附加假设。设

$$
      N=N_J=N_U,\qquad U(X_*)=X_*,\qquad U(k)=k,
$$

其中 $X_*,k$ 是 $J$ 的首次极限参数，第二个保持条件用 $k$ 的低图等价表达。$J,U$ 均为非平凡原始真见证。在各自的内部迭代上，写

$$
   N_\rho^j,\quad q_{\rho,\tau}^j,\quad
   \Theta_\rho^j=q_{0,\rho}^j(\Theta),\quad
   X_\rho^j=q_{0,\rho}^j(X),\quad
   Y_\rho^j=q_{0,\rho}^j(V_\lambda),\quad j\in\{J,U\}.
$$

**定理。** 对每个 $\xi$ 有初等比较

$$
 H_\xi:N_{\omega\cdot\xi}^U\longrightarrow N_{\omega\cdot\xi}^J,
 \qquad H_0=\mathrm{id},\qquad
 H_\eta q_{\omega\cdot\xi,\omega\cdot\eta}^U
       =q_{\omega\cdot\xi,\omega\cdot\eta}^J H_\xi
            \quad(\xi\le\eta).                                    \tag{1}
$$

设 $\rho=\omega\cdot\xi$。则

$$
 \begin{split}
     &\Theta_\rho^U=\Theta_\rho^J=\Theta_\rho,\qquad
      H_\xi|(\Theta_\rho+1)=\mathrm{id},\\
     &Y_\rho^U=Y_\rho^J,\quad X_\rho^U\subseteq X_\rho^J,\quad
                  H_\xi|X_\rho^U=\mathrm{id},\\
     &q_{0,\rho}^U|(\Theta+1)=q_{0,\rho}^J|(\Theta+1).
 \end{split}                                                       \tag{2}
$$

这里 $\omega\cdot\xi$ 恰好取遍零和所有非零极限序数。特别在 $\rho\ge\Theta$ 后不把新的 $\Theta_\rho$ 预设成初始的 $\Theta$。

## 1　单个 $\omega$ 段

有一个用给定两图及内部迭代统一定义的初等映射

$$
        h:N_\omega^U\longrightarrow N_\omega^J,\qquad
         h q_{0,\omega}^U=q_{0,\omega}^J,\qquad
          h|(\Theta+1)=\mathrm{id}.                              \tag{3}
$$

确实 [25 式 (2)](25-iterated-comparison.md) 给出到 $P[\widehat I_0(U)]$ 的比较，且在 $N_U$ 上满足合成等式。由于 $N_U=N$，其相对像 $P[\widehat I_0(U)]$ 就是 $N_\omega^J$。这给出全模型的式子。由 [30](30-stationary-generation.md) 的固定点等式，两个迭代的第一个极限序数图在 $\Theta$ 以下相同。此时 [27 §1](27-incomparable-grounds.md) 末尾给出 $h|\Theta$ 恒等。该段证明对一般满足本稿假设的 $U$ 适用。两次迭代都把 $\Theta$ 送到 $\Theta$，所以还固定端点。

使用 (3) 时只需其在任意给定集合上的作用图，这是进到共同迭代模型以后也可作的内部构造。具体地，25 中第 $m$ 阶段的图是把 $J$ 的整段首次极限运算沿 $U$ 的 $m$ 次提升取像，再用末端直极限的有限阶段代表求值。这里不需同时选择一类映射。

## 2　后继块

设 $H_\xi$ 已得，令 $\rho=\omega\cdot\xi$。在 $N_\rho^J$ 中写

$$
                   j=q_{0,\rho}^J(J),\qquad u=q_{0,\rho}^J(U).
$$

同扩张及保参数条件都由初等性传递。在此模型内自 $u$ 出发先取一段 $\omega$ 步，记为
$\widetilde q:N_\rho^J\to\widetilde N$。由 (3) 的同一构造，有

$$
          h_\xi:\widetilde N\longrightarrow N_{\rho+\omega}^J,
      \qquad h_\xi\widetilde q=q_{\rho,\rho+\omega}^J,
      \qquad h_\xi|(\Theta_\rho+1)=\mathrm{id}.
$$

若要避免把全类陈述当成一个可搬运的公式，对任一固定公式的初等性和每个给定集合的运算分别应用 $q_{0,\rho}^J$ 即可。

另一方面 $H_\xi(q_{0,\rho}^U(U))=u$。源侧的下一段目标 $N_{\rho+\omega}^U$ 是 $N_\rho^U$ 里从该参数内部定义的类。故 $H_\xi$ 限制到这个类给出

$$
        H'_\xi:N_{\rho+\omega}^U\to\widetilde N,\qquad
           H'_\xi q_{\rho,\rho+\omega}^U=\widetilde q H_\xi .
$$

初等性来自相对化。于是 $H_{\xi+1}=h_\xi H'_\xi$ 正好满足 (1)。两个模型各自的 $\Theta_\rho$ 在一段 $\omega$ 步下都不变，故 (2) 第一行也传递。此处不能只在首个极限模型上把 $H_1$ 反复普通复合，下一次使用的 $u,j$ 是当前模型里的参数。

## 3　极限块

若 $\eta$ 是非零极限，$\omega\cdot\xi\ (\xi<\eta)$ 在 $\omega\cdot\eta$ 共尾。对任一来自这些阶段的代表，按 (1) 右边给值。归纳的相容性保证良定义，有限多个参数总可放在同一较早模型内比较，故该图初等。

令 $\sigma=\omega\cdot\eta$。由 (1) 得 $H_\eta(\Theta_\sigma^U)=\Theta_\sigma^J$。反向给任意 $\alpha<\Theta_\sigma^J$，取较早的 $\rho=\omega\cdot\xi$，使 $\alpha=q_{\rho,\sigma}^J(\beta)$，则 $\beta<\Theta_\rho$。按归纳 $H_\xi(\beta)=\beta$，所以 $\alpha$ 已在 $H_\eta[\Theta_\sigma^U]$。由两序数间满序同构必恒等，得到 (2) 第一行。

上述递归需要真类图时也可统一用有限项执行。具体地，$H_\xi$ 在任一项上的值由 (1) 的起点情形、求值以及各个有限位置种子在其所属块末的像决定。各块起点的 $H_\xi$ 在下一块种子上只将定义参数送到相应的 $u$，再用本块的 $h_\xi$ 即给出种子在块末的像。这些种子图由块号及 $J,U$ 内部定义，每个给定的长度仅使用集合多个块。因而在任一截止长度处，上述按块构造都可用 118 的有限代表定义其作用，不必调用带类参数的超限递归原则。

## 4　低秩和序数子集

由 (1)、(2) 第一行即得 (2) 最后一行。取起点一个双射 $e:\lambda\to V_\lambda$。其在两边的像分别枚举 $Y_\rho^U,Y_\rho^J$。
$H_\xi$ 把前一枚举送到后一枚举，而且固定所有下标。因此在两个传递秩段之间给出满隶属同构，两个秩段相同且逐点固定。对源侧 $X_\rho^U$ 的每个成员，它是这个共同秩段的一个子集，故也被逐点固定，得 (2) 第二行。相同计算给出

$$
        \mathcal P(\Theta_\rho)^{N_\rho^U}
                        \subseteq\mathcal P(\Theta_\rho)^{N_\rho^J}.
$$

两边的序数表在转移时也相同。若 $\rho\le\sigma$ 均为零或极限，(1) 与各端点的固定性给

$$
           q_{\rho,\sigma}^U|(\Theta_\rho+1)
                   =q_{\rho,\sigma}^J|(\Theta_\rho+1).
$$

若还知道 $J$ 反过来也保持 $U$ 的首次极限参数，则两次应用得到每个这样的 $\rho$ 上 $X_\rho^U=X_\rho^J$。两边的扩张也相同，因为各自的生成见证可用 $\Theta_\rho$ 上的序数图及低码恢复。单向时不能删去这个额外前提，[27](27-incomparable-grounds.md) 在 $\rho=\omega$ 即有真包含。
