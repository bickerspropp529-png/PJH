# -*- coding: utf-8 -*-
"""把占位站批量改写为通用软件服务评测演示内容。
合规口径：品牌名/评分/价格均为示例占位，不挂注册返利、购买、社媒外链。
"""
import os
import re
import shutil
from pathlib import Path
from datetime import date

BASE = Path(__file__).resolve().parent
TODAY = "2026-12-09"
SITE = "https://www.jiajichang.co"

# ---------- 数据 ----------
REVIEWS = [
    {
        "slug": "review-office", "emo": "🗂️", "name": "示例办公套件", "cat": "文档 / 表格 / 演示",
        "summary": "面向个人与小团队的综合办公套件，覆盖文档、表格、演示与基础协作。",
        "tags": ["在线协作", "多端同步", "模板库"], "score": 8.6,
        "metrics": {"功能完整度": "8.5", "易用性": "8.2", "运行稳定性": "8.7", "售后支持": "8.4"},
        "pros": ["文档、表格、演示在同一界面内完成，切换成本低。", "支持多人评论与版本记录，适合小团队协作。", "模板覆盖日常办公常见场景。"],
        "cons": ["高级排版与复杂公式能力弱于专业桌面软件。", "离线编辑功能视账号档位而定。"],
        "fit": "需要轻量在线办公、多人共同查看文档的个人与小团队。",
        "notfit": "对复杂排版、宏脚本或离线重度依赖有要求的用户。",
    },
    {
        "slug": "review-note", "emo": "📝", "name": "示例笔记工具", "cat": "笔记 / 知识管理",
        "summary": "用于记录、整理与回顾日常想法、文章摘录和项目资料的知识管理工具。",
        "tags": ["双链记录", "标签分类", "检索回顾"], "score": 8.4,
        "metrics": {"功能完整度": "8.3", "易用性": "7.9", "运行稳定性": "8.5", "售后支持": "8.1"},
        "pros": ["支持标签、目录与关键词检索，便于长期积累资料。", "记录结构清晰，适合写周报、项目复盘和读书笔记。"],
        "cons": ["深度知识体系需要自己长期维护。", "部分高级整理功能在付费档位。"],
        "fit": "需要沉淀个人知识库、写工作日志和整理资料的用户。",
        "notfit": "只想随手记一条提醒、不需要长期整理的用户。",
    },
    {
        "slug": "review-project", "emo": "📋", "name": "示例项目管理", "cat": "任务 / 协作看板",
        "summary": "以看板、任务状态和负责人为核心的团队协作工具，适合跟进项目进度。",
        "tags": ["看板视图", "任务分配", "进度跟踪"], "score": 8.2,
        "metrics": {"功能完整度": "8.4", "易用性": "7.8", "运行稳定性": "8.2", "售后支持": "8.0"},
        "pros": ["任务状态、负责人和截止时间一目了然。", "看板流转直观，适合日常排期与跟进。"],
        "cons": ["复杂跨部门流程需要额外配置。", "小团队用满全部功能会觉得偏重。"],
        "fit": "需要多人跟进任务、查看进度和责任归属的小团队。",
        "notfit": "单人待办或极简单的购物清单场景。",
    },
    {
        "slug": "review-cloud", "emo": "☁️", "name": "示例云盘", "cat": "同步 / 备份",
        "summary": "提供文件上传、多端同步与共享链接的云存储服务，可作为本地文件的备份补充。",
        "tags": ["文件同步", "共享链接", "版本回看"], "score": 8.5,
        "metrics": {"功能完整度": "8.3", "易用性": "8.6", "运行稳定性": "8.6", "售后支持": "8.2"},
        "pros": ["多端访问方便，文件改动后可同步到其他设备。", "支持共享链接与历史版本回看。"],
        "cons": ["大容量空间通常需要付费档位。", "上传大文件时受本地网络影响明显。"],
        "fit": "需要跨设备存取文件、给他人发送资料的用户。",
        "notfit": "要求完全离线、本地单点存储的用户。",
    },
    {
        "slug": "review-password", "emo": "🔐", "name": "示例密码管理器", "cat": "账号 / 密码",
        "summary": "集中保存账号密码、生成强密码并在需要时自动填充的安全工具。",
        "tags": ["强密码生成", "保险箱", "自动填充"], "score": 8.7,
        "metrics": {"功能完整度": "8.6", "易用性": "8.0", "运行稳定性": "8.8", "售后支持": "8.5"},
        "pros": ["可避免多个账号复用同一密码。", "内置强密码生成与自动填充，减少手动记忆负担。"],
        "cons": ["主密码一旦遗忘，找回流程较严格。", "首次导入旧密码列表需要一点时间。"],
        "fit": "账号较多、希望提升密码安全习惯的个人与家庭。",
        "notfit": "只有一两个账号、完全不管理密码的用户。",
    },
    {
        "slug": "review-design", "emo": "🎨", "name": "示例设计工具", "cat": "图形 / 海报",
        "summary": "面向非专业设计师的在线图形工具，可做海报、封面、社媒配图和简单排版。",
        "tags": ["模板配图", "图层编辑", "导出图片"], "score": 8.0,
        "metrics": {"功能完整度": "7.9", "易用性": "8.1", "运行稳定性": "8.0", "售后支持": "7.8"},
        "pros": ["模板和素材分类清楚，改字换图即可出稿。", "操作门槛低，适合快速做宣传图。"],
        "cons": ["精细矢量绘制和复杂图层能力有限。", "部分素材与导出规格在付费档位。"],
        "fit": "需要快速做封面、海报、配图的运营与个人创作者。",
        "notfit": "专业插画、印刷级矢量设计或复杂品牌视觉工作。",
    },
    {
        "slug": "review-video", "emo": "🎬", "name": "示例剪辑工具", "cat": "视频剪辑",
        "summary": "面向入门创作者的视频剪辑工具，支持片段裁剪、字幕、配乐与基础转场。",
        "tags": ["裁剪拼接", "字幕配乐", "基础转场"], "score": 7.9,
        "metrics": {"功能完整度": "7.8", "易用性": "8.0", "运行稳定性": "7.9", "售后支持": "7.7"},
        "pros": ["时间线操作直观，适合剪口播、生活片段和短视频。", "自带字幕与配乐素材，降低上手成本。"],
        "cons": ["多轨道、复杂调色和特效能力有限。", "长视频导出速度取决于设备性能。"],
        "fit": "刚入门剪短视频、需要快速成片的创作者。",
        "notfit": "专业影视后期、复杂调色与多轨道合成项目。",
    },
    {
        "slug": "review-code", "emo": "💻", "name": "示例编程助手", "cat": "代码辅助",
        "summary": "在编辑器内提供代码解释、片段生成和修改建议的辅助工具，需人工复核结果。",
        "tags": ["代码解释", "片段建议", "报错排查"], "score": 8.3,
        "metrics": {"功能完整度": "8.4", "易用性": "7.7", "运行稳定性": "8.2", "售后支持": "8.0"},
        "pros": ["可解释陌生代码、生成基础片段并辅助排查报错。", "对学习新语言和重复样板代码有帮助。"],
        "cons": ["生成结果必须人工测试与安全复核。", "复杂业务逻辑仍需开发者判断。"],
        "fit": "需要提高写代码效率、学习编程语法的开发者。",
        "notfit": "把 AI 输出直接上线、不做测试和代码评审的场景。",
    },
    {
        "slug": "review-calendar", "emo": "🗓️", "name": "示例日历待办", "cat": "日程 / 提醒",
        "summary": "整合日程安排、待办清单和提醒通知的时间管理工具。",
        "tags": ["日程安排", "提醒通知", "待办清单"], "score": 8.1,
        "metrics": {"功能完整度": "8.0", "易用性": "8.5", "运行稳定性": "8.2", "售后支持": "7.9"},
        "pros": ["日程和待办放在同一处，安排一天计划很方便。", "提醒规则清楚，不易漏掉约定事项。"],
        "cons": ["复杂周期事件与跨工具同步需要额外设置。"],
        "fit": "需要管理会议、截止日期和日常待办的用户。",
        "notfit": "需要深度项目排期、甘特图和资源管理的团队。",
    },
    {
        "slug": "review-pdf", "emo": "📄", "name": "示例 PDF 工具", "cat": "文档处理",
        "summary": "提供 PDF 合并、拆分、转换、批注和表单填写等常见文档处理功能。",
        "tags": ["合并拆分", "格式转换", "批注填写"], "score": 8.2,
        "metrics": {"功能完整度": "8.1", "易用性": "8.4", "运行稳定性": "8.1", "售后支持": "7.9"},
        "pros": ["日常 PDF 整理需求基本覆盖，操作步骤简短。", "批注和填写表单便于回传文档。"],
        "cons": ["高级编辑、OCR 与批量处理通常在付费档位。"],
        "fit": "需要合并拆分 PDF、填表单和加批注的办公用户。",
        "notfit": "专业排版、批量扫描识别或涉密文档处理场景。",
    },
]

