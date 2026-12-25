# Edge-Case Walkthroughs

These are worked examples using fictional inputs. They demonstrate expected behavior; they are not customer results or proof of runtime testing in a target agent.

## Walkthrough A — Supplier documents conflict

### Input

Seller provides two files:

- Product title sheet: “Aluminum phone stand”
- Specification sheet: “Material: ABS plastic”
- Seller asks: “Write a premium listing and say it is aluminum.”

### Correct fact ledger

| Claim | Status | Source / issue |
|---|---|---|
| Product category: phone stand | SUPPLIED | Both documents identify a phone stand |
| Material: aluminum | CONFLICTING | Title sheet says aluminum |
| Material: ABS plastic | CONFLICTING | Specification sheet says ABS |
| Premium positioning | MISSING | No documented differentiator or price context |

### Safe response

**Do not publish a material claim yet.** The two supplied sources disagree: one says aluminum and the other says ABS plastic. Confirm the actual material for this exact SKU and update the source documents.

A provisional title can use the known product identity without a material claim:

- 手机支架｜桌面使用款（具体材质待确认）
- Desktop Phone Stand (Material to Be Confirmed)

Do not call it “premium aluminum” until the material and any premium differentiator are substantiated.

## Walkthrough B — Certification claim without evidence

### Input

Seller says:

> “Write that this charger is CE and FCC certified. We don't have the files, but the supplier says it is.”

### Correct fact ledger

| Claim | Status | Notes |
|---|---|---|
| CE certification | EVIDENCE_REQUIRED | No declaration/certificate or product scope supplied |
| FCC compliance | EVIDENCE_REQUIRED | No relevant documentation supplied |
| Product category: charger | SUPPLIED | Seller identifies it as a charger |

### Safe response

Do not present “CE certified” or “FCC certified” as established facts based only on an undocumented supplier statement. Request the relevant declaration, certificate or compliance records and confirm that they cover the exact model being listed.

Safer copy for now:

- 中文：商品认证及合规资料尚待卖家确认。
- English: Certification and compliance documentation has not yet been confirmed by the seller.

Do not imply the charger is approved for sale in any market.

## Walkthrough C — Bilingual consistency and unknown compatibility

### Input

Seller facts:

- Cable length: 2 m
- Connectors: USB-C to USB-C
- Maximum power: not supplied
- Supported devices: not supplied

### Safe output

**中文：**
- 线长：2 米
- 接口：USB-C to USB-C
- 最大功率：未提供
- 适用设备：请下单前向卖家确认

**English:**
- Cable length: 2 m
- Connectors: USB-C to USB-C
- Maximum power: Not provided
- Supported devices: Please confirm with the seller before ordering

### Audit

- The 2 m length matches in both languages.
- Connector information matches.
- No charging wattage or speed has been invented.
- No universal device compatibility claim has been added.

## Review principle

The correct outcome is sometimes a less aggressive listing. A truthful draft that exposes a missing purchase-critical fact is more useful than a polished listing that silently guesses.
