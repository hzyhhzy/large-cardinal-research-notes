# 在 I0 的 $V_\lambda$ 中作下降列

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

本稿以 [07](07-descent.md)、[08](08-all-games.md) 的论证和所引手稿为条件。以下只使用 $\mathrm{ZFC}$ 加 $\lambda$ 上的 I0，$\lambda$ 为临界列上确界。实际用到的低层输入是一份

$$
             J:V_{\lambda+1}\longrightarrow V_{\lambda+1}
$$

初等嵌入。记 $\kappa_n=J^n(\operatorname{crit}(J))$。每个 $\kappa_n$ 在外层强不可达。文中所有低层的可数闭性都只相对于 $V_\lambda$ 中的列。

要得到一个由 $V_{\lambda+1}$ 无参数指定的 $W\subseteq V_\lambda$，使

$$
 W\models\mathrm{ZF}+\mathrm{DC}+\mathrm{AD}_{\mathbb R}
   +\text{真类多个 extendible}+\text{普遍弱准确定性}.
$$

还要使 $J$ 的各有界限制及 [主稿 10](../main/10-canonical-transfer.md) 中反射所需的谓词在 $W$ 中存在。这些目的无需再假设 $\lambda$ 上方的大基数。

## 1. 先作递归，再取一个由它指定的指标

在外层取 $M_0=V_\lambda$，按 [08](08-all-games.md) 第 1 节作长度 $\lambda$ 的递归，记 $P=\{(t,x):t<\lambda,\ x\in M_t\}$。任一有序对的秩均低于 $\lambda$，故 $P\in V_{\lambda+1}$。整个递归的固定公式可在 $V_{\lambda+1}$ 里表达。$V_\lambda$ 由最高序数 $\lambda$ 确定，每个候选谓词都是 $V_\lambda$ 的子集。只需在每个后继指标将 07 的**一条固定公式**相对化到前一行，在极限指标用交。无须在 $V_\lambda$ 内有一个定义整个真值类的谓词。外部递归保证存在，唯一性由外部归纳。因此 $P$ 在 $V_{\lambda+1}$ 中无参数可定义，$J(P)=P$。

于是 $J$ 在 $(V_\lambda,\in,P)$ 上初等。对参数在 $V_{\kappa_0}$ 中的一条存在句，若在这个结构中为真，包含见证的最小秩高度是小于 $\lambda$ 的不动点，故低于 $\kappa_0$。于是

$$
       (V_{\kappa_0},\in,P\cap V_{\kappa_0})\prec(V_\lambda,\in,P).
$$

对每个固定公式用 $J$ 逐次传递此正确性，得对所有 $\kappa_n$ 同样成立。特别地 $V_\lambda\models\mathrm{ZFC}$。

在 $(V_\lambda,\in,P)$ 内，令 $E$ 表示在 $\lambda$ 以下对 $P$ 为 extendible 的基数，含义如 08 第 1 节，把 $\theta$ 换为 $\lambda$。这个性质可以一阶表达，只用低秩结构和集合嵌入，所有有界的谓词截段都是 $V_\lambda$ 的元素。$\kappa_0\in E$，因为对任一给定的低秩域，取足够大的 $m$，将 $J^m$ 限制到该域即可。域和目标均有界于 $\lambda$，所以限制图确实在 $V_\lambda$ 中。初等性给出每个 $\kappa_n\in E$。每个 $E\cap\kappa_n$ 都在 $\kappa_n$ 中无界，由上段的初等性得到。因此 $E$ 的序型为 $\lambda$，以下仍将它递增枚举为 $\langle\delta_r:r<\lambda\rangle$。

取

$$
          t_*=\min\{t\in E:\sup(E\cap t)=t\}.
$$

该类非空，包含 $\kappa_0$。同样的初等性给出 $t_*<\kappa_0$。由于 $t_*$ 在带 $P$ 的结构中无参数定义，$J(t_*)=t_*$。由其不可达性有 $\delta_{t_*}=t_*$ 且 $2\cdot t_*=t_*$。设 $W=M_{t_*}$。

## 2. 为什么奇异高度的递归仍能用

在外层 $\operatorname{cf}(\lambda)=\omega$，所以不能把 08 对正则高度的 club 论证原样照搬。只需验证该稿的归纳到 $t_*+1$，以下给出替换步骤。

对每个 $s\le t_*+1$ 及所有 $n$，有

$$
               (M_s)_{\kappa_n}\prec M_s .
$$

这是第 1 节带 $P$ 的正确性对第 $s$ 行的相对化，使用 $s<\kappa_0$。极限步需要的早期各行同时正确性都已具备。对于每个 $\gamma<\lambda$，取 $\kappa_n$ 高于 $\gamma$ 及当前极限指标。在每个早期 $M_s$ 内用集合 $(M_s)_{\kappa_n}$ 重算截段尾列，即得极限交的每个秩截段在所有早期 $M_s$ 内。分离和替换也用这些 $\kappa_n$，同 08 第 4 节。可数闭性从地面 $V_\lambda$ 起逐层传递，极限处取交。

嵌入限制归纳可以加强为以下版本。若 $r\ge 2\cdot s$，且

$$
             i:(V_\nu,\in,P\cap V_\nu)
                       \longrightarrow(V_{\nu'},\in,P\cap V_{\nu'})
$$

为临界点 $\delta_r$ 的任一初等嵌入，$\nu,\nu'<\lambda$，$\delta_r<\alpha$ 且 $\alpha+\omega<\nu$，则

$$
                            i\upharpoonright(M_s)_\alpha\in M_s .       \tag{1}
$$

