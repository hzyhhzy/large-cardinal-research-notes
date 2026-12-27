# 94　一种不同的比较，在任意极限层给出精确延长判据

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

采用[93](93-a-long-chain-with-one-external-cardinality.zh-CN.md) 的 $N_\xi,q_\xi,i_{\xi\eta}$，本篇 $\xi\le\eta<a$。各模型有共同的封闭 a。在 $N_\xi$ 内记全部 a 完备超滤为 $\mathscr U^\xi$，相应比较秩为 $\rho_\xi$，秩上界为 $K_\xi$。以下论证中，$\xi$ 到 $\lambda$ 的尾部迭代也可以从 $N_\xi$ 内开始计算。

## 一　另一种递归

构造映射 $T_{\xi\eta}$，作用在序数和 $\mathscr U^\xi$ 上。给定 x，从 $x_\xi=x$ 起作如下递归。

$$
  x_{\gamma+1}=x_\gamma,\qquad
  x_\lambda=\text{充分大 }\gamma<\lambda\text{ 时的共同值 }
                              i_{\gamma\lambda}(x_\gamma)
       \quad(\lambda\text{ 为极限}).
\tag{1}
$$

最后令 $T_{\xi\eta}(x)=x_\eta$。后继步可用恒等，因为这一步不改变底模型。关键在极限步，未预设普通图沿输入保持稳定。

给每个 x 配一个序数 $b_\gamma$。序数就用 $x_\gamma$ 自身，超滤用 $\rho_\gamma(x_\gamma)$。对每个 $\gamma\le\pi$ 有

$$
 \begin{gathered}
      i_{\gamma\pi}(b_\gamma)\ge b_\pi,\\
      i_{\gamma\pi}(b_\gamma)=b_\pi
              \quad\Longrightarrow\quad i_{\gamma\pi}(x_\gamma)=x_\pi .
 \end{gathered}
\tag{2}
$$

后继步用序数不减和[旧稿 63 第三节](../../2026-12-25/main/63-countable-test.zh-CN.md) 的严格移动。每个 $N_\gamma$ 都认可相应的比较引理及全部 a 完备超滤属于比较域这一事实，这是原阶结论沿 $i_{0\gamma}$ 搬运。对 $q_\gamma$ 的具体应用只需足够高的有界图段。

现设对 $\pi<\lambda$ 已证 (2)。则

$$
             \big(i_{\gamma\lambda}(b_\gamma):\xi\le\gamma<\lambda\big)
$$

不增，故最终恒定。在其恒定的尾段上，用 $i_{\pi\lambda}$ 的单射性回到任意 $\gamma\le\pi<\lambda$，由 (2) 知 $i_{\gamma\pi}(x_\gamma)=x_\pi$。因此 (1) 的极限值存在。极限层的 $b_\lambda$ 即上列的最终值。在任意给定的较早层，若搬到 $\lambda$ 得到的序数已等于此值，便可和尾段中的一层比较，再用 (2) 得到对象本身的等式。归纳完成。

由同一证明，对固定终点 $\eta$，所有后继步中出现

$$
                              q_\gamma(x_\gamma)\ne x_\gamma
$$

的只有有限多步。每一步都会使 $i_{\gamma\eta}(b_\gamma)$ 严格下降一次。

## 二　比较保持的公式

有 $T_{\xi\xi}=\mathrm{id}$，以及

$$
                   T_{\pi\eta}T_{\xi\pi}=T_{\xi\eta}.
\tag{3}
$$

因为从中途继续就满足同一个递归。更重要的是，对任意有限个序数及超滤参数 $\vec x$ 和任意一阶公式 $\varphi$，

$$
           N_\xi\models\varphi(\vec x)
       \quad\Longleftrightarrow\quad
           N_\eta\models\varphi(T_{\xi\eta}(\vec x)).
\tag{4}
$$

后继步模型完全相同。极限处对有限组参数取一层同时进入 (1) 的恒定尾段，沿真正的 $i_{\gamma\lambda}$ 搬运即可。尤其 $T_{\xi\eta}$ 在序数上严格递增，保留带参唯一定义的序数运算，且

$$
      T_{\xi\eta}(a)=a,\qquad T_{\xi\eta}(K_\xi)=K_\eta,\qquad
      \rho_\eta(T_{\xi\eta}(B))=T_{\xi\eta}(\rho_\xi(B)).
\tag{5}
$$

a 的固定还用到了原始各 $i_{\xi\eta}$ 固定 a。没有断言 T 在任意集合上都满足 (1)。

