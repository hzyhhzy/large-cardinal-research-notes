# 19　极限低代码、任意低参数的模型等式与新增谓词的统一表示

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

沿用 [06](06-cofinal-indiscernibles.md) 到 [08](08-tail-model.md) 及 [14](14-exact-tail-recovery.md) 的记号，取 $b>\delta$ 为外界不可数正则基数。$B=V_b$，$X=V_{b+1}$，$a_n=q_n\restriction B$。凡涉及有限多个低参数的 HOD，均允许将各对象作为常元，不能逐个使用其成员。在选择图时，按 [04](04-hod-slices.md) 和 08 对所有这些参数统一点名规范枚举、良序和见证界，有限代码打包后仍在 $X$ 中。

## 1　低代码不升秩

令

$$
        B_*=J(B),\qquad X_*=J(X).
$$

由 [09 (1)](09-same-height.md)，$J(b)=I(b)=b$，故

$$
     B_*=V_b^M\subseteq B,\qquad X_*=V_{b+1}^M\subseteq X.
$$

这里 $M$ 指 [07](07-wellfounded-limit.md) 的传递直接极限。$B_*,X_*$ 属于 $\mathrm{OD}_x$，因为用 $a_n$ 和 $a_n^+$ 在 $B,X$ 上分别取直接极限即可。每个 $z_*\in X_*$ 都可以写成 $J_m(z)$，$z\in X$。在第 $m$ 层开始有

$$
       q_k(z_*)=r_k(z_*)=z_*\quad(k\ge m),\qquad
       z_*\in\mathrm{OD}_{a_m,z}. \tag{1}
$$

事实上，沿 $q_m$ 将作用在 $X$ 上的尾部系统送到下一条尾部，故

$$
       q_m(J_m\restriction X)=J_{m+1}\restriction X .
$$

代入 $z$ 即得 $q_m(z_*)=z_*$。以后各层可将 $z$ 改为后续代表。$r_k$ 在 $X$ 上与 $q_k$ 相同，因而也固定 $z_*$。用 $a_m$ 算出从第 $m$ 层开始的全部 $a_k$，即得可定义性。

令 $S(z_*)=\mathrm{HOD}_{x,z_*}$。由 (1)，[06 §3](06-cofinal-indiscernibles.md) 的两图比较和正规性适用于 $S(z_*)$。来自 $z_*$ 的参数从第 $m$ 层开始就固定，其余序数编码充分晚固定即可。特别，每个在 $S(z_*)$ 中给出的 $\theta$ 上回归函数沿 $\kappa_n$ 的值最终恒定。$\delta$ 在该模型中正则，若有较短共尾列，充分晚的 $q_n$ 固定该列和它的定义域的每一点，但在 $[c_n,\delta)$ 中无不动点。$\theta$ 在其中强不可达，因为 $x,z_*$ 都可以用有限多个 $X$ 成员作为参数定义。

## 2　附加任意一个原层参数

固定 $z_*=J_m(z)$。对 $k\ge m$ 置 $z_m=z$，$z_{k+1}=a_k^+(z_k)$，则 $z_*=J_k(z_k)$。有

$$
    \boxed{J_m(V_{\kappa_m}^{\mathrm{HOD}_{a_m,z}})
                       = V_\theta^{S(z_*)}.} \tag{2}
$$

这是 14 (1) 的参数版。

先说明 $x,z_*$ 如何给出所需尾部。在 $x$ 的任意合格代表上取 $X$ 的直接极限，它仍为 $X_*$。取表示 $z_*$ 的任一位置，顺层间图向后推得一条代表轨道。若选取别的位置，由直接极限相等关系，两个轨道在某个共同后续层起完全相同。若更换 $x$ 的代表序列，先删掉有限项并对齐即可比较。故从 $x,z_*$ 能算出 $\langle(a_k,z_k):k\ge m\rangle$ 的尾等价类。

对每个 $\eta<\theta$，为所有 $s,t\in X$ 同时取规范双射

$$
      F_{s,t,\eta}:\alpha(s,t,\eta)\to V_\eta^{\mathrm{HOD}_{s,t}} .
$$