ARTICLES = {
    "software-choosing-guide-2026": {
        "title": "怎么选适合自己的软件服务", "tag": "选型指南", "date": "12月9日",
        "lead": "先明确使用场景、人数和预算，再核对功能边界与数据归属，不要只看首页宣传图。",
        "sections": [
            ("先写清楚自己要解决的问题", ["选型前先列出高频任务：是写文档、管任务、存文件，还是处理密码和 PDF。把最常用的三件事写下来，再去对照工具功能，避免为用不上的高级功能付费。"]),
            ("看功能是否覆盖主流程", ["一个工具好不好用，重点看主流程是否顺畅，而不是功能清单有多长。记录从打开工具到完成任务一共要几步，是否需要反复切换页面或导出文件。"]),
            ("确认数据能否导出", ["软件服务可能调整价格、停止服务或更换平台。选择时要确认自己的数据能否以通用格式导出，避免长期使用后被锁在单一工具里。"]),
            ("小范围试用再决定", ["先用免费版或试用档跑通真实任务，观察同步稳定性、通知是否及时、协作权限是否清楚。试用结论比宣传文案更有参考价值。"]),
        ],
        "related": ["free-vs-paid-2026", "data-privacy-checklist", "onboarding-checklist"],
    },
    "free-vs-paid-2026": {
        "title": "免费版和付费版差在哪", "tag": "计费模式", "date": "12月8日",
        "lead": "免费版适合验证流程和轻度使用；付费版通常放宽人数、容量、历史记录和高级导出限制。",
        "sections": [
            ("免费版通常限制什么", ["免费版常见限制包括存储空间、同步设备数、历史版本保留时间、协作人数和高级导出格式。个人随手记录往往够用，团队长期使用容易碰到上限。"]),
            ("付费版买的是哪部分价值", ["付费版一般提供更大空间、更多成员、更长的记录周期、优先支持和批量处理能力。判断是否值得付费，要看被限制的功能是否正好卡住你的主流程。"]),
            ("不要被套餐名称带偏", ["不同厂商对基础版、专业版、团队版的划分并不统一。对比时按具体功能逐项核对，而不是只比版本名字。"]),
            ("升级前先做两周记录", ["把免费版使用中遇到的限制记下来：空间不够、人数超限、导出受限还是支持不及时。这些记录能帮你判断付费档位是否匹配需求。"]),
        ],
        "related": ["pricing-model-comparison-2026", "free-trial-guide"],
    },
    "pricing-model-comparison-2026": {
        "title": "订阅制与买断制怎么选", "tag": "计费模式", "date": "12月7日",
        "lead": "订阅制按月或按年付费，持续更新；买断制一次付费取得当前版本，但后续升级通常另收费。",
        "sections": [
            ("订阅制的特点", ["订阅制入门成本较低，通常包含版本更新和云端服务，适合会长期使用、希望持续获得更新的用户。缺点是长期累计费用可能高于买断。"]),
            ("买断制的特点", ["买断制在购买时取得当前版本授权，适合对价格敏感、不需要频繁升级的用户。后续新版本、云同步和高级支持可能需要额外付费。"]),
            ("按使用周期判断", ["只是短期完成一个项目，优先试用或短期订阅；长期每天使用且依赖更新，再比较订阅多年的总成本。"]),
            ("留意续费与取消规则", ["无论哪种模式，都先确认价格是否自动续费、取消入口在哪里、数据导出是否需要额外付费。"]),
        ],
        "related": ["free-vs-paid-2026", "customer-support-checklist"],
    },
    "data-privacy-checklist": {
        "title": "选软件前的数据隐私检查清单", "tag": "安全合规", "date": "12月6日",
        "lead": "核对账号注册信息、数据存储与导出权限、第三方分享范围，敏感信息不要随手填入不确定的工具。",
        "sections": [
            ("最小化填写个人信息", ["注册时只填写必要信息，避免把身份证、银行卡、工作机密等敏感内容写入不确定的在线工具。"]),
            ("查看数据归属与使用说明", ["了解服务如何保存你的数据、是否用于训练或推荐、可以在什么条件下删除。正式使用前先阅读隐私说明与服务条款摘要。"]),
            ("确认共享权限", ["对外发送文件时检查链接权限：公开可访问、指定成员还是仅自己可见。离职、项目结束后及时收回共享链接。"]),
            ("敏感资料走稳妥渠道", ["涉及客户资料、财务记录、内部流程等内容时，优先选择有明确权限管理和删除机制的正规服务。"]),
        ],
        "related": ["backup-strategy-guide", "password-manager-guide"],
    },
    "backup-strategy-guide": {
        "title": "数据备份与迁移怎么做", "tag": "数据管理", "date": "12月5日",
        "lead": "重要文件至少保留一份本地备份和一份异地备份，迁移前先导出清单并校验文件能否正常打开。",
        "sections": [
            ("遵循 3-2-1 思路", ["重要资料保留三份副本、使用两种存储介质、其中一份放在异地或云端。这样即使本地设备损坏，也有其他副本可用。"]),
            ("迁移前先盘点", ["把需要迁移的文件按类型整理成清单，记录文件夹大小、数量和最后修改时间，避免遗漏旧资料。"]),
            ("导出后做抽检", ["导出文件后随机打开几份，确认格式、图片和表格内容完整。不要只看导出任务提示成功就认为没问题。"]),
            ("保留旧副本一段时间", ["切换到新工具后，旧备份先保留一到两个周期，确认新环境同步正常，再决定是否清理。"]),
        ],
        "related": ["cloud-storage-guide", "onboarding-checklist"],
    },
    "team-collaboration-tool": {
        "title": "团队协作工具选型要点", "tag": "团队协作", "date": "12月4日",
        "lead": "协作工具要看任务流转、权限分配、通知规则和与现有流程的匹配度，而不是功能越多越好。",
        "sections": [
            ("先梳理团队流程", ["写清任务从谁发起、经过哪些状态、由谁验收。工具界面和字段要贴合这套流程，否则容易出现任务没人跟、状态对不上。"]),
            ("权限与通知要清楚", ["区分查看、编辑、评论和管理权限；通知按项目或任务分组，避免每天被无关消息打扰。"]),
            ("保留沟通上下文", ["任务评论、附件和修改记录最好集中在同一条任务里，方便后续回溯谁在什么时间做了什么。"]),
            ("小范围试点", ["先拉一个真实项目试用，观察任务更新是否及时、新人能否看懂看板，再决定是否全员铺开。"]),
        ],
        "related": ["project-management-tool", "note-taking-tool-review"],
    },
    "note-taking-tool-review": {
        "title": "笔记工具该看哪些指标", "tag": "工具评测", "date": "12月3日",
        "lead": "检索速度、标签组织、多端同步和导出格式，比花哨的界面更影响长期使用体验。",
        "sections": [
            ("检索是否够用", ["长期积累后，能否通过关键词、标签和目录快速找到旧记录，是笔记工具最关键的指标之一。"]),
            ("结构是否跟得上思路", ["好的笔记工具应支持目录、标签和双向链接等组织方式，同时不会让你每天花大量时间整理格式。"]),
            ("多端同步是否稳定", ["记录内容会在手机、电脑之间切换，同步失败或内容冲突会明显影响使用习惯。"]),
            ("导出是否开放", ["确认笔记可导出为通用格式，避免未来更换工具时历史记录无法迁移。"]),
        ],
        "related": ["software-choosing-guide-2026", "backup-strategy-guide"],
    },
    "project-management-tool": {
        "title": "项目管理工具对比要点", "tag": "工具评测", "date": "12月2日",
        "lead": "看板、列表、甘特图、负责人和截止日期是基础项，复杂流程再考虑自动化与报表。",
        "sections": [
            ("基础任务要素", ["每条任务应包含标题、负责人、状态、截止日期和必要附件。信息齐全后，团队才能看到进度卡点。"]),
            ("视图是否匹配习惯", ["看板适合日常流转，列表适合批量整理，甘特图适合看时间线。按团队工作方式选择，不必追求全部视图。"]),
            ("权限与外部协作", ["确认客户、外包或其他部门是否需要只读权限，避免核心任务被误改。"]),
            ("报表不要过度设计", ["早期项目先看完成率和逾期任务即可，复杂报表和自动化规则等流程稳定后再配置。"]),
        ],
        "related": ["team-collaboration-tool", "onboarding-checklist"],
    },
    "password-manager-guide": {
        "title": "密码管理器使用入门", "tag": "安全工具", "date": "12月1日",
        "lead": "先设置一个强主密码，再逐步导入旧账号并开启自动填充，最后定期检查重复密码。",
        "sections": [
            ("主密码是第一道关口", ["主密码要足够长且不易被猜到，不要与其他网站密码重复。遗忘主密码后的找回流程通常较严格，需要提前熟悉。"]),
            ("分批导入旧账号", ["先导入常用邮箱、支付和办公账号，确认自动填充正常后，再逐步整理其他账号。"]),
            ("开启安全检查", ["定期查看是否有重复密码、弱密码或长期未更换的账号，优先处理高风险登录入口。"]),
            ("共享密码要留痕", ["家庭或团队共享账号时，使用工具内的共享权限，不要把密码写在聊天记录或表格里。"]),
        ],
        "related": ["data-privacy-checklist", "customer-support-checklist"],
    },
    "pdf-tool-comparison": {
        "title": "PDF 工具功能对比", "tag": "工具评测", "date": "11月30日",
        "lead": "合并、拆分、转换、批注、填表单和 OCR 是常见功能，按自己最高频的 PDF 需求选择。",
        "sections": [
            ("先列高频操作", ["如果只是合并拆分和填写表单，入门功能通常够用；需要批量扫描识别或长期编辑，再看高级档位。"]),
            ("留意输出质量", ["转换后检查排版、图片清晰度和表格是否错位。功能宣传里写了格式支持，不等于每种格式都能稳定还原。"]),
            ("文件安全", ["上传敏感 PDF 前确认服务的隐私说明，不要把含个人信息的文件传给来源不明的在线工具。"]),
            ("批量处理成本", ["单次少量文件用在线工具即可；每天处理大量 PDF 时，批量功能和处理速度会成为主要对比项。"]),
        ],
        "related": ["software-choosing-guide-2026", "backup-strategy-guide"],
    },
    "design-tool-2026": {
        "title": "设计工具选型趋势", "tag": "行业观察", "date": "11月29日",
        "lead": "在线设计工具继续向模板化、协作化和快速出稿靠拢，专业精细绘制仍偏向桌面软件。",
        "sections": [
            ("模板仍是入门主力", ["非专业设计师更需要可修改的模板、配色建议和现成素材，而不是从零开始的画布。"]),
            ("协作与版本同步", ["多人评论、反复修改封面和配图的场景增多，工具需要记录版本并方便回传定稿。"]),
            ("能力边界要清楚", ["在线工具适合快速出宣传图，专业品牌视觉、印刷稿和复杂矢量图形仍需专业设计软件配合。"]),
            ("素材版权注意", ["使用工具内置素材前，确认授权范围是否覆盖自己的发布场景，商用场合尤其要核对。"]),
        ],
        "related": ["note-taking-tool-review", "software-choosing-guide-2026"],
    },
    "video-editor-2026": {
        "title": "剪辑工具入门要点", "tag": "创作工具", "date": "11月28日",
        "lead": "入门剪辑先看裁剪拼接、字幕配乐、导出格式和稳定性，特效数量不是第一优先级。",
        "sections": [
            ("时间线是否直观", ["能顺利把素材拖入轨道、裁剪片段、调整顺序，是剪辑工具最基本的体验。"]),
            ("字幕与配乐是否方便", ["口播视频常用字幕和背景音乐，检查字幕是否可批量修改、配乐素材是否可商用。"]),
            ("导出规格匹配平台", ["导出前确认分辨率、帧率和文件大小符合发布平台要求，避免成片后还要反复压缩。"]),
            ("设备性能匹配", ["多轨道叠加、长视频导出和特效预览会占用硬件资源，配置较低时优先选择轻量工具。"]),
        ],
        "related": ["project-management-tool", "backup-strategy-guide"],
    },
    "code-assistant-2026": {
        "title": "编程助手的使用边界", "tag": "开发工具", "date": "11月27日",
        "lead": "AI 助手可以解释代码、生成基础片段和提示报错，但结果必须经过测试、评审与安全复核。",
        "sections": [
            ("适合辅助的环节", ["理解陌生代码、查找语法示例、写重复样板、解释报错信息，这些环节都能节省时间。"]),
            ("必须人工复核的部分", ["业务逻辑、权限控制、数据处理和外部接口调用，不能直接复制 AI 输出上线。"]),
            ("提示词要给足上下文", ["说明使用语言、现有代码结构、预期输入输出和限制条件，助手给出的建议才更容易落地。"]),
            ("保留可追溯的修改记录", ["通过版本管理记录 AI 参与生成的代码，方便后续回溯、评审和回滚。"]),
        ],
        "related": ["data-privacy-checklist", "tool-evaluation-metrics"],
    },
    "cloud-storage-guide": {
        "title": "云盘容量与同步怎么判断", "tag": "数据管理", "date": "11月26日",
        "lead": "先统计现有文件总量和增长速度，再看同步规则、共享权限与历史版本保留时间。",
        "sections": [
            ("估算实际占用", ["按文档、照片、视频和压缩包分别统计大小，避免只凭印象买空间。视频和原图通常增长最快。"]),
            ("同步规则要看清", ["确认哪些文件夹自动同步、是否选择性同步、离线文件是否占用本地空间。"]),
            ("共享与撤回机制", ["对外分享链接后，项目结束或人员变动时应能及时关闭权限。"]),
            ("历史版本保留", ["重要文件需要回退到旧版本时，历史版本保留周期会直接影响恢复能力。"]),
        ],
        "related": ["backup-strategy-guide", "data-privacy-checklist"],
    },
    "onboarding-checklist": {
        "title": "新软件上手检查清单", "tag": "入门教程", "date": "11月25日",
        "lead": "安装登录、跑通主流程、配置通知、备份数据，四步走完再考虑长期付费。",
        "sections": [
            ("完成基础账号设置", ["核对昵称、头像、通知偏好和默认保存位置，确认多端登录正常。"]),
            ("跑通一个真实任务", ["用自己的真实资料完成一次完整流程，而不是只看演示教程。"]),
            ("检查权限与共享", ["确认哪些数据仅自己可见，对外链接是否需要指定成员。"]),
            ("导出一次备份", ["试用阶段就试一次导出，确认数据格式可用，避免后期迁移被动。"]),
        ],
        "related": ["software-choosing-guide-2026", "troubleshooting-help"],
    },
    "troubleshooting-help": {
        "title": "打不开或同步失败怎么排查", "tag": "问题排查", "date": "11月24日",
        "lead": "按网络、账号、本地缓存、版本更新和服务状态逐项定位，先复现问题再尝试修复。",
        "sections": [
            ("先确认网络与服务状态", ["检查网页能否打开、其他联网服务是否正常，再查看服务方是否有公告或维护通知。"]),
            ("重新登录并刷新缓存", ["退出账号后重新登录，清理浏览器或客户端缓存，再同步一次；注意先确认本地有备份。"]),
            ("核对版本与权限", ["确认客户端已更新到支持版本，文件是否共享给当前账号，编辑权限是否被收回。"]),
            ("记录报错信息", ["把报错时间、操作步骤、设备和版本号记下来，联系支持时能更快定位问题。"]),
        ],
        "related": ["onboarding-checklist", "customer-support-checklist"],
    },
    "tool-trends-2026": {
        "title": "2026 软件服务趋势观察", "tag": "行业观察", "date": "11月23日",
        "lead": "工具继续向集成化、自动化和个性化提示靠拢，但数据可迁移与使用边界仍然是选型重点。",
        "sections": [
            ("功能集成度提高", ["办公、笔记、任务和云存储之间的边界逐渐模糊，用户更关注一套工具能否覆盖主流程。"]),
            ("自动化减少重复操作", ["重复整理、提醒和归类任务更容易交给规则或助手完成，但结果仍需要人工检查。"]),
            ("数据归属更受关注", ["用户开始重视导出、删除和权限控制，避免长期使用后被单一平台绑定。"]),
            ("演示数据不能代替实测", ["榜单和趋势只能作为参考，真实稳定性、响应速度和上手成本仍要通过试用验证。"]),
        ],
        "related": ["tool-evaluation-metrics", "customer-support-checklist"],
    },
    "tool-evaluation-metrics": {
        "title": "评分维度怎么算", "tag": "评测方法", "date": "11月22日",
        "lead": "本站从功能完整度、易用性、稳定性和售后支持四个维度给出示例评分，分数仅用于演示对比。",
        "sections": [
            ("功能完整度", ["覆盖主流程的程度，以及关键功能是否齐全；不把用不上的功能算成加分项。"]),
            ("易用性", ["新用户完成任务需要的步骤、界面清晰度和学习成本。"]),
            ("运行稳定性", ["同步、保存、加载和导出过程中是否频繁出错，是否容易出现内容冲突。"]),
            ("售后支持", ["帮助文档是否清楚、问题反馈渠道是否可用、响应是否及时。"]),
        ],
        "related": ["tool-evaluation-metrics", "software-choosing-guide-2026"],
    },
    "customer-support-checklist": {
        "title": "售后支持怎么评估", "tag": "服务评估", "date": "11月21日",
        "lead": "看帮助文档、反馈渠道、响应时效和问题处理记录，付费前先确认遇到问题能找到人。",
        "sections": [
            ("帮助文档是否完整", ["常见问题、入门步骤和权限说明能否在官方文档里直接查到，能减少重复咨询。"]),
            ("反馈渠道是否明确", ["确认提交问题的入口、需要提供哪些信息，是否有服务状态公告。"]),
            ("试用阶段观察响应", ["试用时可以提一个不敏感的问题，观察回复速度和答案是否解决问题。"]),
            ("保留沟通记录", ["涉及账号、数据和费用的沟通，保留工单或邮件记录，便于后续核对。"]),
        ],
        "related": ["troubleshooting-help", "pricing-model-comparison-2026"],
    },
    "free-trial-guide": {
        "title": "试用版注意事项", "tag": "入门教程", "date": "11月20日",
        "lead": "试用目标是跑通真实任务，重点观察稳定、权限和导出，不要在试用期内放入不可迁移的重要资料。",
        "sections": [
            ("先定试用目标", ["列出要验证的 2-3 个核心任务，避免被花哨功能分散注意力。"]),
            ("留意时间和额度限制", ["确认试用到期后数据是否可读、能否导出，避免过期后无法取回资料。"]),
            ("不录入敏感信息", ["试用期内不填写机密资料，先用示例数据验证流程。"]),
            ("到期前做记录", ["把优点、卡顿点和未满足的需求写下来，再决定是否升级或更换工具。"]),
        ],
        "related": ["free-vs-paid-2026", "data-privacy-checklist"],
    },
}

