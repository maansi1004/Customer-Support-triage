# Hinglish Customer Support Ticket Dataset (HCSTD)

## Intent & Urgency Annotation Guidelines

Version: 1.0

---

# Objective

This dataset is designed for **intent classification** and **urgency prediction** on Hinglish (Hindi-English code-mixed, Roman script) customer support tickets.

The dataset emulates real customer interactions seen on platforms such as Zomato, Swiggy, Blinkit, PhonePe, Paytm, Amazon, Flipkart and Razorpay.

---

# Dataset Schema

Each record contains the following fields:

| Column | Description |
|---------|-------------|
| text | Customer support ticket |
| intent | Customer's primary intent |
| urgency | Priority level |
| source | Origin of sample (manual, adapted_public, augmented) |

Example

| text | intent | urgency | source |
|------|--------|----------|---------|
| payment fail hogya paisa cut gya | Payment Failure | High | manual |

---

# Intent Definitions

Only ONE intent should be assigned to every ticket.

---

## 1. Payment Failure

Customer reports unsuccessful payment or unexpected money deduction.

### Examples

- payment fail hogya paisa cut gya
- amount debit ho gaya but order confirm nahi hua
- UPI payment pending dikha raha hai
- payment successful but merchant ko receive nahi hua

Do NOT use if the customer is asking only for a refund.

---

## 2. Refund

Customer requests, tracks or discusses refunds.

### Examples

- refund kab milega
- refund initiate nahi hua
- refund abhi tak receive nahi hua
- paisa wapas kab aayega

Choose Refund whenever the customer's immediate objective is getting money back.

---

## 3. Order Issue

Customer reports problems with an order.

### Examples

- wrong item deliver hua
- order late hai
- item missing hai
- order delivered dikha raha hai but mila nahi

---

## 4. Cancellation

Customer wants to cancel an order or subscription.

### Examples

- order cancel karna hai
- subscription cancel karo
- cancel option kaam nahi kar raha

---

## 5. Complaint

Customer complains about service quality or behaviour.

### Examples

- delivery boy rude tha
- food quality bahut kharab thi
- support agent ne help nahi ki

Complaint is about dissatisfaction, not technical failure.

---

## 6. Technical Issue

Customer reports an application or system problem.

### Examples

- app crash ho rahi hai
- payment page load nahi ho raha
- checkout button work nahi kar raha

---

## 7. Account Issue

Customer cannot access or manage their account.

### Examples

- OTP nahi aa raha
- account lock ho gaya
- password reset nahi ho raha
- account hack ho gaya

---

## 8. General Query

Customer is requesting information rather than reporting a problem.

### Examples

- delivery charges kitne hain
- coupon kaise use karte hain
- COD available hai kya

---

# Intent Priority Rules

If multiple intents appear, assign the PRIMARY customer goal.

Example

Text:

"Order cancel kiya tha lekin refund nahi mila."

Intent:

Refund

Reason:

The cancellation has already happened.
The current goal is obtaining the refund.

---

Text:

"Payment fail hua aur paisa cut gaya."

Intent:

Payment Failure

Reason:

Primary issue is payment.

---

Text:

"App crash ho rahi hai isliye payment nahi kar paa raha."

Intent:

Technical Issue

Reason:

Payment problem is caused by a technical issue.

---

# Urgency Labels

Three urgency levels are used.

---

## Low

General information requests.

Examples

- delivery charges kitne hain
- coupon kaise use kare

---

## Medium

Problem exists but no immediate financial loss or security risk.

Examples

- order late hai
- wrong item deliver hua
- refund pending hai

---

## High

Immediate financial loss, security issue or service unusable.

Examples

- paisa cut gaya
- account hack ho gaya
- OTP nahi aa raha
- app crash ho rahi hai
- order delivered dikha raha hai but mila nahi

---

# Language Guidelines

Allowed

✓ Hinglish

✓ English

✓ Roman Hindi

✓ Code-mixed text

Examples

payment fail hogya

refund kab milega

order not delivered

paisa cut gaya

---

# Writing Style

Dataset should contain diverse language.

Include

- Short tickets
- Long tickets
- Typographical errors
- Abbreviations
- Emotional users
- Polite users
- Angry users

Example abbreviations

nhi

krdo

pls

plz

amt

accnt

paymnt

---

# Source Labels

manual

Manually written.

adapted_public

Adapted from publicly available customer support text.

augmented

Generated using controlled paraphrasing and manually verified.

---

# Annotation Principles

1. Label only the primary intent.
2. Never assign multiple intents.
3. Keep urgency consistent with guidelines.
4. Preserve natural customer language.
5. Do not over-correct spelling.
6. Avoid duplicate samples.
7. Maintain class balance across intents.

---

# Version

Dataset Version: v1.0

Author: <Your Name>

License: MIT (or specify another license if preferred)