这些宽度由某个 $\lambda<\theta$ 一起严格界住。用 $\pi_\lambda$ 和低作用恢复充分晚的 $q_k\restriction\lambda$，再用 $F_{a_k,z_k,\eta}$ 及 $F_{a_{k+1},z_{k+1},\eta}$ 转换，得到移位秩段间的图。因为 $q_k$ 最终固定 $\eta,\lambda$，且搬运输入参数，故同 14 §1 所算的传递塌缩正是 (2) 左侧的 $I(\eta)$ 高部分。连同规范双射一起计算，可知该部分所有成员在 $\mathrm{OD}_{x,z_*}$ 中。这给出从左到右的包含。

逆向，由 (1) 得 $S(z_*)\subseteq\mathrm{HOD}_{a_m,z}$。所有 $k\ge m$ 的 $q_k$ 固定 $x,z_*$，且 $q_m\restriction V_{\kappa_m}^{S(z_*)}$ 可从 $a_m,z$ 恢复。做法如 14 §1，用 $r_m$ 固定 $\kappa_m$ 及两图在 $X$ 上相同来解码 $\kappa_m$ 以下序数作用。于是

$$
 J_m(q_m\restriction V_{\kappa_m}^{S(z_*)})
          \in J_m(V_\theta^{\mathrm{HOD}_{a_m,z}}).
$$

这张图的不动点按成员关系的塌缩正是 $V_\theta^{S(z_*)}$。只需在 [13 §2](13-internal-shifts.md) 的证明中从第 $m$ 层开始，用 $S(z_*)$ 代替 $S$。各层固定同一对参数，因此秩段之间的运算与固定点判断均不变。将右侧模型截到 $\theta$ 即得所缺的包含。

## 3　$D$ 的统一表示

令 $N=\mathrm{HOD}_x(X_*)$，即允许 $x$ 作为一个参数，同时允许有限多个 $X_*$ 成员，再取遗传部分。$X_*$ 传递，有限多个成员在 $M$ 中可打包为它的一个成员。$N$ 是 ZF 内模型，见 [03 §1](03-outer-reflection.md) 相同的分离与替代检验。这里只用到其中的序数关系。它们各自已在某个 $S(z_*)$ 中，故

$$
      F_*=\{A\in\mathcal P(\theta)\cap N:
                        \forall^\infty m\ \kappa_m\in A\}
$$

在 $N$ 的序数关系上正规，并满足 [06 (1)](06-cofinal-indiscernibles.md) 的一致判定。$F_*$ 在外界定义，没说它属于 $N$。

对 [16](16-second-order-collapse.md) 的 $D$ 有下列判据。固定 $A\subseteq T(\theta)$，则

$$
 \boxed{A\in D \iff
 \exists z_*\in X_*\ \exists G\in S(z_*)\
 \left(
 G:\theta\to T(\theta)\ \land\
 \forall^\infty k\quad G(\kappa_k)=A\cap T(\kappa_k)
 \right).} \tag{3}
$$

而且从左到右可以对所有 $A$ 使用同一个由 $x,z_*$ 及序数定义 $G$ 的公式。

从右到左取充分晚的 $k$，$q_k$ 固定 $G$，于是 $q_k(G(\kappa_k))=G(\kappa_{k+1})$，用 [17 (1)](17-predicate-test.md) 即可。

反向先取一张 $\mathrm{OD}_x$ 表，对每个 $\eta<\theta$ 给出部分满射

$$
       E_\eta:X\rightharpoonup T(\eta+1).
$$

用 $T(\eta)$ 的规范双射把子集改写为小于 $\theta$ 的序数上的特征函数，再用 [01](01-od-coding.md) 的短表即可。事先对 $x$ 的全部可能值统一点名这项运算，故每个 $q_k,r_k$ 都固定整表。

由 17，记 $A_k=A\cap T(\kappa_k)$，从某个 $m$ 起有

$$
         A_k\in S,\quad q_k(A_k)=A_{k+1},\quad r_k(A_k)=A_k .
$$

取 $z\in X$ 使 $E_{\kappa_m}(z)=A_m$，并按第 2 节生成 $z_*=J_m(z)$ 和 $z_k$。于是

$$
          E_{\kappa_k}(z_j)=A_k \qquad(m\le k\le j).\tag{4}
$$

