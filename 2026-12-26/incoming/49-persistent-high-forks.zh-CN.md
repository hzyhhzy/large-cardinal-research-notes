# 49　每次保留有界段升高以后，仍能在同一族中重复两种分歧

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

本篇加强 [48](48-all-bounded-restrictions.zh-CN.md) 的量词。可以把所有回答都放在同一个非空集合中。关键有两点。其一，上方图族的资格用它对一个指定序数的作用表述，因而这项资格可沿应用一直保留。其二，删除过程的秩可远大于 b，比较这些秩的关系却只占 $V_b$ 的一个子集。

## 一　定理

沿用 [45](45-first-ordinal-with-unbounded-images.zh-CN.md) 的
$\beta<b<d<C<T<\Gamma$、$r=i\cdot k$ 及 $\lambda_b,\lambda_d$，只假设首个幂集方程和无界首跳集。预先指定 $Y\subseteq V_b$、有限组 $E_j\in\mathcal W_b$。有一个**非空集合** $\mathcal Z$，其中每个 z 都是 $V_\Gamma$ 上的初等自图，临界点 $\beta$、首跳 b，固定 $d,C,T$，且

$$
  z|V_{\beta+1}=P_b,\qquad z(P_d(X))=P_d(X),\qquad
  z(P_C(X))=P_C(X)\quad(X\subseteq V_\beta),\qquad
  p_z(Y)=r(Y),\quad p_z=z(P_d).
$$

令 $v(z)=\langle z(s_{n+1}^\beta):n<\omega\rangle$。对每个 $z\in\mathcal Z$ 都有

1. 任给 $n<\omega$，有