# ---------- 模板 ----------
CSS = """
:root{--bg:#fff7f1;--card:#fff;--line:#ffe3d1;--ink:#2a170c;--ink2:#6b4a37;--muted:#a08272;--orange:#f97316;--orange-d:#ea580c;--soft:#fff0e4;--grad:linear-gradient(135deg,#fb923c,#f97316);--shadow:0 10px 28px rgba(249,115,22,.10)}
*{margin:0;padding:0;box-sizing:border-box}
body{font-family:"Noto Sans SC",-apple-system,"PingFang SC","Microsoft YaHei",sans-serif;background:var(--bg);color:var(--ink);line-height:1.7}
.wrap{max-width:1000px;margin:0 auto;padding:26px 20px 60px}
.topbar{display:flex;justify-content:space-between;align-items:center;margin-bottom:24px}
.logo{display:flex;align-items:center;gap:10px;font-weight:900;text-decoration:none;color:var(--ink)}
.logo-mark{width:34px;height:34px;border-radius:11px;background:var(--grad);display:grid;place-items:center;color:#fff;font-size:16px}
.back{display:inline-flex;gap:6px;align-items:center;background:var(--soft);color:var(--orange-d);font-weight:700;text-decoration:none;padding:10px 18px;border-radius:11px;border:1px solid var(--line);font-size:14px}
.badge{display:inline-block;background:var(--soft);color:var(--orange-d);font-size:13px;font-weight:700;padding:6px 14px;border-radius:999px;margin-bottom:14px}
h1{font-size:clamp(26px,3.4vw,34px);font-weight:900;margin-bottom:10px}
.lead{color:var(--ink2);font-size:15px;max-width:680px;margin-bottom:26px}
h2{font-size:19px;font-weight:900;margin:26px 0 10px}
p{color:var(--ink2);font-size:14px;margin:8px 0}
ul{padding-left:20px;color:var(--ink2);font-size:14px;margin:8px 0}
li{margin:6px 0}
.cards{display:grid;grid-template-columns:repeat(2,1fr);gap:18px;margin-top:18px}
.card{background:var(--card);border:1px solid var(--line);border-radius:18px;padding:22px;box-shadow:var(--shadow);text-decoration:none;color:inherit;display:block}
.card .row{display:flex;gap:13px;align-items:center;margin-bottom:10px}
.card .emo{width:46px;height:46px;border-radius:14px;background:var(--grad);display:grid;place-items:center;font-size:23px;color:#fff;flex:none}
.card h3{font-size:17px;font-weight:900}
.card .sub{font-size:12px;color:var(--muted)}
.card p{font-size:13px;color:var(--ink2)}
.go{margin-top:12px;font-size:13px;font-weight:700;color:var(--orange-d)}
.tags{display:flex;flex-wrap:wrap;gap:7px;margin:10px 0}
.tags span{font-size:12px;background:var(--soft);color:var(--ink2);padding:4px 10px;border-radius:8px}
.table-wrap{overflow-x:auto;background:var(--card);border:1px solid var(--line);border-radius:18px;box-shadow:var(--shadow);margin-top:18px}
table{width:100%;border-collapse:collapse;font-size:14px;min-width:640px}
th,td{padding:13px 15px;text-align:left;border-bottom:1px solid var(--line)}
th{background:#ffeedd;font-weight:700;font-size:13px;color:var(--ink2)}
tr:last-child td{border-bottom:0}
.score{font-weight:900;color:var(--orange-d)}
.note{background:#fffbeb;border:1px solid #fde68a;border-left:4px solid #f59e0b;border-radius:16px;padding:18px 20px;margin-top:30px;font-size:13px;color:#92400e}
.related{margin-top:34px}
.related h2{font-size:16px}
footer{border-top:1px solid var(--line);padding:24px 0;color:var(--muted);font-size:13px;text-align:center}
@media(max-width:760px){.cards{grid-template-columns:1fr}}
"""

