# 扩张相等时比较图只差有限多个生成元

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

沿用 [104](104-sparse-comparison.md)。设 $G[\vec u]=G[\vec v]$，高度序列均非降无界。删头所得高度记 $\vec h=\vec d^{\,r},\ \vec g=\vec e^{\,s}$，两侧分别用记号

$$
 \begin{array}{c|c|c|c|c}
      &\text{保留位}&\text{保留位枚举}&\text{遗漏位枚举}&\text{有限积种子}\\ \hline
  \vec h & A & a & c & b_i\\
  \vec g & B & b & d & \beta_i
 \end{array}
$$

其中 $b(n)$ 指保留位下标，$b_i$ 指一张图。令 $X[A]=(V_{\lambda_*+1})^{P[A]}$，$X[B]$ 同理。

## 1　同一个源条件下同时读两个方向

取两边的名字，依 103 §1 取各自有读名表的实际条件。于是有地面表 $(F^0_j),(H^0_i)$，每项只读有限个输入，使

$$
                  v_j=F^0_j(\vec u),\qquad u_i=H^0_i(\vec v).
$$

把右侧看成对整列的运算，实际只用各自的有限前缀。再取 $\vec u$ 经过的一个更强条件，在其下同时强迫

$$
   \dot v_j=F^0_j(\dot{\vec u}),\qquad
   \dot u_i=H^0_i(F^0(\dot{\vec u}))\qquad(i,j<\omega).
$$

这是地面名字组成的一个断言，在实际扩张成立。这里没有要求对任一源列及任一目标列，先前选取的两个条件彼此自动对应。

从这个条件出发取 $r$ 和 $s$，按 103 得表 $F_j$，再按 104 取

$$
                  R:P[B]\longrightarrow P[A],\qquad
                       R\Pi_B=\Pi_A .
$$

对所有 $j<\omega$，沿 $\Pi_A$ 施于 $F_j$ 并代入相应前缀种子，所得值记为 $Y_j$。当 $j\ge s$ 时，$Y_j=R(\beta_{j-s})$。当 $j<s$ 时，取统一有限 $m$ 使各 $Y_j$ 只用了前 $m$ 个 $b_i$。在源侧的所有有限积上，第二个强迫等式逐项几乎处处成立。否则有某个有限积正的坏集合，它与条件树的该层相交，在这样一个结点下强迫等式失败。故用 104 式 (2) 得

$$
               b_i=\Pi_A(H^0_{r+i})(\vec Y)\qquad(i<\omega),        \tag{1}
$$

仍只代入该函数需要的有限段。

把有限次求值合并，由 104 的生成式得到

$$
    \boxed{\qquad
          P[A]=\{R(f)(b_0,\ldots,b_{m-1}):
                            f\in P[B],\ \operatorname{dom} f=X[B]^m\}.
          \qquad}                                                 \tag{2}
$$

具体地，各 $Y_j$ 的来源是 $R$ 的值域或该值域里函数在前 $m$ 个种子上的求值。原 $\Pi_A$ 的值域也在 $R$ 的值域中。替代 (1)，逐项把有限次函数合成写在 $P[B]$ 中，便能表示所有 $b_i$ 和 104 生成式的全部对象。无定义处可填默认值。对 $X[A]$ 中的值，还可要求 $f$ 的值域在 $X[B]$。

## 2　把图放到同一个第二极限上

写

$$
       S=q_{0,\omega}|P:P\to P_\omega,\quad
       X_{**}=S(X_*),\quad t_j=t_j^\omega,\quad
                  e_A=I_0^A:P[A]\longrightarrow P_\omega
$$

为第二轮的全极限和稀疏极限，$e_B$ 同理。由 [迭代 55 式 (3)](../iterations/55-bounded-seed-factors.md) 及 [24 式 (9)](24-finite-factorization.md)，

$$
          e_A\Pi_A=e_B\Pi_B=S,\qquad
             \Pi_A|S[P]=\Pi_B|S[P]=\mathrm{id}.
$$

两张稀疏图均固定 $X_{**}$ 和 $S(k|W)$。故 $R$ 保持 $P_\omega=L(X_{**})$ 的定义，且

$$
        \rho=R|P_\omega:P_\omega\longrightarrow P_\omega,\quad
        \rho|S[P]=\mathrm{id},\qquad
                    \rho(t_{b(n)})=t_{a(n)}.                      \tag{3}
$$

末式因 $R$ 把保留的整条标准列送到另一侧的保留列。由 $e_A|X[A]$、$e_B|X[B]$ 均按对应保留列从低图计算，且这些计算在各自的源模型内进行，见 [迭代 09](../iterations/09-first-limit-enlargement.md)，有

$$
                     e_A R(x)=\rho e_B(x)\qquad(x\in X[B]).        \tag{4}
$$

本节仅在这个低层用 (4)。在高层上只使用 $R\Pi_B=\Pi_A$ 和 (3) 等已给的等式。

由 [迭代 46 §1](../iterations/46-pullback-bases.md)，

$$
             e_A(b_i)=g_{A\cap c_i}(t_{c_i}),
          \qquad g_F=\bigcirc_{j\in F}^{\nearrow}t_j^+ .          \tag{5}
$$

这里正是该稿中用 $\Pi_{A\cup(c_i+1)}(k_{c_i}|W)$ 定义的低图。选 $N$ 使 $i<m$ 时 $c_i<N$。将 (1) 沿 $e_A$ 取像，其中

$$
 e_A(Y_j)=
   \begin{cases}
     S(F_j)\big((e_A(b_i))_{i<l_j-r}\big)&j<s,\\
     \rho(e_B(\beta_{j-s}))&j\ge s .
   \end{cases}
$$

因此所有 $e_A(b_i)$ 都由 $\rho[P_\omega]$ 和 $t_0,\ldots,t_{N-1}$ 用有限次求值生成。这里 $S(F_j),S(H^0_{r+i})$ 都被 $\rho$ 固定，故不要求 $e_A$ 与 $R$ 在任意高参数上交换。

由 (3)，每个 $t_j,\ j\in A$ 已在 $\rho$ 值域。对 $j=c_i\notin A$，用 (5) 在 $X_{**}$ 中逐步取唯一原像，便得到 $t_j$。这个运算是一张只用 $X_{**}$ 和有限自然数编码的地面函数，已在 $\rho$ 值域。最后用第二轮的标准种子生成式 $P_\omega=\{S(f)(t_0,\ldots,t_{n-1})\}$，得到

$$
       \boxed{\quad
          P_\omega=\{\rho(f)(t_0,\ldots,t_{N-1}):
                        f\in P_\omega,\ \operatorname{dom} f=X_{**}^N\}.
       \quad}                                                      \tag{6}
$$

所以两扩张相等时，比较图在同一极限上的自嵌入满足 (3) 和 (6)。它的全部生成元可取为**固定有限个原始根**。还可把 (6) 中所用的 $t_j$ 缩到 $j\in N\setminus A$。

这些等式并未证明 $\rho$ 的低图属于 $P_\omega$。例如 $R$ 在 $\lambda_*$ 以下一般有运动，但 $\rho$ 固定 $\lambda_*$ 及整个 $S[P]$ 中的序数。不能把 $\rho$ 当作 $P_\omega$ 内临界列共尾的 I1 图处理。
