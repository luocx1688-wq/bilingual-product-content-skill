# SkillFoundry Pro Kit（开发中）

本目录用于构建区别于公开 MIT 基础 Skill 的增值扩展。**当前仍是开发材料，尚未通过目标客户端完整验收，不代表已完成可售版本。**

## 与免费版的区别

免费版提供通用事实优先的商品文案 Skill。Pro Kit 增加可落地的卖家工作流、结构化资料模板、跨 SKU 审核、双语一致性检查、客服知识库、订单交付 SOP 和发布质量闸门。

## 文件导航

### 工作流
- `workflows/01-product-intake-and-fact-lock.zh-CN.md`：资料采集与事实锁定
- `workflows/02-bilingual-listing-production.zh-CN.md`：双语商品内容生产
- `workflows/03-faq-and-support-knowledge-base.zh-CN.md`：FAQ 与客服知识库
- `workflows/04-customer-onboarding-and-first-run.zh-CN.md`：客户开通与首次使用
- `workflows/05-order-delivery-and-support-runbook.zh-CN.md`：订单交付与客服运行

### 模板
- `templates/seller-intake-form.zh-CN.md`：卖家商品资料采集表
- `templates/bulk-sku-import-template.csv`：批量 SKU 导入
- `templates/faq-knowledge-base-template.csv`：FAQ 知识库
- `templates/bilingual-consistency-audit.zh-CN.md`：双语一致性审查报告
- `templates/customer-quickstart.zh-CN.md`：买家快速上手
- `templates/product-page-copy-structure.zh-CN.md`：商品页结构
- `templates/support-macro-library.zh-CN.md`：客服快捷回复
- `templates/release-notes-template.zh-CN.md`：版本更新记录

### 提示词、案例与质量保证
- `prompt-library/`：可复用任务提示词
- `examples/`：使用虚构数据的完整演示，包括 USB 配件、家居收纳、服饰和电子转接配件
- `qa/pro-kit-acceptance-tests.zh-CN.md`：15 项验收场景
- `qa/manual-acceptance-run-sheet.zh-CN.md`：人工测试记录表
- `templates/product-release-manifest.json`：当前版本清单草案

## 推荐使用顺序
1. 阅读买家快速上手说明。
2. 填写卖家资料采集表，并为每个 SKU 独立建档。
3. 运行资料采集与事实锁定流程。
4. 生成商品文案并进行双语一致性审查。
5. 建立 FAQ 知识库和客服快捷回复。
6. 发布前执行质量闸门，并由商品负责人签字确认。

## 使用边界
- 不生成或补造商品事实、认证、性能、功效、兼容性或客户评价。
- 不保证平台流量、销量、排名、转化或收入。
- 不包含代登录、未经平台允许的自动发布、自动私信、订单操作或自动发货。
- 具体平台类目、发布和交易规则以执行当日官方规则及账号权限为准。
- 免费基础版与 Pro 增值文件的授权范围应分别查看对应授权说明；不得把公开 MIT 核心包装成独家内容。
- 在所有计划中的付费资产完成、实测并核验前，不将 Pro Kit 宣称为已可交付商品。


### 授权、支持与数据安全
- [商业使用说明（草案）](legal/PRO-COMMERCIAL-USE-NOTES.zh-CN.md)：区分公开基础版与 Pro 增值文件，并说明建议授权边界。
- [买家支持与版本更新政策](POLICIES/SUPPORT-AND-UPDATES.zh-CN.md)：支持范围、缺陷优先级、更新原则及待填写的真实服务入口。
- [商品资料脱敏指南](POLICIES/PRODUCT-DATA-PRIVACY-GUIDE.zh-CN.md)：最小化输入、脱敏、共享和误上传处理。
- [缺陷与产品反馈报告模板](templates/defect-and-feedback-report.zh-CN.md)：用于提交可复现、已脱敏的问题。

以上政策文件仍是销售前草案。正式销售前必须复核授权文本、补全真实支持入口，并确认销售页面与实际服务一致。


### 品类演示案例
- [家居收纳：可折叠布艺收纳箱](examples/fictional-home-storage-case.zh-CN.md)
- [服饰：基础款圆领短袖 T 恤](examples/fictional-apparel-case.zh-CN.md)
- [电子配件：USB-C 转 USB-A 转接头](examples/fictional-electronics-accessory-case.zh-CN.md)

这些案例全部使用虚构输入，重点演示品类特有的缺失字段、风险主张和发布前补证要求；不可作为真实客户案例或真实商品参数。


## 本地结构检查（维护者工具）

仓库根目录执行：

```bash
python pro-kit/scripts/validate_pro_kit.py
```

该脚本检查版本清单 JSON、清单文件是否存在、README 相对链接、虚构案例必备章节和 15 项 QA 编号。它只做仓库结构检查，不会运行目标模型/客户端，也不能证明平台类目或数字交付资格。GitHub Actions 会在 Pro Kit 相关变更时自动运行同一检查。


### 公开仓库许可边界（重要）
- [公开仓库许可边界与 Pro 商业化阻断项](legal/PUBLIC-REPOSITORY-LICENSE-BOUNDARY.zh-CN.md)：当前仓库根目录有 MIT License，公开的 Pro Kit 文件不可直接宣传为独家专有付费内容。
- 目前的 Pro 商业使用说明是草案，不构成对既有 MIT 许可的撤销或限制。
- 如需推出真正独立的付费版，必须先完成法律审查，并建立独立交付边界和原创增值内容。


### English buyer materials
- `templates/customer-quickstart.en-US.md` — English first-run guide and prompts.
- `POLICIES/SUPPORT-AND-UPDATES.en-US.md` — English support/update policy draft; complete real support channel and service details before sale.

### QA execution protocol
- `qa/pro-kit-acceptance-tests.zh-CN.md` now includes reproducible P01–P15 prompts, required/forbidden behaviors, severity, and explicit pass/fail rules.
- These are test instructions, not test results. The manual run sheet remains NOT RUN until target-client evidence is recorded.
