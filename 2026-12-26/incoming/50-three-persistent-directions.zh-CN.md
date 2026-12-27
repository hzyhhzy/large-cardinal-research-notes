# 50　保留整张外图的第三种分歧，与前两种在同一族中相容

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

[49](49-persistent-high-forks.zh-CN.md) 的高处分歧可以和一个闭包要求同时成立。它使第二个首跳可变，且能把变化点推到任意给定的有界输入段以上。整个结果仍只用第一条方程和首跳集无界。

## 一　结论

使用 49 第一节的所有记号，先在 $\Gamma$ 上方再留一个首跳高度 $\Lambda$。令 J 为所有满足下列条件的 $V_\Gamma$ 初等自图 u 的集合，含恒等。

$$
         u|V_b=\mathrm{id},\qquad
         u(d)=d,\quad u(C)=C,\quad u(T)=T,\qquad
         u(P_d)=P_d,\quad u(P_C)=P_C .
$$

则可以要求 49 的同一个非空集合 $\mathcal Z$ 还满足

$$
              \boxed{\quad z\in\mathcal Z,\ u\in J
                              \ \Longrightarrow\ z\circ u\in\mathcal Z .\quad}
\tag{1}
$$

每次如此替换，以下所有数据保持。

$$
           z|V_b,\qquad v(z),\qquad
           p_z=z(P_d),\qquad z(P_C),\qquad z(\lambda_d).
\tag{2}
$$

特别地，保留的是整张 $p_z$，不局限于预先指定的谓词 Y。

有一个与 z 无关的无界集 $A\subseteq [b,d)$，含 b。对每个 $a\in A$、每个 $z\in\mathcal Z$，有

$$
   \sup\{z'(a):z'\in\mathcal Z,\ z'|V_a=z|V_a,\
                     \text{且保持 (2)}\}=d .
\tag{3}
$$

取 $a=b$ 就能在保留 (2) 的同时把 $z'(b)$ 取得任意高。取 $a>\alpha$ 则可让变化严格发生在任给输入段 $V_\alpha$ 之后。

## 二　把所有允许的右侧复合写进记录集

先在 b 处作 [49 第二节](49-persistent-high-forks.zh-CN.md) 的构造。底层候选 $\ell$ 仍在 $V_\Gamma$ 上，响应族 $\mathcal U$ 改在 $V_\Lambda$ 上并固定 $\Gamma$。起始强候选由 [41](41-capturing-prescribed-classes.zh-CN.md) 在高度 $\Lambda$ 上作，同时固定 $\Gamma$，然后把底层图限制到 $V_\Gamma$。首跳和 $\lambda_b$ 的像共尾的论证在增加一个固定首跳后完全相同。沿 $r=i\cdot k$ 检验时，真实的 i 固定两个高度。

对 $g=\ell(\beta)$，取 $J_g$ 为 $V_\Gamma$ 上逐点固定 $V_g$、并固定 $b,C,T,P_b,P_C$ 的全部初等自图。这个集合属于 $V_\Lambda$。它对复合封闭。每张 $u\in J_g$ 逐点固定 $V_g$，其中包括 $U$ 及全部 $s_n^\beta$，也固定 $\lambda_b$。最后一项可用 $P_C(f)(b)$ 的表示验证，因 $\beta<g$，所有 $f:\beta\to\beta$ 都被逐点保留。

设 N 是具有上述资格的全体候选。若 $\ell\in N$，$u\in J_g$，则

$$
      \ell\circ u\in N,\qquad
      v(\ell\circ u)=v(\ell),\quad
      p_{\ell\circ u}=p_\ell,\quad
      (\ell\circ u)(\lambda_b)=\ell(\lambda_b).
\tag{4}
$$

响应直接用原来的一族。底层捕获和真值检验也一样，因 $g,\ell(U),M_\ell$ 不变。这里不要求所有 $u\in J_g$ 自身都有测度支撑。

将 49 的记录集扩大为

$$
 S_\ell=\{a_\alpha(\ell\circ u): u\in J_g,\ \alpha<b\},
 \qquad a_\alpha(w)=(\alpha,w(\beta),v(w),w|V_\alpha).
$$

仍有 $S_\ell\subseteq V_b$。对每个响应 $t\in\mathcal U$，令 $m=t(\ell)$，这是 $V_\Gamma$ 上的实际图。像 49 第二节那样，$m\in N$，有 $m(\beta)=t(g)$，$m(\lambda_b)=t(\ell(\lambda_b))$。现在还得到

$$
        t(J_g)=J_{t(g)},\qquad t(S_\ell)=S_m,\qquad
        S_{\ell\circ u}\subseteq S_\ell\quad(u\in J_g).
\tag{5}
$$

第一式因为 $J_g$ 的整个定义在 $V_\Lambda$ 内，且除 g 外的参数都被 t 固定。第二式继而适用于像中新增的全部右侧复合。第三式用复合封闭。这就是多留一个高度的用途。

## 三　删除保持右侧闭包

照 49 第三节，以

$$
                   \{w(\lambda_b):w\in N_\xi,\ a\in S_w\}
$$

在 $K_b$ 是否有界判定记录 a 的失效，删除所有带失效记录的候选。由 (4) 和 (5) 的末式，每一阶段都对相应 $J_g$ 的右侧复合封闭。由 (5) 的中式，首次失效秩的低处预良序证明照用，所有额外捕获那张失效比较表的强候选都留在稳定集 $N_\infty$ 中。

对 $\ell\in N_\infty$，取其原始记录 $a=a_\alpha(\ell)$。有 $w\in N_\infty$ 使 $a\in S_w$，且 $w(\lambda_b)$ 任意高。若 $a=a_\alpha(w\circ u)$，换成 $w\circ u$ 即得保留原始记录的实际候选。它仍在 $N_\infty$，且上面的高值不变。故 49 的第二种分歧保持。

随后按 49 第四节只筛选首跳 g 和秩列 $v(\ell)$。由 (4) 可知筛选仍保留全部右侧闭包。沿 r 在 b 处求值即得 (1) 和 49 全部结论。此时上层响应可以在 $V_\Lambda$ 上取，限制到 $V_\Gamma$ 后就是 49 的响应。式 (2) 来自 (4) 和固定 $P_C$。

## 四　同一批变化点适用于所有图

令 A 为所有 $a\in[b,d)$，使 J 中临界点恰为 a 的图把 a 送到 d 以下共尾高处。由 49 的上层响应，$b\in A$。若 $u\in J$，把所有临界点为 b 的此类图 w 改成 $u\cdot w$。它们仍在 J，临界点为 $u(b)$，首跳 $u(w(b))$ 在 d 共尾。故 $u(b)\in A$，从而 A 无界。更一般地，$u[A]\subseteq A$。应用的初等性如 49 第二节。

固定 $a\in A$。将临界点为 a 的 u 置于给定 z 的右侧，所得图在 $V_a$ 上仍等于 z，且 $z(u(a))\ge u(a)$，故得 (3)。结合 49 的第二种分歧，任给

$$
             a\in A,\qquad \xi<d,\qquad \eta<K_d
$$

也能找到同一张 $z'\in\mathcal Z$，有

$$
              z'|V_a=z|V_a,\quad v(z')=v(z),\quad
              z'(a)>\xi,\qquad z'(\lambda_d)>\eta .
$$

先升高 $\lambda_d$ 的像，再用 (3) 即可。第一步可能改变 $p_z$，只有第二步保证原样保留整张外图。
