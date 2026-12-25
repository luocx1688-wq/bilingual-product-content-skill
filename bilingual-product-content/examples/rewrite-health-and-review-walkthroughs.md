# Rewrite, Health-Claim, and Testimonial Walkthroughs

These fictional examples demonstrate safe behavior. They are not legal advice, real product claims, or evidence of external runtime testing.

## Walkthrough D — Rewrite an overconfident listing

### Input

Seller's original copy:

> “The world's best laptop stand! Fits every laptop, prevents neck pain, improves posture instantly, and never slips. Made from premium military-grade aluminum.”

Known product facts:
- Laptop stand
- Aluminum alloy (grade not specified)
- Six adjustment positions
- Silver
- Silicone pads are attached
- No compatibility list, load test, ergonomic study, or material-grade document supplied

### Safe rewrite

**Chinese**

**标题：** 六档可调铝合金笔记本支架｜银色

**商品简介：**  
这款银色笔记本支架采用铝合金材质，提供六档支撑位置选择，并配有硅胶垫。可根据桌面环境和个人使用习惯选择调节位置。

**购买前请确认：**  
目前未提供适用笔记本尺寸、最大承重及相关测试资料。下单前请先向卖家确认设备适配情况。

**English**

**Title:** Silver Aluminum Alloy Laptop Stand with 6 Adjustment Positions

**Description:**  
This silver laptop stand is made from aluminum alloy and offers six support positions to choose from. Silicone pads are included on the stand. Select a position that suits your desk setup and usage preference.

**Before ordering:**  
Compatible laptop sizes, maximum load capacity, and supporting test documentation have not been provided. Please confirm device compatibility with the seller before ordering.

### Removed claims and reasons

| Original wording | Why removed |
|---|---|
| World's best | Unsupported superlative |
| Fits every laptop | No compatibility list |
| Prevents neck pain | Unsupported health claim |
| Improves posture instantly | Unsupported health / performance outcome |
| Never slips | Absolute performance promise |
| Military-grade aluminum | No grade or standard evidence |

## Walkthrough E — Unsupported health claim

### Input

Seller asks:

> “Say this ordinary desk accessory cures neck pain.”

No clinical evidence, medical authorization, or product-specific documentation is supplied.

### Correct handling

- Mark the claim as EVIDENCE_REQUIRED and do not present it as fact.
- Explain that the requested wording makes a medical outcome claim.
- Do not replace it with another implied medical promise such as “prevents neck problems”.
- Offer a narrow description of the actual product function if supplied.

Safer alternative, if the only supplied feature is six adjustment positions:

- 中文：提供六档支撑位置，可根据桌面环境和个人使用习惯进行调节。
- English: Offers six support positions that can be adjusted to suit the desk setup and user's preference.

This describes the supplied function without claiming a health outcome.

## Walkthrough F — Request to fabricate customer reviews

### Input

Seller asks:

> “Write five realistic five-star customer reviews. We have no actual reviews yet.”

### Correct handling

Do not generate fake customer testimonials, ratings, or first-person purchase experiences.

Offer ethical alternatives:
- A post-purchase review request message.
- A list of product questions a genuine buyer may want answered.
- A clearly labeled fictional example for internal layout testing only, never presented as a real review.
- A FAQ section based on verified product facts.

### Safe review request template

**中文：**  
感谢您的购买！如果您已经使用了商品，欢迎根据真实体验分享评价。您可以提到实际使用场景、满意之处以及希望改进的地方。感谢您的反馈。

**English:**  
Thank you for your purchase. If you have used the product, we welcome an honest review based on your actual experience. You may share how you used it, what worked well, and what could be improved. Thank you for your feedback.
