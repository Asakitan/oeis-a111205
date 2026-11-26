# 相邻平方数的间距与区间内整数的公因数

**署名：** Chain.Ren · 独立研究  
**版本：** [proof-v1.0.0](https://github.com/Asakitan/oeis-a111205/releases/tag/proof-v1.0.0) · 2026-11-27（Australia/Sydney）  
OpenAI Codex 实质参与了推导、写作和复核。

[Cino Hilliard 的 A111205](https://oeis.org/A111205) 收录满足下述条件的非平方合数 $k$：夹住 $k$ 的两个相邻平方之差与 $k$ 有大于 1 的公因数。原题猜想此集合无限。令
$$g(k)=\gcd(k,2\lfloor\sqrt k\rfloor+1).$$

**定理。** 原集合无限，且截至 $X$ 的项数为
$$\left(1-\frac8{\pi^2}\right)X+O(\sqrt X\log(2X)).$$
更一般地，对每个固定奇数 $d\ge1$，$\{k\ge1:g(k)=d\}$ 的自然密度恰为 $8/(\pi^2 d^2)$；偶数 $d$ 不会出现。

## 一个不需要渐近理论的构造

取 $r=3j+1$，$j\ge1$，令 $k=r^2+2$。因 $0<2<2r+1$，它严格位于 $r^2$ 和 $(r+1)^2$ 之间。$k$ 和两个平方之差 $2r+1$ 均被 3 整除，且 $k>3$。这给出无限多个不同的非平方合数。

## 每个完整区间正好扫过一套剩余系

对 $r\ge0$，从 $r^2$ 到 $(r+1)^2-1$ 恰有 $m=2r+1$ 个连续整数。它们模 $m$ 的剩余数不重不漏。若 $d\mid m$，其中与 $m$ 的最大公因数为 $d$ 的个数是 $\varphi(m/d)$（$\varphi(1)=1$）；若不整除则为零。取 $R=\lfloor\sqrt X\rfloor$，先计 $0\le k<R^2$。固定奇数 $d$ 后，这些区间的总数恰为
$$\sum_{\substack{t\le(2R-1)/d\\ t\ \mathrm{奇}}}\varphi(t).$$
只需增删 $O(R+1)$ 个整数便可换成 $1\le k\le X$。

## 奇数欧拉函数的求和

由 $\varphi(t)=\sum_{e\mid t}\mu(e)t/e$ 及前 $j$ 个奇数的和为 $j^2$，对 $Y\ge1$ 有
$$
\sum_{\substack{t\le Y\\t\ \mathrm{奇}}}\varphi(t)
=\sum_{\substack{e\le Y\\e\ \mathrm{奇}}}\mu(e)
    \left\lfloor\frac{Y/e+1}{2}\right\rfloor^2
=\frac{Y^2}{4}\sum_{e\ \mathrm{奇}}\frac{\mu(e)}{e^2}+O(Y\log(2Y)).
$$
最后一步逐项取整的误差为 $O(Y/e+1)$，无穷级数尾部乘 $Y^2$ 为 $O(Y)$。由绝对收敛的欧拉乘积及 $\zeta(2)=\pi^2/6$，奇数级数为 $1/((1-2^{-2})\zeta(2))=8/\pi^2$。代入 $Y=(2R-1)/d$ 并用 $R^2=X+O(\sqrt X)$，得固定 $d$ 下的计数为 $8X/(\pi^2 d^2)+O_d(\sqrt X\log(2X))$。偶数 $d$ 不整除任何 $m$，故其计数为零。

最后，平方端点满足 $\gcd(r^2,2r+1)=1$。当 $r\ge3$ 时区间内每个 $k\ge r^2>2r+1$，如 $g(k)>1$ 就必为合数。$r<3$ 时只须剔除素数 3 和 5。因此从全部正整数中扣去 $d=1$ 的计数以及这两个有限例外，就得到题首的渐近式。∎