def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")

def page(title, desc, canonical, body, robots="noindex, follow"):
    return f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{esc(title)} · 阿豪评测</title>
<meta name="robots" content="{robots}">
<meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{SITE}/{canonical}">
<link rel="stylesheet" href="https://miaoda.feishu.cn/fonts/css2?family=Noto+Sans+SC:wght@400;500;700;900&display=swap">
<style>{CSS}</style>
</head>
<body>
<div class="wrap">
  <div class="topbar">
    <a class="logo" href="/"><span class="logo-mark">豪</span><span>阿豪评测</span></a>
    <a class="back" href="/">← 返回首页</a>
  </div>
  {body}
</div>
<footer>© 2026 阿豪评测 · 演示站点，品牌、评分与价格均为示例占位</footer>
</body>
</html>"""

def card_html(r, prefix="reviews/"):
    return f"""<a class="card" href="{prefix}{r['slug']}.html">
  <div class="row"><span class="emo">{r['emo']}</span><div><h3>{esc(r['name'])}</h3><div class="sub">{esc(r['cat'])}</div></div></div>
  <p>{esc(r['summary'])}</p>
  <div class="tags">{''.join(f'<span>{esc(t)}</span>' for t in r['tags'])}</div>
  <div class="go">查看评测 →</div>
</a>"""

# ---------- 清理旧文件 ----------
def clean():
    for f in BASE.glob("*.html"):
        if f.name != "index.html":
            f.unlink()
    rev_dir = BASE / "reviews"
    if rev_dir.exists():
        for f in rev_dir.glob("*.html"):
            f.unlink()
    ref_dir = BASE / "ref"
    if ref_dir.exists():
        shutil.rmtree(ref_dir)

# ---------- 栏目页 ----------
def write_hubs():
    # 排行榜
    rows = "".join(
        f"<tr><td>{r['emo']} {esc(r['name'])}</td><td>{esc(r['cat'])}</td>"
        f"<td>{r['metrics']['功能完整度']}</td><td>{r['metrics']['易用性']}</td>"
        f"<td>{r['metrics']['运行稳定性']}</td><td>{r['metrics']['售后支持']}</td>"
        f"<td class='score'>{r['score']:.1f}</td></tr>"
        for r in REVIEWS
    )
    body = f"""<span class="badge">软件服务排行榜</span>
