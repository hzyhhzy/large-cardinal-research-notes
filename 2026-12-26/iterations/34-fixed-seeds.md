# 原始见证逐项判别支撑

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

结合 [主 26](../main/26-independent-roots.md)、[主 30](../main/30-ordinal-support.md)、[主 35](../main/35-no-sparse-lifts.md)、[极限模型 24](../limit-models/24-finite-factorization.md)、[28](28-seed-hulls.md)。设 $u\in N$ 是原底集的真见证，在 $H=L_\Theta(X)$ 上取图，在 $M$ 上取 proper 作用。本稿第 1 至 3 节假设

$$
                     u(X_*)=X_*,\quad u(k)=k .
                     \tag{1}
$$

第二项取 $k$ 在 $H_*$ 上的有界见证图。只固定底集时仍有 [33](33-preserving-the-base.md) 的充分晚逐项剔除，以下对最小支撑的证明另用 (1)。

令 $T_i=D_{\omega\setminus\{i\}}$。在 $M$ 中定义

$$
       d_i=g_{[0,i)}(x_i),\qquad
       \mathcal S(u)=\{i<\omega:u(d_i)\ne d_i\}.
$$

这里 $x_i=I_{i+1}(J_i|V_\lambda)$，实际计算 $g_{[0,i)}$ 在 $X_*$ 上的作用仅需 $\vec x$。约定 $i=0$ 时 $d_0=x_0$。

**结论。** 对所有 $A\subseteq\omega$，

$$
 \boxed{\quad
       u\in D_A \iff \mathcal S(u)\subseteq A
                 \iff (\forall i\notin A)\ u\in T_i .
       \quad}                                                   \tag{2}
$$

所以每张这样的见证有唯一最小支撑，而且它余有限。该结论允许对任意多组 $D_A$ 取交，指它们包含哪些满足 (1) 的见证。不假定 $u$ 是有限项，未得任意集合的相交定理。

## 1. 删除一项后的初始极限映射

记 $E_i=\omega\setminus\{i\}$，令 $q_i=\widehat I^{E_i}_0:T_i\to G$。则

$$
                     q_i|M=g_{[0,i)}\circ I_{i+1}                \tag{3}
$$

在所需有界层上成立。事实上，单项删除 $h_i:N\to T_i$ 把 $J_i$ 送到 $J_{i+1}$，把各 $v_j$（$j<i$）送到自身。因而 $T_i$ 内用 $h_i(J)$ 开始的迭代在第 $i$ 步以后的原底集部分就是从 $J_{i+1}$ 开始的迭代。前 $i$ 步则用 $v_j\circ I_{j+1}=I_j$ 的像逐项补回，得到 (3)。同样的等式可直接把 $I_0=g_{[0,i)}\circ I_i$ 在 $H$ 上的限制用 $h_i$ 作像得到。

于是 $d_i=q_i(J_i|V_\lambda)$。注意 $J_i|V_\lambda\in M$，并未使用整张 $J_i$ 属于 $T_i$。若 $u\in T_i$，由 ad 24 式 (10)，$u$ 逐点固定 $q_i[T_i]$，特别有 $u(d_i)=d_i$。这就证明 (2) 最后一项蕴含中间一项。显然第一项蕴含最后一项。

## 2. 从单个种子恢复所有遗漏处的参数

设 $u(d_i)=d_i$ 对所有 $i\notin A$ 成立。记

$$
           d_i^A=g_{A\cap i}(x_i)\qquad(i\notin A).
$$

断言这些 $d_i^A$ 也逐个被 $u$ 固定。按 $i$ 递增归纳。由 28 式 (5)，

$$
        d_i=\left(\mathop{\bigcirc}_{j<i,\ j\notin A\text{ 升序}}
                    (g_{A\cap j}\cdot v_j)\right)(d_i^A).
$$

右边各作用在 $X_*$ 上由低图 $d_j^A$ 唯一给出，因而随归纳假设被 $u$ 固定。组合为单射，故原像 $d_i^A$ 也被固定。

