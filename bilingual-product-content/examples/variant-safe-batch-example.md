# Variant-Safe Batch Example — Fictional Product

This example uses fictional product data to demonstrate how the Skill should keep variant-specific facts separate. It is not a real product specification or customer result.

## Seller input

Product family: Reusable storage pouch

Shared facts:
- Material: Food-grade silicone (seller-provided; no test document supplied)
- Closure: Zip seal
- Colors: Clear and blue
- Package: One pouch per order

Variant table:

| SKU | Capacity | Dimensions | Color |
|---|---:|---|---|
| POUCH-S | 500 ml | 12 × 8 cm | Clear |
| POUCH-M | 1,000 ml | 16 × 10 cm | Blue |
| POUCH-L | 1,500 ml | 20 × 12 cm | Clear |

Not supplied:
- Temperature range
- Microwave suitability
- Freezer suitability
- Dishwasher suitability
- Reuse cycle test results
- Certification or food-contact test documents

## 1. Shared facts versus variant-specific facts

| Attribute | Shared across family? | Handling |
|---|---|---|
| Seller-stated silicone material | Yes | SUPPLIED; grade and food-contact evidence not independently verified |
| Zip seal | Yes | SUPPLIED |
| One pouch per order | Yes | SUPPLIED |
| Capacity | No | Keep separate for each SKU |
| Dimensions | No | Keep separate for each SKU |
| Color | No | Keep separate for each SKU |
| Temperature / appliance suitability | Unknown | MISSING |
| Reuse durability | Unknown | MISSING |
| Certification | Unknown | MISSING |

## 2. Variant-safe Chinese copy

**商品标题（示例）：** 硅胶密封收纳袋｜500ml / 1000ml / 1500ml 多规格可选

**商品简介：**  
这款密封收纳袋采用卖家资料所述的硅胶材质，配有拉链式密封结构。提供 500ml、1000ml 和 1500ml 三种容量，请按对应 SKU 选择规格。

**规格对照：**

| SKU | 容量 | 尺寸 | 颜色 |
|---|---:|---|---|
| POUCH-S | 500ml | 12 × 8cm | 透明 |
| POUCH-M | 1000ml | 16 × 10cm | 蓝色 |
| POUCH-L | 1500ml | 20 × 12cm | 透明 |

**购买提示：** 目前未提供耐温范围、微波炉/冰箱/洗碗机适用性及相关检测资料。请勿仅凭“硅胶材质”推断可用于特定温度或电器环境。

## 3. Variant-safe English copy

**Product title (example):** Silicone Zip-Seal Storage Pouch — 500 ml / 1,000 ml / 1,500 ml Options

**Short description:**  
This zip-seal storage pouch is described in the seller-provided information as silicone. Three size options are listed. Select the required SKU and check its corresponding capacity and dimensions before ordering.

**Variant table:**

| SKU | Capacity | Dimensions | Color |
|---|---:|---|---|
| POUCH-S | 500 ml | 12 × 8 cm | Clear |
| POUCH-M | 1,000 ml | 16 × 10 cm | Blue |
| POUCH-L | 1,500 ml | 20 × 12 cm | Clear |

**Please note:** Temperature range, microwave/freezer/dishwasher suitability, and relevant test documentation have not been supplied. Do not infer appliance or temperature suitability from the stated material alone.

## 4. Variant leakage audit

- POUCH-S does not inherit POUCH-M's 1,000 ml capacity.
- POUCH-M does not inherit POUCH-L's 20 × 12 cm dimensions.
- The color is tied to the correct SKU.
- Both languages show the same variant data.
- No temperature or appliance claims are added.
- “Food-grade” remains a seller-supplied claim requiring appropriate evidence before it is promoted as verified.

## 5. What this example demonstrates

A multi-SKU listing can become misleading when shared product-family copy is mixed with variant-specific specifications. The Skill should maintain a fact ledger per SKU and only reuse facts explicitly identified as shared.