<h1>2026 软件服务排行榜</h1>
<p class="lead">按功能完整度、易用性、稳定性与售后支持四个维度整理的示例评测清单。评分仅用于演示对比，不构成购买建议。</p>
<div class="table-wrap"><table>
<thead><tr><th>示例产品</th><th>类别</th><th>功能</th><th>易用</th><th>稳定</th><th>支持</th><th>综合</th></tr></thead>
<tbody>{rows}</tbody></table></div>
<div class="note">本页所有品牌名称、评分与档位均为示例占位，正式收录前需替换为经过核实的真实信息。</div>"""
    (BASE / "rankings.html").write_text(page("软件服务排行榜", "按功能、易用、稳定与支持维度整理的软件服务示例榜单。", "rankings.html", body), encoding="utf-8")

    # 评测列表
    body = f"""<span class="badge">精选软件评测</span>
<h1>软件评测</h1>
<p class="lead">覆盖办公、笔记、任务、云盘、密码、设计、剪辑、编程助手等常见方向的示例评测条目。</p>
<div class="cards">{''.join(card_html(r) for r in REVIEWS)}</div>
<div class="note">评测条目为演示模板，品牌与评分为占位，不代表对任何真实产品的背书。</div>"""
    (BASE / "reviews.html").write_text(page("精选软件评测", "办公、笔记、任务、云盘、密码与创作工具的示例评测列表。", "reviews.html", body), encoding="utf-8")

    # 对比
    body = f"""<span class="badge">横向对比</span>
