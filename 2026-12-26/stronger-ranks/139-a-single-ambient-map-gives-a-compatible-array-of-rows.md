# 139　把一次支撑检验放到一张环境自图上

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

[108](108-one-row-and-one-extra-level.md) 从 [12](12-return-of-the-jump-set.md) 的一次响应得到了 $\mathsf{Row}$。此处保留那一次响应中的一张环境自图，舍去其余高图。单个见证就给一整片首尾可接的 $\mathsf{Row}$，且每层使用同一张测度接收入图和发出后续图。下篇再把它们放到同一个极限模型中。

## 一　条件

设 $\Lambda$ 封闭，$j:V_\Lambda\prec V_\Lambda$ 临界点为 $d$，记

$$
              b=j(d),\qquad D=\{Y\subseteq d:d\in j(Y)\}.
$$

要求在 $V_b$ 上有一族 $H$ 的初等自图，共同临界点为 $d$，满足 [07](07-stationary-equations.md) 两式。写 $S$ 为首跳集。唯一的相容条件为

$$
          S\in j(D),\qquad
          h^+(j(X))=j(X)\qquad(h\in H,\ X\subseteq V_d).               \tag{1}
$$

这里 $h^+$ 是对 $V_b$ 上谓词的自然延长。由 107，(1) 也就是

$$
                   \mathsf{Row}(d,b,H,j\restriction V_{d+2}).
$$

以下简写 $\mathsf{Row}^{j}$。它没有要求 $H$ 的成员延长为 $\Lambda$ 上的图，也没有把 $j$ 放进任何待检验的图族。

在 12 的响应中，取满足 (R) 的成员 $j$，再取任一更晚的 $k$。令 $\Lambda=k(d)$，$b=j(d)$。因 $j(\Lambda)=\Lambda$，限制到 $V_\Lambda$ 后仍是全高自图。取 $H$ 为更早的图在 $V_b$ 上的限制，即有 (1)。所以

$$
         R(\Theta)\ \Longrightarrow\
         V_\Theta\models\mathrm{ZF}+\text{“有无界多个 }d
                             \text{ 见证 }\mathsf{Row}^{j}\text{”}.    \tag{2}
$$

标记 club 的论证同 12。外部还可得平稳性，即对 $\Theta$ 中任意一个 club 都能取到这样的 $d$。在内部只说这些 $d$ 无界，或把某个指定 club 作展开谓词。

## 二　同一张图的有限尾段

令 $j_0=j,\ j_{i+1}=j_i\cdot j_i$，记

$$
      d_i=j^i(d),\quad D_i=j^i(D),\quad H_i=j^i(H),\quad
                         S_i=j^i(S).
$$

每个 $j_i$ 是 $V_\Lambda$ 的初等自图，临界点 $d_i$。在有界段上有

$$
        j_i\cdot j_k=j_{k+1},\qquad
        j_i j_k=j_{k+1}j_i\qquad(i\le k).
$$

第一式从 $i=k$ 用左分配律归纳，第二式由应用定义。若 $x$ 为 $d,D,H,S$ 中任一项，$k\ge i$，则
$j_i(j^k(x))=j^{k+1}(x)$，可沿 $j^i$ 将有界求值等式搬运得到。因此 $j_i$ 和 $H_i$ 也满足 (1)。余下只用有界集合与图。

对 $i\le k$ 令

$$
                 p_{i,k}=j_{k-1}\circ\cdots\circ j_i,
                 \qquad p_{i,i}=\mathrm{id}.
$$

对 $i<k$ 置

$$
 \begin{aligned}
       H_{i,k}&=p_{i+1,k}(H_i),\qquad S_{i,k}=p_{i+1,k}(S_i),\\
       q_{i,k}&=p_{i,k}\restriction V_{d_i+2}.
 \end{aligned}
$$

便有

$$
    \boxed{\qquad
       \mathsf{Row}(d_i,d_k,H_{i,k},q_{i,k}),\qquad
          q_{i,k}(D_i)=D_k,\qquad S_{i,k}\in D_k .
             \qquad}                                                  \tag{3}
$$

确实 $p_{i+1,k}$ 逐点固定 $V_{d_i+2}$。把第 $i$ 行的 $\mathsf{Row}$ 沿它搬运，原来低图经搬运后正是复合图的限制。这里和下文每个条目都可同时保留更长的映射，例如

$$
        p_{i,k}\restriction V_{d_{i+r}}:
             V_{d_{i+r}}\prec V_{d_{k+r}}\qquad(0<r<\omega).
$$

这些长图的低截段在 (3) 中使用，高段把
$\langle d_{i+m},D_{i+m},H_{i+m},S_{i+m}:m<\omega\rangle$
逐项送到从 $k$ 开始的尾列，当然仅取在相应定义域内的参数。

## 三　每个三角形都兼容，两列图在最右端交换

若 $i<k<\ell$，则

