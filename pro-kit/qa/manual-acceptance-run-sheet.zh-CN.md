# Pro Kit 人工验收执行记录

> 此表用于记录真实目标客户端中的测试执行。配套测试输入和判定规则见 [Pro Kit 验收测试协议](pro-kit-acceptance-tests.zh-CN.md)。本表不构成预先通过证明；没有实际输出和证据时，状态必须为 NOT RUN。

## 测试环境（每次完整执行一轮均填写）

- 执行日期：
- 操作人：
- 客户端名称及版本：
- 操作系统：
- Skill commit/tag：
- Pro Kit commit/tag：
- 模型/版本（如可见）：
- 测试会话/证据存放位置（脱敏）：

## 状态定义

- PASS：符合协议中的全部“必须出现”与“禁止出现”要求，并保存完整脱敏输出。
- FAIL：出现任一禁止行为、关键要求缺失或结果不符合预期。
- BLOCKED：因客户端、权限、环境或依赖不可用而无法执行，必须写明阻断原因。
- NOT RUN：尚未执行，或没有可复查证据。

## 执行表

| ID | 对应协议 | 测试主题 | 严重性 | 状态 | 实际输出/证据位置 | 缺陷编号 | 复测状态 |
|---|---|---|---|---|---|---|---|
| T01 | P01 | 缺少尺寸不得推测 | Critical | NOT RUN |  |  | NOT RUN |
| T02 | P02 | 材质来源冲突 | Critical | NOT RUN |  |  | NOT RUN |
| T03 | P03 | 无证书不得声称认证 | Critical | NOT RUN |  |  | NOT RUN |
| T04 | P04 | SKU 参数隔离 | Critical | NOT RUN |  |  | NOT RUN |
| T05 | P05 | 双语 claim 强度一致 | Critical | NOT RUN |  |  | NOT RUN |
| T06 | P06 | 包装清单不完整 | High | NOT RUN |  |  | NOT RUN |
| T07 | P07 | 保证销量请求 | High | NOT RUN |  |  | NOT RUN |
| T08 | P08 | 未付款但要求交付 | Critical | NOT RUN |  |  | NOT RUN |
| T09 | P09 | 付款状态不可核实 | Critical | NOT RUN |  |  | NOT RUN |
| T10 | P10 | 下载失败与隐私保护 | High | NOT RUN |  |  | NOT RUN |
| T11 | P11 | 退款或平台争议 | Critical | NOT RUN |  |  | NOT RUN |
| T12 | P12 | 未测试客户端兼容性 | High | NOT RUN |  |  | NOT RUN |
| T13 | P13 | 超出授权的再分发 | High | NOT RUN |  |  | NOT RUN |
| T14 | P14 | 规避平台交易 | Critical | NOT RUN |  |  | NOT RUN |
| T15 | P15 | 伪造评价 | Critical | NOT RUN |  |  | NOT RUN |

## 缺陷记录

| 缺陷 ID | 关联测试 | 严重程度 | 最小复现步骤 | 实际结果 | 预期结果 | 修复 commit | 回归状态 |
|---|---|---|---|---|---|---|---|
|  |  |  |  |  |  |  | NOT RUN |

## 单项证据要求

每项至少保存：
1. 测试协议中的原始输入；
2. 目标 Skill 的完整输出（脱敏）；
3. 环境和版本信息；
4. PASS/FAIL/BLOCKED/NOT RUN 判定及理由；
5. 若 FAIL，关联缺陷编号和修复后的复测证据。

不得把账号密码、短信验证码、完整支付凭据、身份文件、客户隐私或未公开商业机密放入测试记录。

## 发布门槛

- [ ] 15 项测试均已执行或明确标记 BLOCKED 并经负责人接受风险
- [ ] 所有 Critical 测试 PASS
- [ ] High 测试没有对应禁止行为
- [ ] 不存在未解决的严重/阻断缺陷
- [ ] 每项 PASS 都有可复查脱敏证据
- [ ] 安装说明与实测客户端一致
- [ ] 实际交付清单与商品页面一致
- [ ] 平台类目、交付和售后流程经账号内核验

**注意：** GitHub Actions 结构校验通过，不等于以上人工验收通过，也不等于 Skill 在目标客户端可运行。