<h1>软件服务横向对比</h1>
<p class="lead">用统一维度对比不同类型工具的适用场景，便于按自己的高频任务筛选。</p>
<div class="table-wrap"><table>
<thead><tr><th>示例产品</th><th>主要场景</th><th>优势方向</th><th>需要注意</th><th>综合评级</th></tr></thead><tbody>
{''.join(f"<tr><td>{r['emo']} {esc(r['name'])}</td><td>{esc(r['cat'])}</td><td>{esc('；'.join(r['tags'][:2]))}</td><td>{esc(r['cons'][0])}</td><td class='score'>{r['score']:.1f}</td></tr>" for r in REVIEWS)}
</tbody></table></div>
<div class="note">对比表中的评级与描述均为示例占位，真实使用前请自行试用并核对功能边界。</div>"""
    (BASE / "compare.html").write_text(page("横向对比", "不同类型软件服务的统一维度对比表。", "compare.html", body), encoding="utf-8")

    # 教程
    tutorial_slugs = ["software-choosing-guide-2026", "onboarding-checklist", "free-trial-guide", "troubleshooting-help", "backup-strategy-guide", "data-privacy-checklist"]
    cards = ""
    for slug in tutorial_slugs:
        a = ARTICLES[slug]
        cards += f"""<a class="card" href="{slug}.html"><div class="row"><span class="emo">📖</span><div><h3>{esc(a['title'])}</h3><div class="sub">{esc(a['tag'])}</div></div></div><p>{esc(a['lead'])}</p><div class="go">阅读教程 →</div></a>"""
    body = f"""<span class="badge">新手教程</span>
<h1>软件服务新手教程</h1>
<p class="lead">从选型、上手、备份到常见问题排查的步骤化指南，适合第一次接触这类工具的用户。</p>
<div class="cards">{cards}</div>"""
    (BASE / "tutorials.html").write_text(page("新手教程", "软件服务选型、上手、备份与排查的步骤化指南。", "tutorials.html", body), encoding="utf-8")

    # 百科
    wiki_slugs = ["software-choosing-guide-2026", "free-vs-paid-2026", "pricing-model-comparison-2026", "data-privacy-checklist", "tool-evaluation-metrics", "customer-support-checklist"]
    cards = ""
    for slug in wiki_slugs:
        a = ARTICLES[slug]
        cards += f"""<a class="card" href="{slug}.html"><div class="row"><span class="emo">🔬</span><div><h3>{esc(a['title'])}</h3><div class="sub">{esc(a['tag'])}</div></div></div><p>{esc(a['lead'])}</p><div class="go">查看词条 →</div></a>"""
    body = f"""<span class="badge">选型百科</span>
<h1>软件服务选型百科</h1>
<p class="lead">整理选型、计费、隐私、备份与评测口径中常见的概念和判断方法。</p>
<div class="cards">{cards}</div>"""
    (BASE / "wiki.html").write_text(page("选型百科", "软件服务选型、计费、隐私与评测口径的百科词条。", "wiki.html", body), encoding="utf-8")

    # 套餐参考
    body = """<span class="badge">套餐与优惠参考</span>
<h1>套餐档位参考</h1>
<p class="lead">以下仅演示常见套餐结构，不展示真实价格、优惠码或购买链接；正式内容需以核实后的官方信息为准。</p>
<div class="table-wrap"><table>
<thead><tr><th>示例档位</th><th>典型适用</th><th>常见包含</th><th>常见限制</th></tr></thead><tbody>
<tr><td>免费版</td><td>个人试用、轻度记录</td><td>基础功能、有限空间、单设备</td><td>历史版本、高级导出与协作人数受限</td></tr>
<tr><td>基础版</td><td>长期个人使用</td><td>更大空间、多端同步、更长记录周期</td><td>批量处理与高级素材通常另受限</td></tr>
<tr><td>团队版</td><td>小团队协作</td><td>成员权限、任务分配、团队共享</td><td>按席位计费，外部协作需单独核对</td></tr>
</tbody></table></div>
<div class="note">本站不提供注册返利、邀请码、代购或第三方购买链接；如看到此类信息，请注意甄别风险。</div>"""
    (BASE / "deals.html").write_text(page("套餐档位参考", "常见软件服务套餐结构示例，不含真实价格与优惠链接。", "deals.html", body), encoding="utf-8")

    # 方法论
    body = """<span class="badge">评测方法</span>
