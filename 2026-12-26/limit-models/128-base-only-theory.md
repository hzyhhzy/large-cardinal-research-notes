# 只保持首次极限底集时的共同理论与逐点恢复

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

设 $X=V_{\lambda+1},\ M=L(X)$，

$$
       N=M[J]=M[U],\qquad
       I=q_{0,\omega}^J,\quad e=q_{0,\omega}^U,\quad
       G=N_\omega^J,\quad G'=N_\omega^U .
$$

记 $X_*=I(X), k=I(J)$。本稿只假定

$$
                              U(X_*)=X_* .                        \tag{1}
$$

没有假定 $U(k)=k$ 或 $e(X)=X_*$。$J,U$ 在 $M$ 上均用 proper 延拓。由 [127](127-global-stationary-spectrum.md)，$I,e$ 在全体序数上的作用相同。

**定理。** $G'$ 与 $G$ 对所有带任意有限个序数参数的公式有完全相同的真值。更具体地，给定有限个序数 $\vec\gamma$，存在 $m_0$ 使所有 $m\ge m_0$、所有 $a\in N$ 以及所有固定公式 $\varphi$ 满足

$$
 \boxed{\quad
 G'\models\varphi(\vec\gamma,e(a))
   \quad\Longleftrightarrow\quad
 G\models\varphi\big(\vec\gamma,U^{\circ m}(I(a))\big).
       \quad}                                                     \tag{2}
$$

$I(a)\in G\subset M$，因此右边的普通复合有定义。当 $a$ 是序数集时，$e(a)$ 恰为各 $U^{\circ m}(I(a))$ 的逐点最终值。同一论证可用有限个 $a$ 和有限元序数关系。

## 1　每一阶段的两种表示

由 [迭代 33 §2](../iterations/33-preserving-the-base.md) 或 [20 式 (2)](20-regularity-recovery.md)，(1) 给 $U(G)=G$ 作为相对化的类。

记 $r_m=q_{0,m}^U:N\to N_m^U$，$j_m=r_m(J),\ u_m=r_m(U)$。于是

$$
               N_m^U=M[j_m]=M[u_m].
$$

从 $N_m^U$ 中这两个生成参数各作一次首次极限，得到

$$
       B_m=r_m(I):N_m^U\longrightarrow G,\qquad
       e_m=q_{m,\omega}^U:N_m^U\longrightarrow G'.
$$

第一张图表示搬运 $I$ 的内部定义，目标为 $r_m(G)=G$，后一等式因 $r_m|M=U^{\circ m}$。第二张图的目标由原始 $U$ 迭代的尾段确定。对任意 $a\in N$ 有

$$
             B_m(r_m(a))=U^{\circ m}(I(a)),\qquad
             e_m(r_m(a))=e(a).                                   \tag{3}
$$

由同一个起点模型的两种表示及 127，$B_m,e_m$ 在全部序数上一致。这个等式也可直接把 $I,e$ 在序数上的一致性沿 $r_m$ 取像。它没有声称 $B_m,e_m$ 的目标相同。

任一给定有限组序数 $\vec\gamma$ 都在充分晚各个 $e_m$ 的值域中，这是直接极限的表示和各值域随阶段增加的结果。对该 $m$ 取 $\vec\gamma=e_m(\vec\xi)=B_m(\vec\xi)$，两边都用 $N_m^U$ 中 $(\vec\xi,r_m(a))$ 的真值进行检验。(3) 即给 (2)。这里每个公式分别用初等性，没有在任一模型中定义全宇宙真谓词。

## 2　序数可定义对象和第二段极限图

取 (2) 中没有额外参数 $a$ 的情形，得全体序数参数上的共同理论。特别

$$
       \mathrm{HOD}^{G'}=\mathrm{HOD}^{G},\qquad
       \mathrm{HOD}^{L(e(X))}=\mathrm{HOD}^{L(X_*)}.
                                                                    \tag{4}
$$

因为同一序数定义给出的序数集逐点相同。对一般 HOD 对象，在各自模型内部用规范序把其传递闭包的隶属关系编码为序数集，再取传递坍缩。纯底模用相对化公式和相同的 $\lambda_*=I(\lambda)=e(\lambda)$ 即可。

进一步有

$$
         q_{\omega,\omega+\omega}^J|\mathrm{Ord}
               =q_{\omega,\omega+\omega}^U|\mathrm{Ord}.          \tag{5}
$$

实际在 $N$ 中，$I|\mathrm{Ord}$ 有只用序数参数的统一定义。对任一输入，取任一能生成本宇宙的原始真见证的第一个极限像值，按 127 不依赖所取见证。此处「能生成」指以该见证在 $H=L_\Theta(X)$ 上的图为参数，得到的相对构造类等于本宇宙。真见证和内部迭代的每个序数值都有集合检验。于是统一定义是 $N$ 中的一个公式，分别由 $I,e$ 搬运到两目标。由于 $I,e$ 在序数上相同，两边搬运后所用的参数仍相同。由 (2) 的共同理论得到 (5)。

也可从 (2) 直接看出，每个在 $N$ 内由序数定义的序数集 $a$ 满足 $I(a)=e(a)$。因为 $U$ 保持 $G$ 且逐点固定 $I[\mathrm{Ord}]$，故 $U(I(a))=I(a)$。将此用于 $I|\eta=e|\eta$ 的序数码也给 (5)。

## 3　极限长度的序数作用

由 $G,G'$ 各自的初始见证临界点均为 $\lambda$，在这两个起点应用 [118](118-veblen-iteration.md)，并用 (5)，得到

$$
       q_{\omega,\omega+\tau}^J|\mathrm{Ord}
           =q_{\omega,\omega+\tau}^U|\mathrm{Ord}
                  \quad(0<\tau<\lambda,\ \tau\text{ 为极限}).       \tag{6}
$$

确实 $\tau$ 的 Cantor 展开全用正指数，正的 Veblen 层由第一层唯一决定。于是

$$
                  D_\rho^J=D_\rho^U
                 \quad(0<\rho<\lambda,\ \rho\text{ 为极限}),
$$

因为 $\rho=\omega$ 已知，其他这类 $\rho$ 可写成 $\omega+\tau$ 如 (6)。

还有一种带尾段的比较。对任意零或极限 $\sigma$，若 $q_{0,\sigma}^J$ 及 $q_{0,\sigma}^U$ 的像模型有相同的带序数参数理论，则在其中可用相同的序数定义作 (5) 的检验，得到从 $\sigma$ 到 $\sigma+\omega$ 的两段序数图相同。这里须另外核对共同理论，不能仅由 $\sigma$ 步的序数图相同就跳过该条件。式 (2) 本身只在第一段末端建立了这种理论。

本稿没有由逐点恢复证明 $X_*=e(X)$，也未将 (2) 的逐公式传递加强为一个把整个 $G'$ 初等映入 $G$ 的函数。若另外 $U(k)=k$，则可用 [125](125-limit-stage-comparison.md)、[127](127-global-stationary-spectrum.md) 得到真正的比较图。
