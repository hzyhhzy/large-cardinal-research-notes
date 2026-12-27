# 有界种子首次极限枚举固定点，真极限在它的值域内

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

用 [63](63-two-low-parts.md)、[64](64-intersection-cover.md)、[96](96-sparse-bounded-maps.md)、[97](97-finite-coordinate-maps.md)、[102](102-high-factor-prefix.md)。保留 102 的 $U_j,l_m,q_m,E_j,\mathcal L_m$。对原始全列写

$$
                  B=l_0:M\to\mathcal L_0=L(R_\omega),\qquad
                      I_0=q_0 B .
$$

下文所有序数图先限制到 $\Theta$，在其他地方再明确写明。$s$ 是从 $k$ 开始的下一次真首次极限在序数上的作用。$B^k$ 表示在 $P$ 中以 $k|Y$ 作 63 意义的有界种子首次极限在 $\Theta$ 上的作用。

**结论。**

$$
 \begin{gathered}
        l_m[\Theta]=\operatorname{Fix}U_m\cap\Theta
                     \ \supseteq\ \operatorname{Fix}J_m\cap\Theta
                     =I_m[\Theta],\\
        d_m=l_m^{-1} I_m:\Theta\to\Theta,\quad
             d_m[\Theta]=\{\xi<\Theta:J_m(\xi)=U_m(\xi)\},\\
            q_m l_m=l_m d_m=I_m .                                \tag{1}
 \end{gathered}
$$

$d_m$ 严格递增，逐点固定至 $\nu$，在 $\Theta$ 以下有移动，$d_m\notin M$，但 $d_m|\eta\in M$ 对每个 $\eta<\Theta$ 成立。若 $d=d_0$，则还有

$$
  \begin{gathered}
       T=\lim_m l_m,\qquad D=\lim_m q_m,\qquad
       s=D T=B^k D,\qquad D=(B^k)^{-1}s\in G,\\
          q_m T=B^k q_m,\qquad I_m d_m=D I_m.         \tag{2}
  \end{gathered}
$$

这里极限均为逐点最终常值。证 (1) 不需要先证 (2)。本稿不把 $d_m$ 当作 $M$ 的初等自嵌入，它由两个不同目标模型上的序数图给出。

## 1. 有界种子映射的固定点

先取 $m=0$。有

$$
               U_j B=B,\qquad l_{m+1}U_m=l_m .
$$

第一式见 96，第二式见 97。特别 $B[\Theta]\subseteq\operatorname{Fix}U_0$。若 $U_0(\xi)=\xi$，由 $U_{j+1}U_j=U_j U_j$ 归纳得每个 $U_j$ 都固定 $\xi$，从而 $l_m(\xi)=B(\xi)$ 对所有 $m$ 成立。

对任意 $\xi$，$l_m(\xi)$ 随 $m$ 非增，最终常值为 $T(\xi)$。有

$$
                 T=B(B|\Theta).                                  \tag{3}
$$

右边是把这张集合图取像。由 64 式 (3)，只须确认 $l_m$ 在 $\mathcal D_{[m,\infty)}$ 上的限制就是 63 的 $b_{m,\omega}$。两者都到 $\mathcal L_0$，有相同的低图 $I_m|V_\lambda$。对前者可用 97 式 (5)，或直接用 $l_m b_{0,m}=B$，其中 $b_{0,m}$ 为删掉首 $m$ 项的有界种子映射。对后者有 $b_{m,\omega} b_{0,m}=B$。故两者对 $b_{0,m}[M]$ 一致，并在 $V_\lambda$ 的单个参数上一致，按求值生成得整个限制一致。64 中 $s^\flat$ 的定义正是将 $B$ 的定义送入 $\mathcal L_0$ 以 $k|Y$ 解释，故得 (3)。

由 (3)，$U_0$ 固定 $\xi$ 时有 $B(\xi)=T(\xi)$，且 $T$ 在 $B$ 的值域。由初等性或 $T$ 的单射性取原像，得到 $\xi\in B[\Theta]$。任意 $m$ 可改从 $J_m$ 开始，低图及其迭代是相同尾部，得到同一结论。亦可在原系统直接算 $U_m l_m=l_m$，用 97 式 (2) 和 $\sigma_m[C_m]=C_m$，再以 $T=l_m(l_m|\Theta)$ 作上述反读。最后一个等式按从 $J_m$ 起步的 (3)，其有限阶段尾图在 $M$ 内就是 $l_{m+n}$。

由 $J_m=E_m U_m$，$J_m$ 的每个序数固定点是 $U_m$ 的固定点。[14 式 (2)](14-shifted-nonreflection.md) 即给 (1) 的首行。

## 2. 等化子与高图