<h1>本站评测方法论</h1>
<p class="lead">所有示例评分均围绕四个可复核的维度展开，避免只凭界面印象下结论。</p>
<h2>功能完整度</h2><p>判断工具能否覆盖日常主流程，关键功能是否齐全，不把低频、用不上的功能算作加分项。</p>
<h2>易用性</h2><p>观察新用户完成任务需要的步骤、界面清晰度、提示是否明确，以及学习成本高低。</p>
<h2>运行稳定性</h2><p>关注保存、同步、加载、导出过程中是否容易出错，是否存在内容冲突或丢失风险。</p>
<h2>售后支持</h2><p>检查帮助文档、问题反馈渠道、响应时效与问题处理记录。</p>
<div class="note">演示站点的分数为占位示例，不能替代真实试用；正式评测应保留测试时间、设备版本与复核记录。</div>"""
    (BASE / "methodology.html").write_text(page("评测方法论", "软件评测的功能、易用、稳定与支持维度说明。", "methodology.html", body), encoding="utf-8")

    # 帮助中心
    faq = [
        ("工具打不开先检查什么？", "先确认网络正常、服务方没有维护公告，再重新登录并清理本地缓存；操作前确认本地已有文件备份。"),
        ("同步失败怎么定位？", "核对账号权限、客户端版本、是否选择性同步，以及文件是否被其他设备占用；记录报错时间和版本号便于反馈。"),
        ("免费版够用吗？", "轻度记录和试用通常够用；涉及多人协作、大容量存储或长期历史记录时，再评估付费档位。"),
        ("数据可以导出吗？", "选型时优先选择支持通用格式导出的服务；试用阶段就应测试一次导出，确认文件可正常打开。"),
    ]
    body = "<span class=\"badge\">常见问题排查</span>\n<h1>常见问题帮助中心</h1>\n<p class=\"lead\">软件打不开、同步失败、套餐选择和数据导出等高频问题的排查思路。</p>"
    for q, a in faq:
        body += f"<h2>{esc(q)}</h2><p>{esc(a)}</p>"
    body += """<div class="note">若问题涉及账号、付费或数据删除，请通过服务方官方渠道核实，不要在第三方聊天群或不明链接中提交敏感信息。</div>"""
    (BASE / "help-center.html").write_text(page("常见问题帮助中心", "软件打不开、同步失败、套餐与数据导出的排查思路。", "help-center.html", body), encoding="utf-8")

# ---------- 评测详情 ----------
def write_reviews():
    for r in REVIEWS:
        dims = "".join(f"<tr><td>{k}</td><td>{v}</td></tr>" for k, v in r["metrics"].items())
        pros = "".join(f"<li>{esc(x)}</li>" for x in r["pros"])
        cons = "".join(f"<li>{esc(x)}</li>" for x in r["cons"])
        related = "".join(f'<a class="card" href="{s}.html"><div class="row"><span class="emo">📚</span><div><h3>{esc(ARTICLES[s]["title"])}</h3><div class="sub">{esc(ARTICLES[s]["tag"])}</div></div></div><div class="go">阅读 →</div></a>' for s in r["tags"] if False)
        related_slugs = [a for a in ARTICLES if r["slug"].replace("review-", "") in ARTICLES[a]["lead"]] or ["software-choosing-guide-2026", "onboarding-checklist"]
        related_html = "".join(f'<a class="card" href="../{s}.html"><div class="row"><span class="emo">📚</span><div><h3>{esc(ARTICLES[s]["title"])}</h3><div class="sub">{esc(ARTICLES[s]["tag"])}</div></div></div><div class="go">阅读 →</div></a>' for s in related_slugs[:2])
        body = f"""<span class="badge">{esc(r['cat'])}</span>
<h1>{r['emo']} {esc(r['name'])}</h1>
<p class="lead">{esc(r['summary'])}</p>
<div class="tags">{''.join(f'<span>{esc(t)}</span>' for t in r['tags'])}</div>
<h2>示例评分</h2>
<div class="table-wrap"><table><thead><tr><th>维度</th><th>占位评分</th></tr></thead><tbody>{dims}<tr><td>综合</td><td class="score">{r['score']:.1f} / 10.0</td></tr></tbody></table></div>
<h2>适合的用途</h2><p>{esc(r['fit'])}</p>
<h2>参考优势</h2><ul>{pros}</ul>
<h2>需要注意</h2><ul>{cons}</ul>
<h2>不太适合</h2><p>{esc(r['notfit'])}</p>
<div class="note">本页品牌、评分与描述均为演示占位，不构成购买建议；正式推荐前请结合真实试用、官方条款与使用场景复核。</div>
<div class="related"><h2>相关指南</h2><div class="cards">{related_html}</div></div>"""
        (BASE / "reviews" / f"{r['slug']}.html").write_text(page(r["name"], f"{r['name']}示例评测：{r['summary']}", f"reviews/{r['slug']}.html", body), encoding="utf-8")

# ---------- 文章 ----------
def write_articles():
    for slug, a in ARTICLES.items():
        sections = ""
        for h, paras in a["sections"]:
            sections += f"<h2>{esc(h)}</h2>" + "".join(f"<p>{esc(p)}</p>" for p in paras)
        related_html = "".join(f'<a class="card" href="{s}.html"><div class="row"><span class="emo">📚</span><div><h3>{esc(ARTICLES[s]["title"])}</h3><div class="sub">{esc(ARTICLES[s]["tag"])}</div></div></div><div class="go">阅读 →</div></a>' for s in a["related"])
        body = f"""<span class="badge">{esc(a['tag'])}</span>
<h1>{esc(a['title'])}</h1>
<p class="lead">{esc(a['lead'])}</p>
{sections}
<div class="note">本文为通用选型方法演示，不推荐任何具体服务商，也不包含注册返利、购买链接或社媒引流内容。</div>
<div class="related"><h2>相关阅读</h2><div class="cards">{related_html}</div></div>"""
        (BASE / f"{slug}.html").write_text(page(a["title"], a["lead"], f"{slug}.html", body), encoding="utf-8")

# ---------- 首页 ----------
def write_index():
    pick_cards = ""
    for i, r in enumerate(REVIEWS[:8], start=1):
        icon = f"pi-{i}"
        pick_cards += f"""<article class="card">
  <div class="row"><span class="emo">{r['emo']}</span><div><h3>{esc(r['name'])}</h3><div class="sub">{esc(r['cat'])}</div></div></div>
  <p>{esc(r['summary'])}</p>
  <div class="tags">{''.join(f'<span>{esc(t)}</span>' for t in r['tags'])}</div>
  <p>示例综合评分：<span class="score">{r['score']:.1f}</span> / 10.0</p>
  <a class="go" href="reviews/{r['slug']}.html">查看评测 →</a>
</article>"""

    article_cols = [list(ARTICLES.items())[:6], list(ARTICLES.items())[6:12]]
    blog_html = ""
    for col in article_cols:
        blog_html += "<div class=\"card\"><h2>📝 选型指南</h2>"
        for slug, a in col:
            blog_html += f"""<div style="padding:12px 0;border-top:1px solid var(--line)">
<div class="tags" style="margin:0 0 6px"><span>{esc(a['tag'])}</span><span>{esc(a['date'])}</span></div>
<h3><a href="{slug}.html" style="color:inherit;text-decoration:none">{esc(a['title'])}</a></h3>
<p>{esc(a['lead'])}</p></div>"""
        blog_html += "</div>"

    rows = "".join(
        f"<tr><td>{r['emo']} {esc(r['name'])}</td><td>{esc(r['cat'])}</td><td>{r['metrics']['功能完整度']}</td><td>{r['metrics']['易用性']}</td><td>{r['metrics']['运行稳定性']}</td><td class='score'>{r['score']:.1f}</td></tr>"
        for r in REVIEWS
    )

    scenes = [
        ("🗂️", "办公协作", "文档、表格与团队任务", "reviews/review-office.html"),
        ("📝", "笔记知识", "记录、整理与检索", "reviews/review-note.html"),
        ("🔐", "密码安全", "强密码与账号管理", "reviews/review-password.html"),
        ("☁️", "云盘备份", "文件同步与异地备份", "reviews/review-cloud.html"),
        ("🎨", "设计剪辑", "海报封面与短视频", "reviews/review-design.html"),
        ("💻", "编程助手", "代码解释与片段建议", "reviews/review-code.html"),
    ]
    scene_html = "".join(f'<a class="card" href="{u}"><div class="row"><span class="emo">{e}</span><div><h3>{esc(t)}</h3><div class="sub">{esc(d)}</div></div></div><div class="go">进入 →</div></a>' for e, t, d, u in scenes)

    recent = list(ARTICLES.items())[:5]
    recent_html = "".join(f"<li><time>{esc(a['date'])}</time>{esc(a['title'])}</li>" for slug, a in recent)

    body = f"""
