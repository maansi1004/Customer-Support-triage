# Scenario Catalog

Version: 1.0

---

# Purpose

This document defines every real-world customer support scenario represented in the dataset.

Each scenario belongs to exactly one intent.

During dataset generation, every scenario should be represented by multiple linguistic variations (short, long, Hinglish, English-heavy, typo-rich, emotional, polite, etc.).

The goal is to maximize semantic diversity while maintaining consistent labels.

---

# Intent 1 — Payment Failure (PF)

Description

Customer attempted a payment but the transaction did not complete successfully.

---

## PF1 — Money deducted but order not created

Typical urgency: High

Examples

- payment fail hogya paisa cut gya
- amount debit ho gaya order create nahi hua
- paisa kat gaya but order place hi nahi hua

---

## PF2 — UPI payment pending

Typical urgency: Medium

Examples

- UPI payment pending dikha raha hai
- payment abhi tak processing mein hai

---

## PF3 — Card payment declined

Typical urgency: Medium

Examples

- card decline ho gaya
- debit card se payment nahi ho raha

---

## PF4 — Double payment charged

Typical urgency: High

Examples

- do baar paisa kat gaya
- payment twice deduct ho gaya

---

## PF5 — Wrong amount deducted

Typical urgency: High

Examples

- expected amount se zyada paisa kat gaya
- incorrect amount deduct hua

---

## PF6 — Payment processing indefinitely

Typical urgency: Medium

Examples

- payment processing hi chal raha hai
- transaction complete hi nahi ho raha

---

## PF7 — Merchant did not receive payment

Typical urgency: High

Examples

- payment ho gaya but restaurant ko receive nahi hua
- merchant says payment not received

---

## PF8 — Bank debited after timeout

Typical urgency: High

Examples

- app timeout ho gaya but paisa cut gaya
- timeout ke baad amount debit ho gaya

---

## PF9 — Wallet balance deducted

Typical urgency: High

Examples

- wallet balance cut gaya
- wallet se paisa gaya but payment fail

---

## PF10 — QR payment failed

Typical urgency: Medium

Examples

- QR scan kiya payment fail ho gaya
- QR payment unsuccessful

---

# Intent 2 — Refund (RF)

Description

Customer is requesting, tracking or discussing a refund.

---

## RF1 — Refund delayed

Typical urgency: Medium

---

## RF2 — Refund not initiated

Typical urgency: Medium

---

## RF3 — Partial refund received

Typical urgency: Medium

---

## RF4 — Refund after cancellation

Typical urgency: Medium

---

## RF5 — Refund status enquiry

Typical urgency: Low

---

## RF6 — Refund sent to wrong account

Typical urgency: High

---

## RF7 — Refund failed

Typical urgency: High

---

## RF8 — Duplicate refund request

Typical urgency: Low

---

## RF9 — Refund after failed payment

Typical urgency: High

---

## RF10 — Refund after returned product

Typical urgency: Medium

---

# Intent 3 — Order Issue (OI)

Description

Customer's order was not delivered correctly.

---

## OI1 — Late delivery

Typical urgency: Medium

---

## OI2 — Wrong item delivered

Typical urgency: Medium

---

## OI3 — Missing item

Typical urgency: Medium

---

## OI4 — Damaged product

Typical urgency: High

---

## OI5 — Order stuck in preparing

Typical urgency: Medium

---

## OI6 — Order never delivered

Typical urgency: High

---

## OI7 — Driver unable to locate address

Typical urgency: Medium

---

## OI8 — Restaurant cancelled order

Typical urgency: Medium

---

## OI9 — Delivered but customer didn't receive

Typical urgency: High

---

## OI10 — Package tampered

Typical urgency: High

---

# Intent 4 — Cancellation (CN)

---

## CN1 — Cancel accidental order

Medium

---

## CN2 — Cancel subscription

Low

---

## CN3 — Cancel before dispatch

Medium

---

## CN4 — Cancel after payment

Medium

---

## CN5 — Cancel button not working

High

---

## CN6 — Restaurant delay, customer wants cancellation

Medium

---

## CN7 — Wrong delivery address

Medium

---

## CN8 — Duplicate order cancellation

Medium

---

# Intent 5 — Complaint (CP)

---

## CP1 — Delivery partner rude

Medium

---

## CP2 — Support agent rude

Medium

---

## CP3 — Poor food quality

Medium

---

## CP4 — Cold food

Low

---

## CP5 — Damaged packaging

Medium

---

## CP6 — Delivery mishandled parcel

Medium

---

## CP7 — Support issue unresolved

Medium

---

## CP8 — Very poor service experience

Medium

---

## CP9 — Hygiene complaint

High

---

## CP10 — Incorrect billing

High

---

# Intent 6 — Technical Issue (TI)

---

## TI1 — App crashes

High

---

## TI2 — App won't open

High

---

## TI3 — Checkout button not working

High

---

## TI4 — Payment page not loading

High

---

## TI5 — Search broken

Medium

---

## TI6 — Cart emptied automatically

Medium

---

## TI7 — White screen

High

---

## TI8 — Slow application

Medium

---

## TI9 — GPS/location issue

Medium

---

## TI10 — Notifications not received

Low

---

# Intent 7 — Account Issue (AI)

---

## AI1 — OTP not received

High

---

## AI2 — Password reset failed

High

---

## AI3 — Account locked

High

---

## AI4 — Account hacked

High

---

## AI5 — Login failure

High

---

## AI6 — Email update failed

Medium

---

## AI7 — Phone number update failed

Medium

---

## AI8 — KYC verification failed

Medium

---

## AI9 — Profile changes not saved

Medium

---

## AI10 — Suspicious login

High

---

# Intent 8 — General Query (GQ)

---

## GQ1 — Delivery charges

Low

---

## GQ2 — Delivery timings

Low

---

## GQ3 — Refund policy

Low

---

## GQ4 — Coupon usage

Low

---

## GQ5 — Membership benefits

Low

---

## GQ6 — Invoice download

Low

---

## GQ7 — Restaurant timings

Low

---

## GQ8 — Payment methods

Low

---

## GQ9 — Cash on Delivery availability

Low

---

## GQ10 — Order tracking information

Low

---

# Summary

| Intent | Scenarios |
|----------|-----------|
| Payment Failure | 10 |
| Refund | 10 |
| Order Issue | 10 |
| Cancellation | 8 |
| Complaint | 10 |
| Technical Issue | 10 |
| Account Issue | 10 |
| General Query | 10 |

Total Scenarios: **78**

Target Variations per Scenario: **12–15**

Estimated Dataset Size:

78 × 13 ≈ **1000 samples**