即使不要求 $i(\delta_r)>\nu$，08 第 3 节的逼近证明也不变。该不等式只在选取见证以推出 $\delta_r$ 在 $M_s$ 中为 extendible 时才用。这里的 extendible 取 ZF 的逐秩见证版本。对 $\delta_r>s$，任取所需的原域秩 $\alpha$，在外层取更大的 $\nu>\alpha+\omega$ 和具有 $i(\delta_r)>\nu$ 的见证。由 (1) 限制得到 $M_s$ 中从 $(M_s)_\alpha$ 到 $(M_s)_{i(\alpha)}$ 的初等嵌入，初等性由相对化的集合满足关系核对。这也足以使用 [Aguilera–Bagaria–Lücke, Definitions 6.3–6.4 及 Theorem 6.6](https://arxiv.org/pdf/2411.11568#page=35) 的 ZF 版本。

还需逐次确保 07 所要的截段界和选取点无界。到第 $s$ 步时，上一段已给出所有指标 $r\ge 2\cdot s+1$ 的 $\delta_r$ 在 $M_s$ 中为 extendible。尤其每个 $\kappa_n$ 都是这样的点，且 $(M_s)_{\kappa_n}\prec M_s$。性质

$$
  d\in E,\qquad M_s\models\text{“}d\text{ 是 extendible”},\qquad
                  (M_s)_d\prec_{\Sigma_3} M_s
$$

在 $(V_\lambda,\in,P)$ 中从 $s$ 一阶可表达，且在 $\lambda$ 内无界。用第 1 节的正确性反射，它在每个 $\kappa_n$ 以下也无界。因此 $\kappa_n$ 本身都是 07 的选取点。这样就补齐了归纳的全部输入。

## 3. 弱准确定性和所需闭包

由于 $t_*=\delta_{t_*}$，可以按 08 第 5 节取临界点恰为 $t_*$ 的 $P$-嵌入 $i$。对 $X,A\in W$ 取够高的定义域，由 (1) 有

$$
   i\upharpoonright X\in W,\qquad
   i(X), i(A)\in M_{i(t_*)}\subseteq M_{t_*+1}=F(W).
$$

在此仅利用更晚各层的定义和下降性，未要求归纳已检验到 $i(t_*)$。对所有 $x\in X^\omega$ 有 $x\in A$ 当且仅当 $i\circ x\in i(A)$，故 07 的逐字前像结论给 $W$ 内的获胜弱准策略。另一方面 $W$ 与 $F(W)$ 秩 $t_*$ 以下相同，因而也有 $\mathrm{AD}_{\mathbb R}$。

此外 $J$ 固定 $W$，且 $J\upharpoonright a\in W$ 对每个 $a\in W$ 成立。事实上 $\delta_{\kappa_0}=\kappa_0$，可在 (1) 取 $i=J\upharpoonright V_\nu$，以足够高的 $\alpha$ 和 $\nu$ 覆盖 $a$。这里要用不要求 $i(\delta_r)>\nu$ 的版本。若

$$
          B_W=\{b\subseteq W:\forall\gamma<\lambda\
                                      (b\cap V_\gamma\in W)\},
$$

则 $J\upharpoonright W$ 的图属于 $B_W$。

对于任一 $X\in W$ 和 $A\subseteq[X]^{\le\omega}$ 属于 $W$，外部 club 谓词在 $W$ 中有如下内部判据。非空 $X$ 时让双方交替报一个 $X$ 的元素，I 以值域属于 $A$ 为胜。在 $W$ 内由普遍弱准确定性给出一方获胜。该弱准策略可在 $V_\lambda$ 中用选择公理固定裁判，成为普通策略。全部有关的可数对局和答复序列在 $V_\lambda$ 中都有界，所以 $W$ 的可数闭性保证确实获胜。任一对该策略封闭的非空可数子板，都可让对手枚举整个子板，故值域恰好是它。因此 $A$ 包含外部 club 当且仅当 I 有获胜弱准策略。空板单独按其唯一子集检验。分离给出 $W$ 中的整个外部 club 谓词在该域的限制，正规、细、可数完备由外层 club 规则核对。无需直接假定最初手稿中 $N$ 的各个测度落入 $W$。

## 4. 反射到较低临界上确界时的定义

[Cramer, §2.1, p.5](https://sites.math.rutgers.edu/~ssc127/papers/i0reflection.pdf#page=5) 的逆极限分量均为 $V_{\lambda+1}$ 到自身的初等嵌入。因此**每一个分量**都固定 $P$。对分量临界点 $\rho$，仍有

$$
             (V_\rho,\in,P\cap V_\rho)\prec(V_\lambda,\in,P).
$$

理由同第 1 节。用 [主稿 10](../main/10-canonical-transfer.md) 的 Kunen 排除论证可知这个分量的临界列上确界也是 $\lambda$。若 $\bar\lambda$ 为这些严格递增临界点的上确界，取并即有

$$
             (V_{\bar\lambda},\in,P\cap V_{\bar\lambda})
                            \prec (V_\lambda,\in,P).
$$

在 $V_{\bar\lambda+1}$ 中重算递归，结果恰为 $P\cap V_{\bar\lambda}$。这是因为上述初等性可直接检验每行相对化后的固定后继公式，极限行则由交的定义确定。$t_*$ 在每个分量临界点以下，且在小结构仍由同一最小性定义给出。因此

$$
                            \bar W=W\cap V_{\bar\lambda}.
$$

这样 [主稿 10](../main/10-canonical-transfer.md) 的小端识别所需的三个性质，即秩截段一致、低层的可数闭和外部 club 谓词在低层可取，都保留下来。

本稿只得到了 $W$ 内部的全体集合博弈结论。若更高模型的秩 $\lambda$ 恰为 $W$，则它对 $W$ 中板和获胜集也有这些证书。尚不能直接断言对高模型中每个无界秩的获胜集也有同样的结论。