令 $Y_A=\bigcap_{a\in A}v_a[\Theta]$，取任意 $\xi\in Y_A$。有 $m<\omega$ 使 $J_m(\xi)=\xi$。写 $F=A\cap m$，$D=m\setminus F$。由主 30 得 $\xi=g_F(\eta)$。由于 $h_m$ 固定 $g_F$ 并在序数上按 $J_m$ 作用，$\eta$ 也被 $J_m$ 固定。由 [14 §3](14-shifted-nonreflection.md)，可写 $\eta=I_m(\beta)$，$\beta<\Theta$。

主 35 式 (3) 的同一有限超幂计算给出

$$
               \xi=I_0(f)(\langle d_i^A:i\in D\rangle)
                      \qquad\text{某 }f\in M .                  \tag{4}
$$

具体令 $L_D$ 依下标降序普通复合 $J_i$（$i\in D$），对 $\beta$ 作有限步代表，

$$
               \beta=L_D(f)(\langle L_{D_{>i}}(J_i|V_\lambda):i\in D\rangle).
$$

此处只需 $f\in M$，输出可以是任意序数。按 28 的式 (2) 和 (3) 在原底集对应的有限恒等式，$g_F\circ I_m\circ L_D=I_0$，各参数转成 $d_i^A$。若只在 $H$ 上用有限恒等式，可把 $f$ 的值限制为某个 $\gamma<\Theta$ 内的序数，其中 $L_D(\gamma)>\beta$，并在其它点填零。该函数的图可由 $X$ 的子集编码，故在 $H$ 中。

由 ad 24 式 (9)，$u(I_0(f))=I_0(f)$，于是 (4) 给出 $u(\xi)=\xi$。用主 30 式 (4) 得 $u\in D_A$。这就证明 (2)。主 35 的加强结论现在说明 $\mathcal S(u)$ 余有限。

## 3. 复合和应用

若 $u,w$ 均为满足 (1) 的真见证，记普通复合与应用均按其 $H$ 上的作用取图。它们仍满足 (1)。有

$$
 \begin{aligned}
     \mathcal S(u\circ w)&=\mathcal S(u)\cup\mathcal S(w),\\
     \mathcal S(w)\setminus\mathcal S(u)
         &\subseteq\mathcal S(u\cdot w)
          \subseteq\mathcal S(u)\cup\mathcal S(w).
 \end{aligned}                                                   \tag{5}
$$

第一式按主 30 式 (4)，对 $Y_{E_i}$ 上每个序数，两个递增嵌入复合后逐点固定当且仅当二者都逐点固定。第二式右侧按模型内计算应用，左侧按 $(u\cdot w)\circ u=u\circ w$ 及第一式。此处不从非序数的逐点固定直接推断两因子均固定。

## 4. 不要求 (1) 的一个单向判据

设 $u\in N$ 仍为原底集真见证。若

$$
                         J_i\cdot u=J_{i+1}\cdot u              \tag{6}
$$

在低图上成立，则存在 $N$ 中的原底集真见证 $w$ 使 $u=J_i\cdot w$，特别 $u\in T_i$。事实上对 $a=u|V_\lambda$ 用 [17 §1](17-ordinal-root-test.md) 的原底集版本，(6) 即 $J_i(a)=J_{i+1}(a)$，得到 $a=J_i(b)$，$b\in X$。于是 $a$ 属于 $h_i[N]$。

还需把低图的原像提升到全图。由相同低图的提升唯一性，(6) 在 $H$ 上成立。对任意 $z\in J_i[H]$，用 $J_i(z)=J_{i+1}(z)$ 和

$$
      J_i(u(z))=(J_i\cdot u)(J_i(z)),\qquad
      J_{i+1}(u(z))=(J_{i+1}\cdot u)(J_{i+1}(z))
$$

得 $u(z)\in J_i[H]$。因此 $w=J_i^{-1}\circ u\circ J_i$ 在 $H$ 上有定义、初等且属于 $N$，低图为 $b$。其临界点及全部有限次临界点像经 $J_i$ 送到 $u$ 相应的各项，故共尾于 $\lambda$。由低图唯一性 $h_i(w)=u$。反向由左分配，$J_i\cdot w$ 总满足 (6)。所以 (6) 等价于存在这样的应用左商。

这里没有断言 $u\in T_i$ 总推出 (6)。对有限项的反向见 [30](30-deleting-a-coordinate.md)。
