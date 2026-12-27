# 高基数上一个 HOD 的 club 同时避开全部新 $N$ 的规范平稳分拆尾部

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

这是 [30](30-hod-separation.md) 的一个加强。它指出外层 HOD 与内层各个实数集参数 HOD 的一个具体差异。记号仍取自该文及 [27](27-new-hod.md)。

## 1. 结论

设 $E$ 是在超紧基数的超紧极限 $\lambda$ 处取得的塌缩或塔扩张，$M=N^E$，$H=\mathrm{HOD}^E$。对每个 $A\in\mathcal P(\mathbb R)^M$，置 $K_A=\mathrm{HOD}_A^M$。在 $M$ 中，用定义码良序固定 $K_A$ 的良序。任取足够高的 $E$ 强不可达 $\nu$。在 $K_A$ 中选择被该良序排在第一的分拆

$$
          \vec S^{\,A,\nu}=\langle S^{A,\nu}_\alpha:\alpha<\lambda\rangle
$$

使其为 $\{\beta<\nu:\operatorname{cf}^{K_A}\beta=\omega\}$ 到 $\lambda$ 个平稳集的分拆。这里要求分拆及所有平稳性断言在 $K_A$ 中成立。它存在，因为 $\nu$ 在 $K_A$ 强不可达，$\lambda$ 在 $K_A$ 也是基数。整个规则在 $M$ 中由 $A,\nu$ 定义，$\lambda=\omega_1^M$。

**命题。** 对每个充分高的 $E$ 强不可达 $\nu$，在 $H$ 中有一个 $\nu$ 的 club $D$，使

$$
  \forall A\in\mathcal P(\mathbb R)^M\ \exists\rho_A<\lambda\
      \forall\alpha\in[\rho_A,\lambda)\quad
                       D\cap S^{A,\nu}_\alpha=\varnothing.          \tag{1}
$$

更准确地说，可以对每个 $A$ 先选 $\rho_A$，它与 $\nu$ 无关。若一族 $A$ 共用 27 第 3 节的同一个有界塌缩初段，则这族可以取相同的 $\rho_A$。$\rho_A$ 在 $E$ 中可数。这里不要求所有实数集参数共用一个界。

特别地，对 $A=\varnothing$，分拆本身在 $H$ 中。因此 $H$ 认为，其中下标从某个序数起的每一项都不平稳。可取此界为 $\omega_1^U$。另一方面 $\mathrm{HOD}^M$ 认为分拆的每一项都平稳。

## 2. 一张序数图可以用于许多结构

固定 30 第 2 节的 $r,J=H[g],\mathbb P$，取 $\nu$ 高于该处的界。设 $U_0=U[H_\xi]$ 是 27 的一个允许初段，$A=A_0^{U[H]}$，$A_0\in N^{U_0}$。设 $\rho_A=\omega_1^{U_0}$。对任一在 $U_0$ 中超紧的 $\kappa$，$\rho_A<\kappa<\lambda$，在 $U_0$ 计算 $\kappa$ 塔在 $\nu$ 上的序数图

$$
                           b_{\xi,\kappa}=h_\kappa\upharpoonright\nu .
$$

可省去初段而令 $U_0=U$。其结果同样记入此族。因为 $\nu$ 强不可达且高于 $\lambda$，塔固定 $\nu$。有 $b_{\xi,\kappa}(\rho_A)=\kappa$。

取充分高的地面强不可达 $\theta>\nu$。用与 30 第 3 节相同的编码计算 $(K_A)_\theta$，加入 $\vec S^{\,A,\nu}$、$\nu$ 为常元，并将开头 $\nu+1$ 个位置依次留给全部不超过 $\nu$ 的序数。这个约定能直接用于原始结构和其 $\lambda$ 塔像，因为各个有关塔都固定 $\nu,\theta$。分拆的定义在取高塔像时仍为同一条定义。故由 [24 第 2 节](24-local-berkeley.md) 和 [26 第 2 节](26-fixed-parameters.md) 的比较，在 $E$ 中存在初等

$$
         e:(K_A)_\theta\longrightarrow (K_A)_\theta,\qquad
           e(\nu)=\nu,\qquad e(\vec S^{\,A,\nu})=\vec S^{\,A,\nu},
             \qquad e\upharpoonright\nu=b_{\xi,\kappa}.             \tag{2}
$$

因此在 $\nu$ 上要取闭包时，不必逐个 $A$ 收集解码后的大映射。

## 3. 同一个 club

30 的论证给出 $b_{\xi,\kappa}\in J$。还有一项同时性需要检查。在塔扩张情形未必能在 $E$ 内选择整个共同扩张的 $H$。只须把所有可用的初段都列入。具体地，对每个 $\xi<\lambda$，在 $E$ 内列出所有属于固定低秩段且在 $U$ 上为相应初段泛型的滤子 $L$。在每个 $U[L]$ 内，取所有相应 $\kappa$ 塔的 $\nu$ 上序数图。另加 $U$ 自身计算的图。所得图族 $\mathcal B$ 属于 $J$，因为 $r$ 可解码这些低参数，$U$ 可由其地面参数定义，而各序数图由统一的强迫关系给出。整个族及其成员都是遗传 $\mathrm{OD}_r^E$。指标数在 $J$ 中小于 $\nu$，因 $\nu$ 足够高且在 $J$ 为强不可达。

在 $J$ 中显然有一个 $\nu$ 的 club $C$，它的全部点对每个 $b\in\mathcal B$ 封闭。又 $J$ 是 $H$ 的大小小于 $\nu$ 的强迫扩张，故可取 $D\in H$ 为 $\nu$ 的 club 且 $D\subseteq C$。

给定 $A,\rho_A$ 和 $\rho_A\le\alpha<\lambda$，选相应 $U_0$ 中一个 $\alpha<\kappa<\lambda$ 的超紧基数。由 (2)，$e(\alpha)\ge\kappa>\alpha$。若有 $\beta\in D\cap S^{A,\nu}_\alpha$，则 $\beta$ 在 $(K_A)_\theta$ 中共尾度为 $\omega$，且 $e[\beta]\subseteq\beta$。故 $e(\beta)=\beta$。由 (2) 又有 $\beta\in S^{A,\nu}_{e(\alpha)}$，与不交性矛盾。这就得到 (1)。

## 4. 适用范围

同一个 $D$ 还给出如下结论。若 $f\in (K_A)_\theta$ 是从 $\nu$ 到 $\lambda$ 的函数，并且在 $M$ 中可以只用 $A,\nu,\theta$ 定义，则

$$
       f[\{\beta\in D:\operatorname{cf}^{K_A}\beta=\omega\}]
                                               \subseteq \rho_A .
$$

只须在 (2) 中把分拆常元换成 $f$。对每个固定公式和参数，适用的低塔图仍是同一族中的成员。不能在这里任意增加小于 $\lambda$ 的序数参数，取常值函数即可看出这个限制。
