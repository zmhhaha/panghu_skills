# Panghu Skills

集中管理 Panghu 服务使用的 Skill 内容源。当前第一批整理现有视频平台的评价内容，保留原标准和出处；制作 WikiSkill、科研、PPT 等内容可后续按实际需要加入。

## 当前分组

业务分组与用途分别记录。三大业务类是图片/视频参考学习、动画实验室（效果库与能力样例）、正式制作；每类的制作知识与评价方法分别管理。现有评价 Skill 如下。

| 业务组 | 评价 Skill | 现有评价范围 |
| --- | --- | --- |
| 图片/视频学习 | [图片学习评价](skills/evaluation/picture-learning-review/SKILL.md) | 参考、输出与基线的静态图像比较 |
| 图片/视频学习 | [视频学习评价](skills/evaluation/video-learning-review/SKILL.md) | 对应时刻的参考/输出/基线序列比较；源分析的候选片段发现另有原流程 |
| 动画实验室 / 效果库 | [效果评价](skills/evaluation/effect-review/SKILL.md) | 依照原有标准比较效果样例与已有基线 |
| 动画实验室 / 能力样例 | [能力样例评价](skills/evaluation/capability-review/SKILL.md) | 已有 A/B 盲比较；技术验证和创作 pilot 不冒充审美评价 |
| 正式制作 | [正式视频评价](skills/evaluation/production-review/SKILL.md) | 原有样帧和时序评价；原音频技术检查继续由框架负责 |
| 正式制作 | [联合策划评审](skills/evaluation/joint-plan-editorial-review/SKILL.md) | 方案采纳前独立评审剧本和分镜，定位旁白、镜头与衔接问题并给出修改方向 |
| 声音学习 / 正式制作 | [旁白盲听评价](skills/evaluation/narration-blind-review/SKILL.md) | 双顺序匿名音频比较、原生音频听评、客观测量与真人校准 |

正式视频原有视觉评价继续提供画面和时序结果。旁白盲听 Skill 提供匿名音频准备脚本、听评规则和结果结构。有原生音频输入的评审模型可按协议评分。只有测量或转写时输出客观结果。

## 内容与运行状态

原有评价 Skill 的 `references/guidance.md` 记录原实现的提取内容和已标注的新增标准。`baselines/` 保存来源供追溯。旁白盲听和联合策划评审分别维护，版本、文件摘要和接入状态记录在 `catalog.json` 及其 `provenance.json`。

采样、送模证据、任务、预算、工具权限、结果格式与引用校验、采用和业务门禁继续由服务框架执行。效果源代码、PNG/MP4、原始参考与学习记录继续留在原效果/证据库中，不作为评价 Skill 正文搬运。

本批内容尚未接入生产加载，也未发布为服务内 WikiSkill 版本。生产仍使用原有冻结内容；仅凭 Git 提交不能认为任务已读取或采用这些 Skill。后续接线按任务固定实际内容、版本、摘要和交付证据，保留各入口的原结果合同与判断含义。

## 验证

源代码基线为 [`panghu_agent`](https://github.com/zmhhaha/panghu_agent) 提交 `84c2f00018b0fea00fba42cc627efee20f082208`。各来源原件和版权声明随基线保存。

维护者应核对出处摘要、逐字提取范围、Skill 引用及 `runtime_connected` 状态。格式验证和内容来源核验不证明评价质量更好，也不等于生产部署或用户认可。