对角线由 $q_k$ 取像得到。固定 $k$ 后，$r_k$ 固定 $\kappa_k,A_k$，且 $r_k(z_k)=q_k(z_k)=z_{k+1}$，故下一项仍有效。此后用 $q_j$ 固定 $\kappa_k,A_k$，$j>k$，归纳即可。对 $A_k$ 的固定也可由 17 (3) 和 $A_k=A\cap T(\kappa_k)$ 看出。

现在用 $x,z_*$ 对每个 $\eta<\theta$ 计算

$$
                         I(E_\eta)(z_*).
$$

具体地，选第 2 节的代表轨道，在充分晚的阶段取 $E_\eta(z_j)$，用 $q_j\restriction T(\eta+1)$ 的直接极限读出其值。$q_j$ 最终固定 $\eta,E_\eta$，故是否有定义最终一致；有定义时各层输出相容。该系统及塌缩只需 $x$ 和代表轨道，见 08 §2。若所得值在 $i[T(\theta)]$ 中，令 $G(\eta)$ 为其沿 $i$ 的原像。否则，包括部分函数无定义时，令 $G(\eta)=\varnothing$。这是 $S(z_*)$ 中的函数。按 (4) 及 $A_k$ 的最终固定性，

$$
        I(E_{\kappa_k})(z_*)=i(A_k),\qquad G(\kappa_k)=A_k \quad(k\ge m).
$$

这就证明了 (3)。

## 4　只加这份相对正规超滤也会越过截点

沿用 [12 §2](12-high-tail.md) 的部分函数

$$
                      p=J(\pi)(\theta):X_*\rightharpoonup\theta .
$$

它本身未必是遗传地可定义的。这里有

$$
                  \boxed{p\in\mathrm{OD}_{x,F_*}.}\tag{5}
$$

对 $z_*=J_m(z)$ 如前取代表轨道，考虑部分函数

$$
            h_{z_*}(\eta)=I(\pi_\eta)(z_*)\qquad(\eta<\theta).
$$

与上节相同，取足够晚的 $\pi_\eta(z_j)$ 的极限位置给出其值。这次只需在序数 $\eta$ 上计算，故 $h_{z_*}$ 属于 $S(z_*)$，且由 $x,z_*$ 统一定义。它的值小于 $I(\eta)<\theta$。

对每个 $k\ge m$，若 $\pi_{\kappa_k}(z_k)$ 有定义，记作 $\gamma$，则

$$
            h_{z_*}(\kappa_k)=J_k(\gamma)=p(z_*).\tag{6}
$$

确实，沿 $r_k$ 把初始值送到

$$
 \pi_{\kappa_k}(z_{k+1})=r_k(\gamma)=q_k(\gamma).
$$

第一个等号用 $r_k$ 固定 $\kappa_k$ 且 $r_k(z_k)=z_{k+1}$，第二个用 $\gamma<\kappa_k$。此后用所有 $q_j$，$j>k$，均固定 $\kappa_k$，得到该序数的代表轨道。最后 $J_k(\pi_{\kappa_k})=J(\pi)(\theta)$。无定义时同理，全程的无定义判定一致。

因此 $p(z_*)=\xi$ 当且仅当 $\{\eta<\theta:h_{z_*}(\eta)=\xi\}\in F_*$，无这样的 $\xi$ 时函数未定义。这给出 (5)。这里取的是最终值判定，毋须错误地把 $h_{z_*}(\eta)<I(\eta)$ 改成 $h_{z_*}(\eta)<\eta$。

把 (5) 代入 12 (2)，对每个 $n$ 有

$$
        \operatorname{cf}^{\mathrm{HOD}_{F_*,a_n}}(\theta)=\omega,\qquad
        \Theta_{x,F_*}(X)>\theta .
$$

第一项还用了 $x\in\mathrm{OD}_{a_n}$。特别 $F_*\notin\mathrm{OD}(X)$。这说明即使删去 12 的高尾参数，只保留它所能算出的、作用在 $N$ 上的相对正规超滤，也不能把该超滤和低图首项直接放进保留 $\theta$ 正则的 HOD 扩充。对 **只在 $S$ 上** 的超滤限制，这里没有得到同样结论，(5) 的判定函数需要准用 $z_*$。
