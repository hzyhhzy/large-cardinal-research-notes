# 101　两条初等转移和它们各自的良基直极限

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

设 [100](100-extensionality-and-elementary-hulls.md) 的 $\mathsf{ExtCover}(L,U,E)$。本篇给出两条同时运行的图系。每一阶段都是同一座真正的传递 ZF 模型，但两条路在不同序数上开始移动，最后分别复原原来高度和一个更高的高度。

## 一　两种目标

令 $B$ 为全部项结构 $\mathcal Q_E$ 的传递坍缩，$\delta$ 如 96。则

$$
       V_L\prec B,\qquad M_L\in B,\qquad
       V_{L+\theta}^B=M_L,\qquad
       \operatorname{Ord}\cap B=\delta,\qquad
                   \Lambda(L)<\delta<\Theta(M_L).
                                                               \tag{1}
$$

常值项给出实际包含，有界秩的种子给出完整的 $M_L$。这是 96、100 与传递性直接给出的。$B$ 是 ZF 模型，计算 $K_L$ 的有界码无误，因此 $B$ 也看到 $K_L$ 可数共尾，见 98。特别，97 的每一座 $N_W$ 都是 $B$ 的传递子集，但都不是 $B$ 的初等子结构。

对 $t\in\mathcal T_E$，记 $a=\operatorname{crit}(t)$，令 $B_t$ 为源端 $E^t$ 的全部项的坍缩，即 100 的 $H(t)$ 的传递坍缩。则

$$
         V_a\prec B_t,\qquad V_{a+\theta}^{B_t}=M_a,\qquad
         \Lambda(a)<\delta_t:=\operatorname{Ord}\cap B_t
                                           <\Theta(M_a).
                                                               \tag{2}
$$

$V_a\prec B_t$ 也可由 $V_a\prec V_L$ 及 $V_a\subset H(t)\prec V_L$ 看出。两端高度界可直接在实际求值上重复 96 第四节，不要求在 $a$ 处另有覆盖。

## 二　升高种子和保留种子

对 $t<s$ 写 $r=s^{-1}t$，在同一对模型间有两张真实初等图

$$
  \begin{array}{lll}
     d_{ts}: B_t\prec B_s,&
         [f,x]\longmapsto[r(f),r(x)],\\
     c_{ts}: B_t\prec B_s,&
         [f,x]\longmapsto[r(f),x].
  \end{array}                                                   \tag{3}
$$

第一张由 $r(E^t_j)=E^s_j$ 逐项得到。关于商的任意固定公式可按代表和 96 的等价、成员关系翻译成带表谓词的第一类公式，再用 90 第一节对 $r^*$ 的保持。它在 $M_a$ 上就是 $r$，故临界点 $a$，把 $a$ 送到 $b=\operatorname{crit}(s)$。

第二张由 $H(t)\subseteq H(s)$ 的实际包含得到。因为 $s(r(f))(x)=t(f)(x)$，这正是该包含经两边坍缩后的写法。两生成集都初等于 $V_L$，故它也是初等图。此图在 $M_a$ 上逐点恒等。

两种图各自满足三角等式。相应极限图为

$$
       d_t:B_t\prec B,\quad [f,x]\longmapsto[t(f),t(x)],
       \qquad
       c_t:B_t\prec V_L,\quad [f,x]\longmapsto t(f)(x).
                                                               \tag{4}
$$

每个 $B$ 的项代表都可把函数与种子一起放入一张 $t$ 的像，故 $d_t$ 的像之并为 $B$。同样 $c_t$ 的像之并为 $V_L$，因为临界点无界且种子部分完整。因此这两张图分别给出两套图的初等直极限，无须假设良基性。由 $V_L\prec B$，$c_t$ 也可看成通往 $B$ 的初等图。

## 三　第二条路的临界点

令 $\sigma_t=\Theta^{B_t}(M_a)$。则

$$
\begin{gathered}
     \operatorname{crit}(c_t)=\sigma_t,\qquad
                  c_t(\sigma_t)=\Theta(M_a),\\
     \operatorname{crit}(c_{ts})=\sigma_t,\qquad
                  c_{ts}(\sigma_t)=\Theta(M_a),\\
     \Lambda(a)<\sigma_t<\delta_t<\Theta(M_a)<b .
\end{gathered}                                                   \tag{5}
$$

先看 $H(t)\cap\Theta(M_a)$，这是一个序数。若 $\beta$ 在该交内，在 $V_L$ 有 $M_a$ 的子集到 $\beta$ 的满射。因 $M_a\in H(t)$ 且 $H(t)\prec V_L$，有一张这样的满射在 $H(t)$，每个输入都在其中，故每个输出也在其中。又 $\Theta(M_a)$ 自身在 $H(t)$ 中，坍缩后恰是 $\sigma_t$。由 (2) 知 $\sigma_t<\Theta(M_a)$，故 $c_t$ 的第一行成立。因为 $b$ 封闭且 $a+\theta<b$，有 $\Theta(M_a)<b$，从 $c_sc_{ts}=c_t$ 得第二行。

最后在 $B_t$ 内，$M_a$ 的全部有界秩预良序码都在其中，计算 $\Lambda(a)$ 与外界相同。它们按序型计算给出从 $M_a$ 的子集到 $\Lambda(a)$ 的满射，故 $\Lambda(a)<\sigma_t$。同理 $\Lambda(L)<\Theta^B(M_L)<\delta$。

这里还有一项实际内含性。对 $t<s$，有 $B_t\in V_b\subset B_s$，因为其秩由 (2) 和 (5) 受控。这个实际包含无需和 (3) 中任一张非平凡图相等。

## 四　同一有限前缀之上的临界点共尾

可先取任一仍给出全部覆盖的 $\mathcal H\subseteq\mathcal T_E$。则仍有给出全部覆盖的一批 $t\in\mathcal H$，使对每个 $m<\omega$ 都成立

$$
  \sup\{\sigma_v:v\in\mathcal H,\
          \operatorname{crit}(v)=a,\ U_v=U_t,\
                 E^v\restriction m=E^t\restriction m\}
                         =\Theta(M_a).
                                                               \tag{6}
$$

将各个 $a<L$ 处按 $D$ 和有限前缀索引的上述上确界表编码为 $G:L\to V_L$。要求 $t\in\mathcal H$ 的像包含这个 $G$，不破坏任何小批覆盖。由 95 式 (2)，$G(a)\in H(t)$。又 $U_t$、$E^t\restriction m$ 都在 $M_a\subset H(t)$。所以该上确界属于 $H(t)$。若严格小于 $\Theta(M_a)$，由第三节必严格小于 $\sigma_t$，但 $t$ 自己符合这项要求，矛盾。

## 五　缺失的整张参数表

必须有 $E\notin B$。若在其中，由 $M_L\in B$ 可按 96 在 $B$ 内构造完整的项集及其关系。所有成立于外部的有界公式在这份数据上不变，且外部良基性保证内部也良基。取序数项的序型，$B$ 内会得到真正的 $\delta$，与其高度矛盾。同理 $E^t\notin B_t$。这说明尽管 $B$ 含每张 $E_j$，甚至含有每个单独谓词 $X\subseteq V_L$ 的整份 $E(X)$，仍不能对所有 $X$ 一起收集这些值。后一项可将 $E(X)$ 看成 100 的扩张谓词在 $M_L$ 上的分离集。
