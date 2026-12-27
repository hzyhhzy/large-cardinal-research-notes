# 98　所有延长都把同一个可数共尾序数看成正则

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

设 [89](89-shifting-over-all-high-parameters.md) 的 $\mathsf{PredCover}(L,U)$。沿用 [95](95-full-order-type-at-crossings.md) 的 $K_c$ 和 [96](96-well-founded-extender-from-cover.md) 的 $\delta$。则

$$
       L<K_L<\delta,\qquad \operatorname{cf}(K_L)=\omega,
       \qquad
       N_W\models\text{“}K_L\text{ 是正则基数”}
                                                               \tag{1}
$$

对于 [97](97-many-models-one-well-founded-height.md) 中**每个**满足外部编号条件的 $W$ 成立。该序数和这些延长的序数高度都与 $W$ 无关。

## 一　统一的序数码

先说明在 $M_c=V_{c+\theta}$ 内可以统一给出一个预良序 $R_c$，其真实序型为 $K_c$。这里只用 $c=L$ 或 $c=a=\operatorname{crit}(t)$，$t\in\mathcal T_E$。

$\mathcal W_c$、相应比较关系 $\lhd$ 和全体 $c$ 完备超滤 $\mathscr U_c$ 的定义，都只须在 $c$ 以上取有限余量。函数商良序可直接对函数的子集检验。对 $a$ 而言 $\mathscr U_a\subseteq\mathcal W_a$，见 95 第一节。对 $L$ 沿 $t$ 搬运同一有界秩检验即可。比较秩 $\rho_c$ 本身可能很高，但**比较秩值大小**的关系 $\preceq$ 是唯一满足

$$
      B\preceq C\quad\iff\quad
        \forall B'\lhd B\ \exists C'\lhd C\quad B'\preceq C'
$$

的关系，存在和唯一性由 $\lhd$ 良基归纳得到。此式恰刻画 $\rho_c(B)\le\rho_c(C)$。这个关系是 $\mathcal W_c^2$ 的子集，仍在有限秩余量内。

将 $\preceq$ 限制到满足 $\exists C\in\mathscr U_c\ B\preceq C$ 的那些 $B\in\mathcal W_c$，即得 $R_c$。一个良基关系的已有秩值向下没有缺口，故

$$
                       |R_c|=K_c,\qquad t(R_a)=R_L .
$$

在 $a$ 处该序型是可数共尾的基数，由 95 及其所引的旧稿 25。这两件事都可在预良序的等价类商上检验，所需序列和可能的部分满射只有有限秩余量。沿 $t$ 得 $K_L$ 是可数共尾的基数。

## 二　在所有序数商中找到这个点

令 $k:V_L\to L$ 在适用的封闭高度 $b<L$ 返回 $K_b$，其余处返回零。适用条件包括 $\mathscr U_b\subseteq\mathcal W_b$，且用 $V_L$ 中的固定定义计算。则在 96 的序数商中，

$$
                              [k,L]=K_L .
                                                               \tag{2}
$$

证明如下。在 $V_a$ 上用同一定义得 $k_0$，故 $t(k_0)=k$。低处项 $[k_0,a]$ 的实际求值为 $K_a$。令 $f$ 如 96 第四节，在预良序码处返回序型，并用 $f_0$ 表示低处版本。由 $|R_a|=K_a$，低处 $[k_0,a]=[f_0,R_a]$。且每个低处序数项若严格小于这一项，就等于某个 $[f_0,R_a\restriction z]$，其中 $R_a\restriction z$ 指 $z$ 以下的严格初段。因为实际求值是某个 $\beta<K_a$，必有 $z$ 在此序位。两条均能用项之间的比较和等价关系在第一类中检验，故沿 $t^*$ 搬运。不同初段的序型比较在商内外相同，见 96 第四节。因此全部较小项的序型正是 $|R_L|=K_L$，证得 (2)。

由低处 $K_a>a$ 以及序数种子在商中的位置，也有 $L<[k,L]<\delta$。

## 三　低处几乎处处没有内部共尾证据

固定 97 的一个 $W$ 及其外部编号 $h:L\times I\rightharpoonup W$，$I\in V_L$。则

$$
       \{a<L: W\models\text{“}K_a\text{ 是正则基数”}\}\in U,
                                                               \tag{3}
$$

其中可只考虑 86 的入射图临界点。这里 $K_a$ 是外界事先计算好的序数。

反设在 $U$ 大集上 $W$ 有从某个较小序数到 $K_a$ 的共尾函数。对每个这样 $a$ 取最小的 $\xi(a)$，使某个 $h(\xi(a),z)$ 给出这类函数。由 96 第二节 $U$ 对 $I$ 编号的交封闭，于是有一个 $z\in I$ 在 $U$ 大集上同时适用。得到一张外界的统一函数表 $G:L\to V_L$，在这些位置给出共尾函数，其余处填空。

用 95 式 (2) 取一个符合要求的 $a$，有 $G(a)\in H_0$。其定义域为某个 $\alpha<K_a$，故 $\alpha\in H_0\cap K_a=s_1^t$。于是每个 $\xi<\alpha$ 都在 $H_0$，每个 $G(a)(\xi)$ 也在 $H_0\cap K_a$，不可能共尾。此处还使用了共尾性在传递模型间对给定函数与序数绝对。证得 (3)。

现在 $D_L$ 在 $L$ 上给出 $U$。取 (2) 中的同一项为参数，对 (3) 用 97 的真值定理，即得所有 $N_W$ 都满足 (1) 末项。

## 四　合在一起正好失去一项幂集

令 $N$ 为所有满足 97 外部编号条件的传递 $N_W$ 的并。则 $N$ 传递，并且

$$
            \mathcal P(L)\subseteq N,\qquad
            \mathcal P(L)\notin N .
                                                               \tag{4}
$$

给定 $A\subseteq L$，用 $W=L_L[A]$，以 $A$ 作谓词。97 的真值定理对该谓词也成立。在延长里对集合 $L$ 用带该谓词的分离，得到 $A^*\cap L=A$，故 $A\in N_W$。

反过来，由 (3) 和 $K_a$ 的实际可数共尾性，$W$ 在 $U$ 几乎所有这些 $a$ 都缺少一条真实的从 $\omega$ 到 $K_a$ 共尾的函数。这些函数可用序数对编码为 $L$ 的有界子集，编码、解码可按先比最大坐标再比字典序的统一序数配对来做。因 $W\prec N_W$ 为实际包含，$N_W$ 在每个 $\alpha<L$ 都有

$$
                         V_\alpha^{N_W}=V_\alpha^W.
$$

所以 $N_W$ 同样缺少这样的有界编码。若 $\mathcal P(L)$ 是其中某座 $N_W$ 的元素，传递性会要求它含有全部这些编码，矛盾。

故 $N$ 在 $L$ 处不满足幂集公理。这个并包含 $V_L$ 的每个元素，甚至包含 $L$ 的每个子集，却不能充当完整传递 ZF 目标。它也不等于 96 中所有项的商。后者是否在全部项上外延或满足完整真值定理，仍需另外判断。
