# Panghu Skills

集中管理 Panghu 服务使用的评价标准、出处和校准用例。当前目录包含十一个评价 Skill。

## 当前分组

视觉美学标准供七种视觉业务复用。正式制作分别评价文稿、录音、画面策划、美术原画、角色试演和实际影片。

| 业务组 | 评价 Skill | 现有评价范围 |
| --- | --- | --- |
| 通用 | [视觉美学评价](skills/evaluation/visual-aesthetics-review/SKILL.md) | 构图、色彩与光影、空间层次、材质细节、风格统一性 |
| 图片/视频学习 | [图片学习评价](skills/evaluation/picture-learning-review/SKILL.md) | 参考、输出与基线的静态图像比较 |
| 图片/视频学习 | [视频学习评价](skills/evaluation/video-learning-review/SKILL.md) | 对应时刻的参考、输出与基线序列比较，保留对抽样范围的说明 |
| 动画实验室 / 效果库 | [效果评价](skills/evaluation/effect-review/SKILL.md) | 依照原有标准比较效果样例与已有基线 |
| 动画实验室 / 能力样例 | [能力样例评价](skills/evaluation/capability-review/SKILL.md) | 对齐状态下的 A/B 盲比较，保留原盲标识 |
| 正式制作第 2 阶段 | [文稿编审](skills/evaluation/script-editorial-review/SKILL.md) | 录制前审核剧本、事实、逐段旁白、读音标注和节奏风险，静音项目只审剧本 |
| 声音学习 / 正式制作第 3 阶段 | [旁白盲听评价](skills/evaluation/narration-blind-review/SKILL.md) | 匿名音频双顺序比较、原生音频听评、客观测量与真人校准 |
| 正式制作第 4 阶段 | [画面策划合稿编审](skills/evaluation/storyboard-editorial-review/SKILL.md) | 资源规划前，对照已确认文字、时间轴、创意分镜和技术方案 |
| 正式制作 5.1 | [美术设计评价](skills/evaluation/art-design-review/SKILL.md) | 在实际样张上核对轮廓、比例、辨识度、风格和复用条件 |
| 正式制作 5.2 | [角色表演评价](skills/evaluation/character-performance-review/SKILL.md) | 在试演样帧上核对动机、表情、重心、关节、道具接触与遮挡 |
| 正式制作第 6、7 阶段 | [正式视频评价](skills/evaluation/production-review/SKILL.md) | 以实际预演和草稿的有序样帧检查信息传达、角色关节、接触碰撞、遮挡、自然表演与连续性 |

原 `joint-plan-editorial-review` 已拆为文稿和合稿两次独立编审。旧文件可从 Git 历史追溯。录音后发现严重文字问题，合稿编审需说明影响范围，退回文稿流程修订，重新录制受影响的单元，并复核其时间轴与镜头。

组合评价时，业务标准和美学标准使用同一组样帧，分别记录发现。缺少证据时说明限制，风格偏好只作建议。明确可见的损害要指出画面位置与后果，同一缺陷避免重复计罚。业务框架负责决定交付条件。音频没有经过已验证的原生听评路径时只报告客观测量。

美术原画 1.2.0 和角色试演 1.4.0 沿用三项风格评分。风格辨识度、风格完成度和像素绘制质量各为 0–3 分，每个适用项都需达到 2 分，非像素需求的第三项标为不适用。原画和试演各自评价，参照图只用于判断完成水平。评审先看造型与风格，再结合实际景别和动作判断细微神态。只有宿主隔离了作者、档位、标签和自评的独立观察才算盲读。

角色试演 1.4.0 与正式视频评价 1.2.0 从有序画面评价关节、接触碰撞、遮挡层次与自然表演，接受角色原生动作、自绘及其他等效实现。无姿态报告本身不构成问题。空镜不增加人体专项，混剪仅检查表演画面；缺失动作阶段说明证据不足。首轮盲评、原抽帧预算、历史冻结输入与选中问题复核范围由宿主保持。正式视频包的原始抽取 guidance 保持原样，新增条件化判据放入实际送模的校准材料。

沿用原有结果结构。通过时在评分后的摘要中写【保留】，问题清单为空。未通过时逐条标明【补看】、【修订】或【技术阻断】。缺图只要求补充对应证据。调度、复看、人工选择与发布权限由服务框架控制。

## 内容与运行状态

五个原业务 Skill 的 `references/guidance.md` 保留原文提取范围和已有增补，`baselines/` 保存来源。文稿编审、合稿编审、美术设计、角色表演与视觉美学评价使用各自的版本和来源记录。十个非音频包均有 `references/positive-cases.md`、`references/negative-cases.md`、`references/calibration.md`。这些是为校准编写的假设用例，不得引用为用户项目的实测结果。旁白包沿用独立音频协议和校准文件。

修改规则后，用同一批证据复核原标准与新标准，记录漏判、误判和证据不足的情况。将变更文件的字节数、SHA-256 记入对应 `provenance.json`，再更新 `catalog.json` 中的文件清单，包含来源记录本身。五个原业务包只增补案例时，保留原始提取片段和已有正文摘要。新编写的包还要同步入口、来源记录与目录中的版本号。

采样、送模证据、任务、预算、工具权限、结果格式与引用校验、采用和业务门禁继续由服务框架执行。效果源代码、PNG/MP4、原始参考与学习记录继续留在原效果/证据库中，不作为评价 Skill 正文搬运。

本仓库维护内容源。`runtime_connected: false` 表示本地校验不声明线上接入状态。具体任务实际使用的版本以服务发布清单、冻结记录和交付证据为准。

## 验证

源代码基线为 [`panghu_agent`](https://github.com/zmhhaha/panghu_agent) 提交 `84c2f00018b0fea00fba42cc627efee20f082208`。各来源原件和版权声明随基线保存。

在仓库根目录运行以下命令。

```sh
python -B scripts/validate_extraction.py
python -B -m unittest discover -s scripts -p "test_*.py"
```

具备源仓库时可用 `python -B scripts/validate_extraction.py --source-repo /path/to/panghu_agent` 核对 Git 原件。以上检查不调用模型。评价质量需另行使用受控样本验证。

角色结构增补：在授权范围内区分动作局部问题与多动作共现的结构问题，追踪同一人物的同一结构，并区分转身、运镜和必要遮挡。仅人物结构问题的普通 issues.problem 起首标记【人物结构】，沿用原 JSON；缺帧主动说明，局部通过不代表全身已修复。
