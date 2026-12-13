# 先行工作对照与发表取舍

核查日期：2026 年 12 月 13 日。这里的“未找到”指在下面列出的主要资料和公开检索中没找到同一陈述，不等于证明无人提出。

| 八轮成果中的候选 | 已有的最接近内容 | 发表判断 |
| --- | --- | --- |
| 第六、七轮：固定整段 Tate 根域、指定的 251 个 θ 值和同一个单位的极限层 | [Valentim 的 43 处样例](https://github.com/adrianvalentim/Mochizuki-ABC-formalization/blob/0cf5c74abc0b2b83319e61f7ce75912fd0d48387/FULL_MARKING_EXAMPLE.md) 已给固定乘法 pilot 且同时放大各标签全壳的变换；[Hoshi–Nishio](https://www.kurims.kyoto-u.ac.jp/~yuichiro/rims1931revised.pdf)、[Kondo](https://www.kurims.kyoto-u.ac.jp/preprint/file/RIMS1991.pdf) 已提供 Galois 自同构及其实现方法。 | **最适合独立预印稿。** 本稿增量是额外固定整个指定根域（其加法与乘法两种实现均逐点固定），仍同时固定一套预选 θ 点；一个共同的单位根即可在全部标签达到最低允许层，并给出至少 218 个可选单位根。没查到先行资料中的同一强化陈述；不用它论证原 IUT 允许这个变换。 |
| 第五轮：固定有限组 Legendre 有理函数，不能承担需要的逐素数补偿 | [LANA 的壳模型和 Wall](https://github.com/lana-agents/iut/blob/main/Iut/Wall/README.md) 已区分局部模型；Valentim 的 [研究方向](https://github.com/adrianvalentim/Mochizuki-ABC-formalization/blob/0cf5c74abc0b2b83319e61f7ce75912fd0d48387/RESEARCH_DIRECTIONS.md) 已有局部短缺与跨处补偿。 | **可继续写成范围很窄的定量技术札记。** 不宜把“某一有限函数类不足”表述成“排除 IUT 的修补”。不收入本篇。 |
| 第八轮：固定一个算例，给出两个必须改变的素处和定量赋值门槛 | [Valentim 的指定分量审计](https://github.com/adrianvalentim/Mochizuki-ABC-formalization/blob/0cf5c74abc0b2b83319e61f7ce75912fd0d48387/HULL_GLUING.md) 已给分量不变量及全局有效箭头问题。 | **是可复算的特例增量。** 门槛本身有用；所依据的分量障碍并非新的普遍定理，不单独包装为 IUT 反例。 |
| 第一至四轮和第七轮的其他部分：原壳与全纯包、归一化、仅凭体积恢复区域 | [LANA 的 VcI 对照](https://github.com/lana-agents/iut/blob/main/Iut/WallEquiv/VcI.md)、[抽象非推出定理](https://github.com/lana-agents/iut/blob/main/Iut/WallEquiv/NonDerivable.lean) 及 Valentim 的审计包含相关框架。 | 保留作研究记录和算例。不以此宣称首次发现原论文漏洞。 |

本仓库只发布第一项的英文数学手稿和有限算术复算。没有公开发布原对话、代理的全套工作日志或未核对的推论。