对任意 $E\in\mathscr U^\eta$ 和 $\beta<K_\xi$，

$$
 \rho_\eta(E)=T_{\xi\eta}(\beta)
 \quad\Longrightarrow\quad
 (\exists!B\in\mathscr U^\xi)\
       \big(\rho_\xi(B)=\beta\ \land\ E=T_{\xi\eta}(B)\big).
\tag{6}
$$

唯一性由 (4)。对存在性作归纳，后继步直接。若 $\eta$ 是极限，取足够大的 $\pi<\eta$，使 $E=i_{\pi\eta}(E')$，且
$T_{\xi\eta}(\beta)=i_{\pi\eta}(T_{\xi\pi}(\beta))$。于是 $\rho_\pi(E')=T_{\xi\pi}(\beta)$。从归纳取 B，令 $x_\gamma=T_{\xi\gamma}(B)$。由 (5) 和所取的 $\pi$，(2) 在 $\pi,\eta$ 两处取等，故 $E=i_{\pi\eta}(x_\pi)=x_\eta$。

## 三　含全部 club 时这就是实际的限制

若 $B\in\mathscr U^\xi$ 包含 $N_\xi$ 的全部 club，则

$$
                     \boxed{\quad T_{\xi\eta}(B)=B\cap N_\eta.\quad}
\tag{7}
$$

归纳到极限层 $\lambda$ 即可。先在 $N_\xi$ 内计算这段迭代。对每个 $\alpha<a$，$i_{\gamma\lambda}(\alpha)$ 随 $\gamma$ 不增，故最终恒定。因而对充分大的 $\gamma$ 和所有 $\gamma\le\mu<\pi<\lambda$，

$$
                         i_{\mu\pi}(\alpha)=\alpha .
$$

令 $X_\gamma$ 收集满足这一条的全部 $\alpha<a$。整个表在 $N_\xi$ 中，因为只计算一个集合长度的有界限制。由 $\bigcup_{\gamma<\lambda,\ \gamma\ge\xi}X_\gamma=a$ 和 $\lambda<a$，有某个 $X_\gamma\in B$。

取 $Y\in B$ 为 $X_\gamma$、其极限点集和 $N_\xi$ 中大于 $\lambda+\omega$ 的基数集的交。对任意 $\alpha\in Y$ 和 $\gamma\le\mu<\lambda$，

$$
                              i_{\mu\lambda}(\alpha)=\alpha .
\tag{8}
$$

的确，任一前驱可用某个较晚层 $\pi$ 上的 $\beta<\alpha$ 表示。在 $\beta$ 与 $\alpha$ 之间取 $\beta'\in X_\gamma$。此后 $\beta$ 的各层像都小于 $\beta'$，故该前驱的所有更小序数可在 $N_\xi$ 内用 $\lambda\times\beta'$ 编号。$\alpha$ 是该模型中的不可数基数，所以前驱严格小于 $\alpha$。这就给出 (8)。

给定 $Z\in\mathcal P^{N_\lambda}(a)$，在充分大的同一层 $\mu\ge\gamma$ 取

$$
       Z=i_{\mu\lambda}(Z'),\qquad
       T_{\xi\lambda}(B)=i_{\mu\lambda}(T_{\xi\mu}(B)).
$$

由 (8)，Z 与 $Z'$ 在 Y 上一致。因此

$$
   Z\in B\iff Z'\in B\iff Z'\in T_{\xi\mu}(B)
                          \iff Z\in T_{\xi\lambda}(B),
$$

其中第二个等价用归纳。这证明 (7)。

## 四　任意两层之间的结论

若 E 为 $N_\eta$ 内 a 上的正规测度，则以下条件等价。

* E 有一张 $N_\xi$ 内的正规测度延长。
* E 有一张 $N_\xi$ 内的 a 完备超滤延长，含该模型 a 上的全部 club。
* $\rho_\eta(E)\in T_{\xi\eta}[K_\xi]$。

这样的延长唯一。证明由 (4) 至 (7) 得出。若 $\rho_\eta(E)\ge K_\xi$，照[92 第三节](92-exact-extension-ranks-and-their-gaps.zh-CN.md) 的函数商比较，连 $N_\xi$ 中任意 a 完备超滤延长也不存在。

这个判据的关键是极限层的真实限制。单纯把各个相邻比较的唯一性串起来，无法保证经过无穷多层之后限制仍在目标模型中。