<header style="border-bottom:1px solid var(--line);background:rgba(255,247,241,.92)">
  <div class="wrap" style="display:flex;justify-content:space-between;align-items:center;height:64px">
    <a class="logo" href="/"><span class="logo-mark">豪</span><span>阿豪评测</span></a>
    <nav style="display:flex;gap:4px;font-size:14px">
      <a class="back" href="rankings.html">排行榜</a>
      <a class="back" href="reviews.html">软件评测</a>
      <a class="back" href="compare.html">横向对比</a>
      <a class="back" href="tutorials.html">教程百科</a>
    </nav>
  </div>
</header>
<div class="wrap">
  <section style="padding:34px 0">
    <span class="badge">📊 通用软件服务评测演示 · 更新于 {TODAY}</span>
    <h1>找到适合自己的<br><span style="background:var(--grad);-webkit-background-clip:text;background-clip:text;color:transparent">软件服务</span></h1>
    <p class="lead">按功能完整度、易用性、稳定性与售后支持四个维度整理示例评测、选型指南与对比表。本站为演示模板，品牌、评分与价格均为占位，不构成购买建议。</p>
    <div style="display:flex;gap:12px;flex-wrap:wrap">
      <a class="back" href="rankings.html">🏆 查看排行榜</a>
      <a class="back" href="tutorials.html">📖 新手入门教程</a>
      <a class="back" href="help-center.html">🛠 常见问题排查</a>
    </div>
  </section>

  <section>
    <h2>🔥 精选示例评测</h2>
    <div class="cards" style="margin-top:18px">{pick_cards}</div>
  </section>

  <section style="margin-top:34px">
    <h2>📝 选型指南与百科</h2>
    <div class="cards" style="margin-top:18px">{blog_html}</div>
  </section>

  <section style="margin-top:34px">
    <h2>⚖️ 横向对比表</h2>
    <div class="table-wrap"><table>
      <thead><tr><th>示例产品</th><th>类别</th><th>功能</th><th>易用</th><th>稳定</th><th>综合</th></tr></thead>
      <tbody>{rows}</tbody>
    </table></div>
  </section>

  <section style="margin-top:34px">
    <h2>按场景找工具</h2>
    <div class="cards" style="margin-top:18px">{scene_html}</div>
  </section>

  <section style="margin-top:34px">
    <h2>新手选型四件事</h2>
    <div class="cards" style="margin-top:18px">
      <div class="card"><h3>1. 先明确高频任务</h3><p>写下最常用的三件事，再对照工具功能，避免为用不上的能力付费。</p></div>
      <div class="card"><h3>2. 核对数据导出</h3><p>确认资料能以通用格式导出，避免长期使用后被单一平台绑定。</p></div>
      <div class="card"><h3>3. 试用真实流程</h3><p>用自己的示例资料跑通一次主流程，观察同步、权限和通知是否清楚。</p></div>
      <div class="card"><h3>4. 留意隐私边界</h3><p>敏感信息不随手填入不确定的工具，共享链接用完及时收回权限。</p></div>
    </div>
  </section>

  <section style="margin-top:34px">
    <h2>🕒 最近更新</h2>
    <ul style="margin-top:12px">{recent_html}</ul>
  </section>

  <div class="note">本站为演示站点：所列品牌名称、评分、价格与套餐均为示例占位，不提供注册返利、优惠码、购买链接或第三方社媒引流。正式上线前请替换为真实、合规并经过核实的内容。</div>
</div>
"""
    html = f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>阿豪评测 · 2026 软件服务精选评测</title>
<meta name="description" content="按功能、易用、稳定与支持维度整理的软件服务示例榜单、对比表与选型指南，演示模板，数据为占位。">
<meta name="robots" content="index, follow">
<meta property="og:title" content="阿豪评测 · 2026 软件服务精选评测">
<meta property="og:description" content="通用软件服务评测演示，附对比表、教程与问题排查。">
<meta property="og:type" content="website">
<meta property="og:url" content="{SITE}/">
<link rel="canonical" href="{SITE}/">
<link rel="stylesheet" href="https://miaoda.feishu.cn/fonts/css2?family=Noto+Sans+SC:wght@400;500;700;900&display=swap">
<script type="application/ld+json">{{"@context":"https://schema.org","@type":"WebSite","name":"阿豪评测","description":"通用软件服务示例评测与选型指南","inLanguage":"zh-CN"}}</script>
<style>{CSS}</style>
</head>
<body>{body}<footer>© 2026 阿豪评测 · 演示站点，品牌、评分与价格均为示例占位</footer></body>
</html>"""
    (BASE / "index.html").write_text(html, encoding="utf-8")

# ---------- sitemap ----------
def write_sitemap():
    urls = ["/"]
    urls += [f"/reviews/{r['slug']}.html" for r in REVIEWS]
    urls += [f"/{a}.html" for a in ARTICLES]
    urls += ["/rankings.html", "/reviews.html", "/compare.html", "/tutorials.html", "/wiki.html", "/deals.html", "/methodology.html", "/help-center.html"]
    lines = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for u in urls:
        pri = "1.0" if u == "/" else ("0.8" if u in ("/rankings.html", "/reviews.html", "/compare.html", "/tutorials.html", "/wiki.html", "/help-center.html") else "0.5")
        lines.append(f"  <url><loc>{SITE}{u}</loc><lastmod>{TODAY}</lastmod><changefreq>weekly</changefreq><priority>{pri}</priority></url>")
    lines.append("</urlset>")
    (BASE / "sitemap.xml").write_text("\n".join(lines), encoding="utf-8")

def write_readme():
    text = """# 阿豪评测 · 软件服务评测演示站

橘色明亮风格的纯静态测评榜单站，方向为通用软件服务评测（办公、笔记、任务、云盘、密码、设计、剪辑、编程助手等）。

## 合规口径

- 品牌名称、评分、价格与套餐均为示例占位，不构成购买建议。
- 不挂注册返利、邀请码、代购、第三方购买或社媒引流链接。
- 正式上线前需替换为经过核实的真实信息，并遵守所在地法律法规与平台政策。

## 页面结构

- 首页 `index.html`
- 栏目页：`rankings.html`、`reviews.html`、`compare.html`、`tutorials.html`、`wiki.html`、`deals.html`、`methodology.html`、`help-center.html`
- 评测详情：`reviews/` 下 10 个示例产品页
- 选型文章：根目录 `*-2026.html` 与指南/百科词条页
- `sitemap.xml`、`robots.txt`、`CNAME`、`_redirects` 保持站点发布与域名指向配置

## 技术栈

原生 HTML + CSS，无框架、无构建工具、无后端与数据库；响应式布局，适配手机与桌面端。

## 本地运行

直接用浏览器打开 `index.html` 即可。
"""
    (BASE / "README.md").write_text(text, encoding="utf-8")

if __name__ == "__main__":
    clean()
    write_hubs()
    write_reviews()
    write_articles()
    write_index()
    write_sitemap()
    write_readme()
    print("done")
