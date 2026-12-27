# 29　真图在任一标准漏点分歧，保留整座低闭包而像秩共尾

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

这是**地面定理**。只需要 [21](21-all-predicates.zh-CN.md) 的第一条方程和首跳集无界，最后一节再用第二条方程。所用已有比较结论为 [旧稿 24](../../2026-12-25/obstructions/24-first-gap.zh-CN.md) 和 [旧稿 25](../../2026-12-25/obstructions/25-canonical-regular-ladder.zh-CN.md)。由首个种子转到任意有限步的建议来自固定方程分支。该分支 [55](../stronger-ranks/55-cofinal-true-extensions-at-a-fixed-target.md) 和 [56](../stronger-ranks/56-cofinal-realizations-at-the-full-height.md) 在不同假设下还保留了指定的支撑性质。

## 一　记号

固定 $i,c\in K$ 和另一个更高首跳 T，记

$$
       \beta<b=i(\beta)<C=c(\beta)<T<\lambda,\qquad r=i\cdot c.
$$

写 $P_b=i|V_{\beta+1}$，$P_C=c|V_{\beta+1}$。T 可预先取任意高。对 $t=\beta,b$ 分别用 $q_t=c,r$。记 $K_t$ 为 t 上全部 t 完备超滤的比较秩 $\rho_t$ 加一的上确界，秩按 [旧稿 63](../../2026-12-25/main/63-countable-test.zh-CN.md) 的整个比较类计算。

$$
 \begin{split}
    s_0^t&=t,\qquad D_j^t=\{X\subseteq t:s_j^t\in q_t(X)\},
       \qquad s_{j+1}^t=\rho_t(D_j^t),\\
    B_j^t&=\{q_t(f)(s_j^t):f:t\to V_t\}.
 \end{split}
$$

由 $i(P_C)=r|V_{b+1}$ 得 $i(s_j^\beta)=s_j^b$，$i(D_j^\beta)=D_j^b$ 及 $i(B_j^\beta)=B_j^b$。特别地 $D_0^\beta=U$，$D_0^b=i(U)$。

## 二　结论

任取 $n<\omega$ 与 $Y\subseteq V_b$。在以下全部地面初等自图 $z:V_T\to V_T$ 中，

$$
 \begin{gathered}
     \operatorname{crit}(z)=\beta,\qquad z(\beta)=b,\qquad
     z|B_n^\beta=i|B_n^\beta,\\
     z(P_C(X))=P_C(X)\qquad(X\subseteq V_\beta),\qquad
     z(P_C)(Y)=r(Y),
 \end{gathered}\tag{1}
$$

有

$$
          \boxed{\displaystyle
            \sup_z z(s_{n+1}^\beta)=\sup_z\rho_b(z(D_n^\beta))=K_b .} \tag{2}
$$

尤其可取 $z(s_{n+1}^\beta)>s_{n+1}^b$ 任意高。每张如此选取的 z 都与 i 在 $s_{n+1}^\beta$ 以下逐点相等，在 $[s_{n+1}^\beta,K_\beta)$ 的每个序数上不同，并有 $z|V_{\beta+1}=P_b$。

又令 $R=z\cdot(c|V_T)$。这是临界点 b、首跳 C 的地面初等自图，且

$$
        R(P_b)=P_C,\qquad R(Y)=r(Y),\qquad
        D_j^R=z(D_j^\beta) .
\tag{3}
$$

最后一式中对 R 用同一套种子递归。所以 $j<n$ 时 $D_j^R=D_j^b$，而第 n 项的秩仍在 $K_b$ 共尾。可同时指定 $Y$ 的所有截面，因而能给出由 $V_b$ 的任意子集索引的整族。这不是只固定有限多项的断言。

## 三　已有比较结论在这里适用

临界点 b 的向外图可用 r。另需一张足够高、固定 b、临界点低于 b 的自图。在 $V_\lambda$ 中问是否有 $V_{T+\omega}$ 上的初等自图，临界点为 $\beta$ 且固定 b。沿 r 搬运，$\beta,T$ 不变，b 变成 C。此时 $i|V_{T+\omega}$ 就是回答。故原问题有解。再把“某个更低临界点的图固定该点”的存在断言沿 i 拉回，得到在 $\beta$ 处所需的低图，仍可用同一个 T。

因此旧稿 24、25 的假设均满足。对 $t=\beta,b$ 有

$$
      V_{t+1}\subseteq B_n^t,\qquad
      B_n^t\cap K_t=s_{n+1}^t,\qquad
      \sup_{j<\omega}s_j^t=K_t . \tag{4}
$$

特别地 $K_\beta<b$，$K_b<C$，因为作为 $\beta$ 处向外图也可以使用 i。又 $D_j^t\in B_n^t$ 对所有 $j<n$ 成立，理由是其秩 $s_{j+1}^t$ 已在该闭包内，用一项 $t$ 的子集和同层隔离即可读出测度本身。

对 $f:\beta\to V_\beta$，有 $i(f)=c(f)\cap V_b$，由 i 固定 $c(f)$ 即得。因此

$$
             x_f=c(f)(s_n^\beta)=i(f)(s_n^\beta)\in V_b.
$$