对任意 $\xi<\Theta$，用 [102 式 (5)](102-high-factor-prefix.md) 及 $U_m l_m=l_m$，

$$
  J_m(l_m(\xi))=E_m(l_m(\xi))
               =E_m(l_{m+1}(U_m(\xi)))=l_{m+1}(J_m(\xi)).
$$

而 $l_m(\xi)=l_{m+1}(U_m(\xi))$。于是 $l_m(\xi)$ 在 $I_m[\Theta]$ 中，恰当 $J_m(\xi)=U_m(\xi)$。这给 (1) 的等化子公式。

$q_m$ 固定至 $\nu$，且 $l_m(\nu)=\nu$，所以 $d_m$ 也固定至 $\nu$。若 $d_m\in M$，便有 $I_m|\Theta\in M$，违背 [55 §2](55-bounded-seed-factors.md)。它的任意较短限制由 [主 22 §1](../main/22-intersection.md) 属于 $M$。实际上

$$
                    M[d_m]=N_m .
$$

向右由各映射的定义。向左可由 $I_m=l_m d_m$ 得 $\operatorname{Fix}J_m\cap\Theta$ 无界集合，再用 $i_m$ 恢复 $J_m$ 在 $H$ 上的图，如 55 §2。

由严格递增性，$d_m$ 的首个移动点是以下两个最小值，均严格介于 $\nu$ 和 $\Theta$ 之间，

$$
         \min\{\xi:J_m(\xi)>U_m(\xi)\}
                  =\min\{\xi:I_m(\xi)>l_m(\xi)\}.                \tag{4}
$$

第一个是其值域的第一处遗漏，第二个是它本身的第一处移动。

## 3. 第二次极限中的两种迭代

给固定 $j$，$U_j$ 固定 $T$ 这个集合。由 (3)，可在 $\mathcal L_0$ 内按 $k|Y$ 一致定义 $T$，而 $U_j$ 固定 $\mathcal L_0$ 的底集 $R_\omega$、$k|Y=B(i_0)$、$\Theta$。$J_j$ 也固定 $T$。在 $M$ 中按整列 $\vec x$ 和尾部的 $I_m|V_\lambda$ 定义最终值 $T$，$J_j$ 使 $\vec x$ 缺第 $j$ 项，故对每个 $m>j$ 有 $J_j(l_m|\Theta)=l_{m+1}|\Theta$。这丝毫不要求 $J_j(R_\omega)=R_\omega$。

现在 $E_j(T)=T$ 由 $J_j=E_j U_j$。于是 [102 式 (2)](102-high-factor-prefix.md) 给出

$$
                       q_m(T)=q_0(T)=B^k,
$$

最后用 (3) 的内部定义沿 $q_0$ 取像。于是 $q_m T=B^k q_m$。给定 $\xi$，$q_m(\xi)$ 是非增序数列，由 102 末节。分别令 $q_m(\xi),l_m(\xi),q_m(T(\xi))$ 稳定，便有

$$
      s(\xi)=\lim_m I_m(\xi)=D(T(\xi))=B^k(D(\xi)).
$$

$s|\Theta$ 在 $G$，$B^k$ 在 $P$，故 $D=(B^k)^{-1}s\in G$。将 $d_m$ 在 $N_m$ 中的定义沿扩张首次极限 $\widehat I_m:N_m\to G$ 取像，$J_m$ 送到 $k$，$I_m|\Theta$ 送到 $s|\Theta$，$l_m|\Theta$ 送到 $B^k$。所以 $\widehat I_m(d_m)=D$，在序数上给 $I_m d_m=D I_m$，证毕。

注意 $T$ 和 $B^k$ 分别在 $\mathcal L_0$ 和 $P$ 中计算。共同低图不自动给出两者在序数上的相等。若只用 $I_m=q_m l_m$，将两边分开取逐点最终值得 $s=D T$，仍须 $E_j(T)=T$ 才能得到另一种次序 $s=B^k D$。

## 4. 一项稳定性的判据

对每个 $\xi<\Theta$，

$$
     d_m(\xi)\text{ 最终常值}
          \quad\Longleftrightarrow\quad s(\xi)\in T[\Theta].
                                                                    \tag{5}
$$

若最终值为 $\eta$，便有 $s(\xi)=T(\eta)$。反之若这个等式成立，同时令 $I_m(\xi)$ 与 $l_m(\eta)$ 稳定，利用 (1) 即得 $d_m(\xi)=\eta$。无论是否有最终值，$d_m(\xi)$ 终究非降，因为 $I_m(\xi)$ 终究固定而 $l_m$ 逐点非增。它总有上界 $I_0(\xi)$。本节未证明对所有 $\xi$ 最终常值。