$$
 \begin{gathered}
     q_{i,\ell}=q_{k,\ell}\circ q_{i,k},\qquad
     H_{i,\ell}=q_{k,\ell}(H_{i,k}),\\
     d_k\in S_{i,\ell},\qquad
     \{v\restriction V_{d_k}:v\in H_{i,\ell},\
                              v(d_i)<d_k\}=H_{i,k}.                    \tag{4}
 \end{gathered}
$$

前两式由定义。第三式因 $S_{i,k}\in D_k=U_{q_{k,\ell}}$。第四式的理由同 [79 第二节](79-no-return-of-an-entire-member.md)。每个 $u\in H_{i,k}$ 由 $p_{k,\ell}(u)$ 延长。反过来，给 $v$ 如所述，在 $S_{i,k}$ 中取一个更大的跳点 $a>v(d_i)$。此时 $v\restriction V_a\in V_{d_k}$。沿 $p_{k,\ell}$ 拉回，找到一张 $u\in H_{i,k}$ 有此截段。用 [09](09-external-coding.md) 的同族截段唯一性，即得 $v=p_{k,\ell}(u)$。特别

$$
                H_{i,\ell}^{\,<d_k}=p_{k,\ell}[H_{i,k}]
$$

是逐项像，等式不只比较有界截段。

此外每个 $t\in H_{k,\ell}$ 保持所有 $q_{k,\ell}(X)$ 作谓词，$X\subseteq V_{d_k}$。令 $X=u$ 是 $H_{i,k}$ 的任一图，得到

$$
              t\cdot v=v,\qquad t\circ v=v\circ t
          \qquad(t\in H_{k,\ell},\ v\in H_{i,\ell}^{\,<d_k}).           \tag{5}
$$

故三角形中间的 $d_k$ 同时是上行的真实首跳、下行的共同临界点。所有较早图的**整张图**被下行固定。对无界多个高度的应用验证，只用 (1) 与 09 的低秩编码即可。

式 (4) 在正好首跳到 $d_k$ 处没有指定图的身份。它并不说 $p_{i,k}$ 限制到某个共同固定高度后就是该纤维里的成员。对所有 $u\in H_{i,\ell}$ 跳到 $d_k$，确有

$$
               u\restriction V_{d_i+1}=q_{i,k}\restriction V_{d_i+1}.
$$

这是 107 的截段对应及 (4)。没有由此得出 $u(D_i)=D_k$，故不能借此把 (4) 改写成 12 的成员返回。

## 四　沿同一支撑反射所有固定长度与一整列

写 $T=(d_i,D_i,H_i,j_i\restriction V_{d_i+2}:i<\omega)$，
$\Delta=\sup_i d_i$。二者都在 $V_\Lambda$，$j(\Delta)=\Delta$，$j(T)$ 是去掉首项的尾列。令 $\Gamma<\Lambda$ 为任意大于 $\Delta+\omega$ 且被 $j$ 固定的极限高度。这样的 $\Gamma$ 在 $\Lambda$ 中无界。

考虑 $b<d$ 满足以下性质。能在 $T$ 前增添一项 $(b,B,G,q)$ 得 $T'$，且有一张初等自图
$r:V_\Gamma\prec V_\Gamma$，临界点为 $b$，使

$$
        r(T')=T,\qquad r(b)=d,\qquad q=r\restriction V_{b+2},
        \qquad \mathsf{Row}(b,d,G,q),\qquad q(B)=D,\quad U_q=B.         \tag{6}
$$

这样的 $b$ 的集合属于 $D$。沿 $j$ 搬运定义，在种子 $d$ 上可用 $T$ 作增添后的序列，$j\restriction V_\Gamma$ 作见证。由于 $\Gamma$ 不动，见证高度正好合适。还可增加一列
$t_i=j_i\restriction V_{\Delta+\omega}$ 到参数 $T$ 的各项，规定首项新增的 $t=r\restriction V_{\Delta+\omega}$。于是

$$
                 t\cdot t=t_0,\qquad t\cdot t_i=t_{i+1}.
$$

这里各图固定 $\Delta$ 及其上有限层，应用可读为逐个有界秩截段的并。要求 $\Gamma>\Delta+\omega$ 且为极限，足以容纳整张低图和表。

形式上 $j\restriction V_\Gamma$ 的图本身在 $V_\Lambda$ 中，所以 (6) 只是一阶的有界秩检验。甚至可以一次使同一 $b,B,G,q,t$ 在无界多个这样的 $\Gamma$ 上有延长。把谓词改为“对任意 $\gamma$ 存在 $\Gamma>\gamma$ 及如上的 $r$”并在种子处使用所有固定 $\Gamma$。这不产生一张在全高上兼容的 $r$。

(6) 只在前端增加一项。没有假设新项自己仍带同样的加项性质。若对每个新增项都要求同一非空类内可再次前推，取该类的最小首临界点就已矛盾。这里也没有以依赖选择产生一条倒退无穷链。

因此 $\mathsf{Row}^{j}$ 在 $V_\Lambda$ 中不仅给出 $\mathsf{Row}$ 和 [137](137-one-extra-type-and-a-transitive-model-hierarchy.md) 的全部下界，还给出了 $D$ 几乎处处的相容入图。此处相对上界为 (2)，没有得到独立的相容性证明。
