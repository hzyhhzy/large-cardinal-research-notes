# 相对 HOD 的第二步仍可用小强迫，并保留一段 Woodin 基数

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

令 $W$ 满足 ZF、DC 和 $\mathrm{AD}_{\mathbb R}$。这一稿暂时不需普遍弱准确定性。记 $\Theta=\Theta^W$，取任意 $s\subseteq\xi<\Theta$。定义

$$
        H_s=\mathrm{HOD}^W_{\{s\}},\qquad
        M_s=\mathrm{HOD}^W_{\{s\}\cup\mathbb R}.
$$

前者允许一个固定的序数集 $s$，后者再允许任意有限多个实数作为参数。$H_s$ 有 AC。$\mathbb Q$ 为可数长实数列按末端延拓的偏序，$G$ 在 $W$ 上泛，$T_s=M_s[G]$。

**结论。** $T_s$ 是 $\mathrm{HOD}^W$ 通过先后两步集合强迫得到的扩张，两次强迫在各自模型中的势都是小于 $\Theta$ 的序数。$T_s$ 有 ZFC、CH，与 $W$ 有相同的实数。对 $W$ 的 Solovay 序列中所有充分大的后继项 $\lambda<\Theta$，$T_s$ 认为 $\lambda$ 是 Woodin。这些 $\lambda$ 在 $\Theta$ 以下无界。这里不预设 $\Theta$ 在 $T_s$ 中正则。

## 1. 实数集的一个统一界

固定任意参数 $a$。存在一个 $F\subseteq\mathbb R$ 对任何实数 $r$ 都不属于 $\mathrm{OD}^W(a,r)$。的确，关系

$$
                         y\notin\mathrm{OD}^W(a,x)
$$

