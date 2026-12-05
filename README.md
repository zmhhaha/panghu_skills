# Panghu Skills

集中管理 Panghu 服务使用的 Skill 内容源。评价 Skill 覆盖视频参考学习、动画实验室和正式制作。

## 当前分组

业务分组与用途分别记录。每类业务分别管理制作知识和评价方法。

| 业务组 | 评价 Skill | 现有评价范围 |
| --- | --- | --- |
| 图片/视频学习 | [图片学习评价](skills/evaluation/picture-learning-review/SKILL.md) | 参考、输出与基线的静态图像比较 |
| 图片/视频学习 | [视频学习评价](skills/evaluation/video-learning-review/SKILL.md) | 对应时刻的参考/输出/基线序列比较；源分析的候选片段发现另有原流程 |
| 动画实验室 / 效果库 | [效果评价](skills/evaluation/effect-review/SKILL.md) | 依照原有标准比较效果样例与已有基线 |
| 动画实验室 / 能力样例 | [能力样例评价](skills/evaluation/capability-review/SKILL.md) | 已有 A/B 盲比较；技术验证和创作 pilot 不冒充审美评价 |
| 正式制作 | [正式视频评价](skills/evaluation/production-review/SKILL.md) | 原有样帧和时序评价；原音频技术检查继续由框架负责 |
| 正式制作 | [联合策划评审](skills/evaluation/joint-plan-editorial-review/SKILL.md) | 方案采纳前独立评审剧本和分镜，定位旁白、镜头与衔接问题并给出修改方向 |

正式视频现有视觉模型没有音频输入，不能宣称已经评价自然度、发音或完整音画同步的感知效果。本轮保留原音频身份、格式、录音时间线和编码等技术检查，没有新增听感评价。

## 内容与运行状态

既有评价 Skill 保留原始出处和提取范围。`baselines/` 保存用于追溯的原过程、合同和文案。新编写的联合策划评审有独立版本，`provenance.json` 登记内容摘要，`catalog.json` 记录版本与入口。

采样、送模证据、任务、预算、工具权限、结果格式与引用校验、采用和业务门禁继续由服务框架执行。效果源代码、PNG/MP4、原始参考与学习记录继续留在原效果/证据库中，不作为评价 Skill 正文搬运。

任务实际使用的 Skill 由服务发布和绑定，运行记录保存任务所用的版本、内容摘要与交付证据。

## 验证

源代码基线为 [`panghu_agent`](https://github.com/zmhhaha/panghu_agent) 提交 `84c2f00018b0fea00fba42cc627efee20f082208`。各来源原件和版权声明随基线保存。

运行 `python scripts/validate_extraction.py`，可核对原始片段、Skill 引用与新编写内容的版本及摘要。