索引 f 所在的集合处在 b 以下的有界秩。由 b 的封闭性，$B_n^\beta$ 本身也属于 $V_b$。

## 四　连整张限制图都能以一个种子读出

先允许较高值，写

$$
        \mathcal H_n=\{r(w)(s_n^b):w\in V_\lambda,\
                                  w\text{ 是定义域为 b 的函数}\}.
$$

它包含 r 的所有值，且对 $V_\lambda$ 中由有限多个已有参数作的唯一定义封闭。证明只需用同一公式在每个 t 处计算唯一值，不唯一时填空，再沿 r 搬运。$V_\lambda$ 的替代保证所需函数在其中。又有

$$
                         \mathcal H_n\cap V_C=B_n^b. \tag{5}
$$

若 $r(w)(s_n^b)\in V_C$，在低处将不在 $V_b$ 的输出改成空集，搬运后在 $s_n^b$ 处不改变原值。

关键为

$$
                              i|B_n^\beta\in\mathcal H_n.
\tag{6}
$$

沿用第三节的 $x_f$。由 i 固定 $c(f)$，有

$$
              i(x_f)=c(f)(s_n^b)=r(i(f))(s_n^b).
$$

在 t 处一次写入所有有序对 $(x_f,i(f)(t))$。因为全部 f 构成的域及 $x_f$ 都被 r 逐点固定，沿 r 搬运在 $s_n^b$ 处得到的关系恰是整张 $i|B_n^\beta$。低处同一 $x_f$ 的不同表示在 t 处不必先取得相同读数，这里用的是关系。

其余所需参数也在 $\mathcal H_n$ 中。$C=r(b)$，$T=r(T)$，$P_C=r(P_b)$，$Y\in V_{b+1}$，目标值 $r(Y)$ 也是 r 的值。若原族保留一个给定谓词 A，则 $A\cap V_T$ 被 r 固定，可以同时要求 z 在该展开结构中初等。

## 五　上确界与无再合

在 $V_\lambda$ 内用上述参数定义满足 (1) 的全部 z。这族含 $i|V_T$。$s_{n+1}^\beta$ 在 $V_b$ 内，故也是可用参数。设

$$
                         \mu=\sup_z z(s_{n+1}^\beta).
$$

由 (6) 及封闭性，$\mu\in\mathcal H_n$。每张 z 都把 $K_\beta$ 送到 $K_b$，且 $z(s_{n+1}^\beta)=\rho_b(z(D_n^\beta))$。所以若 $\mu<K_b$，由 (5)、(4) 就有 $\mu<s_{n+1}^b$，与 i 的值已是 $s_{n+1}^b$ 矛盾。这证明 (2)。

现在设 $s_{n+1}^\beta<\alpha<K_\beta$，假设 $i(\alpha)=z(\alpha)$。从 $\alpha,\beta$ 求不低于 $\alpha$ 的最早已实现比较秩。取一张该层的 $\beta$ 完备超滤 W，用旧稿 25 第一节的同层隔离，存在 $A\subseteq\beta$ 使它在这一层唯一包含 A。两图在 A 上相同，故 $i(W)=z(W)$。因为 $\operatorname{otp}({}^\beta\beta/W)\ge\rho_\beta(W)\ge\alpha$，可取 $f:\beta\to\beta$，使其在该商中的序号为 $s_{n+1}^\beta$。两图也在 f 上相同，故在这个序号上相同，矛盾。这给出无再合。

式 (3) 中 $R|V_{b+1}=z(P_C)$，所以沿 z 搬运 $P_C$ 的种子递归即得 $D_j^R=z(D_j^\beta)$。对 $X\subseteq V_\beta$，由 $z(X)=P_b(X)$ 及 (1) 得 $R(P_b(X))=z(P_C(X))=P_C(X)$，而 R 逐点固定 $V_{\beta+1}$，故 $R(P_b)=P_C$。

一次要求 Y 编码任一由 $V_b$ 的子集索引的地面类族，具体用 $(x,y)\in Y$ 表示 $y\in Y_x$。R 与 r 均逐点固定 $x\in V_b$，所以对 Y 的一致自动给出所有截面的同时一致。

## 六　带上原族中的旧图

若还满足第二条方程，任选有限多个 $a<i$ 的旧图，甚至可取任一由 $I\in V_b$ 索引的已给定旧图族。它们在 $V_T$ 上的限制逐张被 r 固定，所以整族亦可作 $\mathcal H_n$ 参数。

可在 (1) 中另要求存在 $y:V_T\to V_T$，临界点 $\beta$，$y|V_{\beta+1}=P_C$，使这些旧图连同 z、y 共同满足两条方程。这一要求仍可由已有参数定义，且 $z=i|V_T,y=c|V_T$ 合格。故 (2) 不变。此时可改用 $R=z\cdot y$，式 (3) 仍成立，而且 $R\cdot a=a$ 对所指旧图均成立。因而每个 $F_a\cap b$ 都在同一张 $z(U)$ 中。

本节所保证的是存在这样的 y，及 y 在 $V_{\beta+1}$ 上的给定值。没有要求预定高图 $c|V_T$ 本身同时满足最后一组新增的整图方程。