对每个实数 $x$ 的截面非空，否则从相对定义码得到实数良序。由 $\mathrm{AD}_{\mathbb R}$ 有一个统一化函数。其图若由 $a,r$ 和序数定义，在 $r$ 处求值即矛盾。用固定的实数对编码此图作 $F$ 即可。这也见 [Caicedo 等，Remark 2.5](https://escholarship.org/content/qt22q4k0f6/qt22q4k0f6_noSplash_8a4e3836ed856c0922e711e2fc293366.pdf#page=10)。

若 $A\subseteq\mathbb R$ 属于某个 $\mathrm{OD}^W(a,r)$，则 $A\le_W F$，其中 $\le_W$ 表示连续逆像。否则按 Wadge 引理，$\mathbb R\setminus F\le_W A$，用连续函数的实数码再并入 $r$ 就与 $F$ 的选取矛盾。因此所有这类 $A$ 都可由实数索引。特别是其中任何一列互异集合的序型都小于 $\Theta$，因为从规约函数码可满射到这列集合的下标。

由同一事实，$\Theta$ 必为 Solovay 序列的极限项。若为起点或后继，则有一个固定实数集 $a$ 使每个实数集都能从 $a$、某个实数和序数定义，见 [Caicedo 等，Remark 2.1](https://sites.math.rutgers.edu/~gs481/aim-pmax-square.pdf#page=6)，矛盾。

## 2. 第一次强迫

由 Woodin 的 Vopěnka 代数引理，[Caicedo 等，Lemma 2.2](https://sites.math.rutgers.edu/~gs481/aim-pmax-square.pdf#page=6)，存在 $\mathrm{HOD}^W$ 中的完全布尔代数 $B$ 和其上的泛型 $K\in W$，使

$$
                         H_s=\mathrm{HOD}^W[K].
$$

该引理给 $|B|^W$ 的上界为大于 $\xi$ 的第一个 Solovay 序列成员，故严格小于 $\Theta$。在 $\mathrm{HOD}^W$ 中取 $B$ 的一个良序，序型仍严格小于 $\Theta$。若不然，就会在 $W$ 中产生从实数到 $\Theta$ 的满射。因此第一次强迫在使用它的模型中也有相应的序数大小界。

## 3. 用正规开集的序数码表示第二次强迫

$\mathbb Q$ 在 $M_s,W$ 中相同。每个条件都可用一个实数编码，编码一个自然数子集上的可数良序及各位置的实数即可。它可数闭，在 $W$ 上强迫不增加实数。令 $g=\bigcup G$，则 $g:\omega_1\to\mathbb R$ 是满射。照 [70 第 2 节](70-hod-universal.md) 的有界定义表论证，$T_s$ 有 AC 和 CH。

在 $W$ 中看 $\mathbb Q$ 的正规开代数。只保留其中属于 $\mathrm{OD}^W(s)$ 的元素，记这一族为 $\mathcal B$。用相对序数定义的最小码给它排序，取序数 $\eta$ 和依次枚举 $i\mapsto U_i$。这些正规开集本身可能含有不属于 $H_s$ 的条件，但在 $\eta$ 上以序数编码的布尔运算和偏序均属于 $H_s$。记编码代数为 $B_s$。它在 $H_s$ 中完全，因为 $H_s$ 中一组下标所对应元素在全代数中的并上确界仍从 $s$ 和序数定义。将每个 $U_i$ 沿固定的实数编码拉回，得到一列互异的 $\mathrm{OD}^W(s)$ 实数集。故第 1 节给出 $\eta<\Theta$。

令

$$
                       K_s=\{i<\eta:G\cap U_i\ne\varnothing\}.
$$

这是 $H_s$ 上的 $B_s$ 泛型。有限布尔运算由传统的正规开代数解释保持。若 $D\in H_s$ 是正元素的稠密集，则 $\bigcup_{i\in D} U_i$ 在 $\mathbb Q$ 中稠密。否则其正规开上确界的补是非零的 $\mathrm{OD}^W(s)$ 元素，故本身有一个下标，与 $D$ 稠密矛盾。于是 $K_s$ 交 $D$。枚举 $i\mapsto U_i$ 属于 $M_s$，其图从 $s$ 和序数定义，所有条件均有实数码。因此

$$
                             H_s[K_s]\subseteq T_s .              \tag{1}
$$

## 4. 同一泛型已能恢复全部第二步对象

给 $T_s$ 中任意 $A\subseteq\beta$，$\beta$ 为序数。取一个 $\mathbb Q$ 名字 $\tau\in M_s$，值为 $A$。名字 $\tau$ 在 $W$ 中由 $s$、某实数 $r$ 和序数定义。用固定的定义和固定序数参数在 $W$ 中作一个 $\mathrm{OD}^W(s)$ 的表

$$
                            x\longmapsto\tau_x
$$

遍历实数参数。定义不唯一或所得不是名字时补空集，保证 $\tau_r=\tau$。取 $i<\omega_1$ 满足 $g(i)=r$。

对 $\alpha<\beta$，在 $W$ 中取 $\mathbb Q$ 的下述布尔值

$$
   \left\|\,\exists x\in\check{\mathbb R}\
           \bigl(\dot g(i)=x\ \land\
                 \check\alpha\in(\tau_x)^{\dot G}\bigr)\,\right\|.
                                                                    \tag{2}
$$

式 (2) 的名字求值只作简写。也可对每个地面 $x$ 先取两个通常的强迫布尔值的交，再在全正规开代数中取上确界。$\mathbb Q$ 不添实数，$g(i)$ 是某个确定的旧实数。所得布尔值属于 $\mathcal B$，因为 (2) 所用的整表和 $\dot g$ 均从 $s$ 和序数可定义。记其下标为 $b_\alpha$。整列 $\langle b_\alpha:\alpha<\beta\rangle$ 都在 $H_s$ 中。于是

$$
                           A=\{\alpha<\beta:b_\alpha\in K_s\}.
$$

这证明 $T_s$ 的任意序数子集都属于 $H_s[K_s]$。由于 $T_s$ 有选择，任意集合可用传递闭包上的良基外延关系编码为某个序数子集。对其作传递坍缩就得 (1) 的反向包含。

这里用到了 $r$ 可以由 $g$ 的一个序数下标指定。只证明每个名字分别能放进某个小强迫扩张，并不能直接得到两个完整模型的相等。

## 5. 保留的 Woodin 基数

在 ZF、DC、AD 下，每个 Solovay 后继项均为 HOD 的 Woodin 基数，见 [Sargsyan，Theorem 0.10，归于 Woodin](https://sites.math.rutgers.edu/~gs481/memo1111.pdf#page=16)。对 $W$ 使用这一结论。取序列中高于前面两次强迫的序数大小界的任一后继项 $\lambda$。先在 $\mathrm{HOD}^W$ 中，再在 $H_s$ 中应用小强迫保持 Woodin 基数的定理，见 [Dimopoulos，Theorem 1.1](https://arxiv.org/pdf/1711.02962#page=1)，就得 $\lambda$ 在 $T_s$ 仍为 Woodin。

由第 1 节，任给这些界，上方至少还可取任意有限多个这样的后继项。此处没有从 Solovay 序列一定有极限长度，推断它必长于 $\omega$。
