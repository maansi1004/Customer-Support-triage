# Generation Rules

Version: 1.0

---

# Purpose

This document defines how synthetic customer support tickets are generated to ensure diversity, consistency, and realism.

The objective is to simulate real-world Hinglish customer interactions while avoiding repetitive or template-like samples.

Each scenario in `scenario_catalog.md` should generate approximately **12–15 unique tickets** following these rules.

---

# Generation Pipeline

Each scenario is expanded using controlled linguistic variations.

```
Scenario
      │
      ▼
Writing Style
      │
      ▼
Language Mix
      │
      ▼
Typo Injection
      │
      ▼
Emotion
      │
      ▼
Final Ticket
```

---

# Variation Types

Every scenario must include multiple writing styles.

| Type | Target |
|------|---------|
| Short | 2 |
| Long | 2 |
| Hinglish | 2 |
| English-heavy | 2 |
| Hindi-heavy | 1 |
| Typo-rich | 2 |
| Emotional | 1 |
| Polite | 1 |

Total ≈ 13 variations per scenario.

---

# 1. Short Messages

Characteristics

- 3–6 words
- Direct
- Chat-like

Examples

payment fail hogya

refund nhi aya

order late hai

OTP nahi aa raha

---

# 2. Long Messages

Characteristics

- Multiple clauses
- More context
- Natural storytelling

Example

Kal maine order place kiya tha. Payment successful ho gaya tha but order confirm hi nahi hua. Paisa account se deduct ho gaya hai.

---

# 3. Hinglish

Mix Hindi and English naturally.

Example

payment fail hogya paisa cut gya

---

# 4. English-heavy

Majority English with some Hindi.

Example

Payment failed but paisa got deducted.

---

# 5. Hindi-heavy (Roman Script)

Mostly Hindi words written in Roman script.

Example

paisa kat gaya lekin order bana hi nahi

---

# 6. Typo-rich

Include common user abbreviations.

Allowed examples

nhi

krdo

pls

plz

paymnt

amt

accnt

frm

bt

msg

Examples

paymnt fail hogya

refund kb ayga

ordr nhi aya

---

# 7. Emotional

Express frustration or urgency naturally.

Examples

Ye teesri baar hua hai.

Bahut frustration ho rahi hai.

Please help.

This is unacceptable.

---

# 8. Polite

Examples

Please check.

Kindly help.

Can someone assist me?

Thank you.

---

# Sentence Length Distribution

| Length | Percentage |
|---------|------------|
| Short (3–6 words) | 25% |
| Medium (7–12 words) | 50% |
| Long (13–25 words) | 25% |

---

# Language Distribution

Target dataset composition

| Language Style | Percentage |
|----------------|------------|
| Hinglish | 50% |
| English-heavy | 25% |
| Hindi-heavy | 15% |
| Typo-rich | 10% |

---

# Urgency Distribution

| Urgency | Percentage |
|----------|------------|
| Low | 30% |
| Medium | 40% |
| High | 30% |

---

# Numeric Variations

Financial values should vary.

Examples

₹99

₹199

₹499

₹999

₹1500

₹2500

₹5000

₹10000

Avoid repeating the same amount.

---

# Time Variations

Examples

5 min

30 minutes

2 hours

Yesterday

3 din

1 week

---

# Platform Variations

Use multiple product contexts.

Examples

Food delivery

Grocery delivery

E-commerce

Wallet

Subscription

Ride booking

Bill payment

---

# Duplicate Prevention

Do not generate semantically identical tickets.

Example

❌

payment fail hogya

payment fail ho gaya

payment fail hogaya

Only one should remain unless there is meaningful linguistic diversity.

---

# Realism Rules

Every generated ticket should resemble a real customer support message.

Avoid

Dear Sir,

Respected Team,

I hope this email finds you well.

Use

refund kab milega

payment fail hogya

order abhi tak nahi aaya

---

# Allowed Emojis

Maximum one emoji.

Examples

😭

😡

🙏

Avoid excessive emoji usage.

---

# Punctuation

Allow

...

??

!!

Avoid excessive punctuation.

---

# Manual Review Checklist

Every generated sample must satisfy:

✓ Intent is correct

✓ Urgency is correct

✓ Natural wording

✓ No grammatical overcorrection

✓ No duplicate

✓ Fits assigned scenario

✓ Fits writing style

---

# Target Dataset Statistics

Total samples

≈1000

Intent classes

8

Scenarios

≈78

Average variations per scenario

≈13

Average sentence length

8–12 words

Average code-mixing ratio

40–60%