$$
 \sup\{z'(s_{n+1}^\beta):z'\in\mathcal Z,\ v(z')|n=v(z)|n\}=K_b.
\tag{1}
$$

其中所有 $z'$ 同时保留 $z|B_n^\beta$。
2. 任给 $\alpha<d$，有

$$
 \sup\{z'(\lambda_d):z'\in\mathcal Z,\
           v(z')=v(z),\ z'|V_\alpha=z|V_\alpha\}=K_d.
\tag{2}
$$

把 $z'(\lambda_d)$ 换成 $\rho_d(z'(k(U)))$ 仍成立。
3. z 自带一族 $V_\Gamma$ 上的初等自图 u，临界点 b，固定 $d,C,T$ 和 $P_d,P_C$ 两张图，逐点固定 $M_z=p_z[V_{b+1}]$，且 $F_u\cap d\in r(E_j)$ 对所有 j 成立。这族满足

$$
                  \sup_u u(b)=d,\qquad
                  \sup_u u(z(\lambda_d))=K_d.
\tag{3}
$$

因此任选有限多轮，按先前结果临时决定下一轮用 (1) 或 (2)、保留哪个输入段、要求超过哪个界，都可以留在同一族中。这里无需在无限长度的树中选一条分支。

## 二　用两项上确界定义可搬运的资格

先在 b 处证明。取 [43](43-cofinal-normalized-forks.zh-CN.md) 中的底层条件，包括 $\ell\in H$ 非恒等，$g=\ell(\beta)$，给定地面谓词 $A\in M_\ell$。将原来对全部 $h\in H$ 的响应要求换成**存在**满足 (3) 的 b 版本的图族 $\mathcal U$。也就是每个 $u\in\mathcal U$ 的临界点是 g，固定 $b,C,T,P_b,P_C$ 和 $M_\ell$ 的每个成员，$F_u\cap b\in E_j$，且

$$
                    \sup_u u(g)=b,\qquad
                    \sup_u u(\ell(\lambda_b))=K_b .
\tag{4}
$$

记这种候选的全体为 N。允许同时要求 [41](41-capturing-prescribed-classes.zh-CN.md) 的截面等价和 [42](42-truth-with-the-measure.zh-CN.md) 的真值正确性，此时也把对应的表列入 $M_\ell$ 的捕获要求。

原来的强候选都合格。取 $u=\ell\cdot h$，其中 $h\in H$ 非恒等。全部支撑条件见 41，$u(\ell(\lambda_b))=\ell(h(\lambda_b))$ 的共尾性见 45。这里应用在 $V_\Gamma$ 上作。具体地，各有界限制沿外层图搬运后相容，其并是共尾的 $\Delta_0$ 初等图，故初等。也可以先在更高首跳高度作 41 的归一化，把用于本节的图降到 $V_\Gamma$。前一论证中所用的共尾初等判据在此适用，因为封闭的 $\Gamma$ 使 $V_\Gamma$ 满足收集。对公式复杂度逐次归纳，把目标一侧的存在见证限制到某个像 $V_{j(\xi)}$ 内，使用有界量词不升高复杂度即可。

若 $\ell\in N$，取它的一张响应 $t\in\mathcal U$，令 $m=t\cdot\ell$。则

$$
 m(\beta)=t(g),\quad m(\lambda_b)=t(\ell(\lambda_b)),\quad
 p_m=t(p_\ell),\quad M_m=t(M_\ell)\supseteq M_\ell .
\tag{5}
$$

这里 t 固定 $\lambda_b$，因为逐项固定 $P_C(f)(b)$ 且 $\sigma<g$，见 [47 第二节](47-application-retains-the-whole-first-jump.zh-CN.md)。它固定 $\beta$、$P_b,P_C$ 及每个输入 $X\subseteq V_\beta$，故 $m\in H$。已有的真值和截面条件用已捕获的表搬运。

关键是 $m\in N$。取新响应族

$$
                           \{t\cdot u:u\in\mathcal U\}.
$$

每张新图的固定点集在 b 以下为 $t(F_u\cap b)$，仍属每个 $E_j$，因为 $F_t\cap b\in E_j$。其余固定要求由 $t(M_\ell)=M_m$ 等直接搬运。最后

$$
  (t\cdot u)(t(g))=t(u(g)),\qquad
  (t\cdot u)(m(\lambda_b))=t(u(\ell(\lambda_b))).
$$

两边所需的上确界分别为 b 和 $K_b$，因为 t 固定这两个端点，且序数像不减。由此 (4) 也完整保持。无需使用 $t(E_j)=E_j$，也不需要 t 的像包含全部可能的响应图。

## 三　把任意长的删除次序记录在低处

设

$$
       a_\alpha(\ell)=(\alpha,g,v(\ell),\ell|V_\alpha),\qquad
       S_\ell=\{a_\alpha(\ell):\alpha<b\}.
$$

每个记录都在 $V_b$，整张 $S_\ell$ 属于 $V_{b+1}$。在 (5) 的情形有

$$
              t(a_\alpha(\ell))=a_{t(\alpha)}(m),\qquad
              t(S_\ell)=S_m .
\tag{6}
$$

后一式使用 $t(\ell|V_b)=m|V_b$ 及 $t(b)=b$，不能只取 $t$ 的逐点像。

从 $N_0=N$ 开始递减。对记录 $a\in V_b$，若

$$
            \{u(\lambda_b):u\in N_\xi,\ a\in S_u\}
$$

在 $K_b$ 有界，称该记录在阶段 $\xi$ 失效。$N_{\xi+1}$ 删掉所有带有此类记录的成员，极限取交，最终稳定为 $N_\infty$。这在 ZF 中对集合递归即可，若一直严格递减则会给 $\mathcal P(N)$ 一条超过其 Hartogs 数的单射。

令 $R(a)$ 为记录首次失效的阶段，从未失效记为 $\infty$，排在所有序数之后。把以下数据编码为 $V_b$ 的一个子集 L。

* 记录永不失效的标志。
* 比较关系 $a\preccurlyeq a'\iff R(a)\le R(a')$。
* 对失效记录，首次失效时对应像集合严格低于 $s_j^b$ 的最小自然数 j。空集可取零。

不要求 $R(a)<b$。若 t 固定 L，则

$$
                  R(t(a))\ge R(a)
\tag{7}
$$

对所有失效记录成立。事实上 t 在这些记录的等价类上诱导一个良序到自身的保序嵌入，因而序数值不减。严格地说，所取序数值可能跳过若干阶段，但在它们组成的有序子集上不减已经足够。

对把 L 捕获进 $M_\ell$ 的 $\ell\in N$，必有 $\ell\in N_\infty$。否则令 $a\in S_\ell$ 为首次失效的记录之一，$\xi=R(a)$。对每张 $t\in\mathcal U$，t 固定 L。由 (6)，$t(a)$ 是 $S_m$ 中的最早失效记录之一。这里用到的是带比较关系的**整张**集合 $S_\ell$ 的像，因此 $S_m$ 内不在逐点像中的记录也不可能更早失效。根据 (7)，$m\in N_\xi$，更精确地有 $m\in N_{R(t(a))}$。于是 $m(\lambda_b)$ 严格低于 $s_j^b$，其中 j 是 L 在 a 处记录的同一个自然数。它与 t 无关，违背 (4)、(5)。

这证明所有额外捕获 L 的原始强候选都在 $N_\infty$。而对 $N_\infty$ 中每张图，按定义已经可在同一个集合内作 (2) 的 b 版本。

## 四　再保留低处每一项的分歧

对每个 $g<b$ 作表

$$
          T_g=\{v(\ell):\ell\in N_\infty,\ \ell(\beta)=g\}.
$$

用 41 同时捕获 L 和整张 $g\mapsto T_g$。对 $D=i(U)$ 几乎所有 g，得到一张原始强候选 $\ell$，由第三节知 $v(\ell)\in T_g$。按 [44 第二节](44-normalized-kernel-at-all-steps.zh-CN.md) 的首漏点论证，$T_g$ 对秩列各项的删除稳定集 $C_g$ 非空。

保留 $N_\infty$ 中首跳为 g 且 $v(\ell)\in C_g$ 的全部成员。它们仍满足 (2) 的 b 版本，因为对应的替换原来就保持整个 $v(\ell)$ 和 g。式 (1) 的 g 版本由 $C_g$ 的稳定性给出。最后沿 r 在 b 处求值，得第一节。整个证明未用第二条方程，也未使用对 $V_b$ 上任意关系作选择。
