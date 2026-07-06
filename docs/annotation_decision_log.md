# Annotation Decision Log

Version: 1.0

---

# Purpose

This document records ambiguous annotation cases encountered during dataset creation.

The objective is to ensure that similar customer support tickets receive consistent labels throughout the dataset.

Whenever multiple intents appear in a single ticket, annotators should refer to this document before assigning labels.

---

# General Annotation Principle

Every ticket receives exactly **one Intent** and **one Urgency**.

Choose the customer's **primary goal**, not every problem mentioned.

---

# Decision Rules

---

## Rule 1

Current customer objective takes priority.

Example

Text

Order cancel kiya tha lekin refund nahi mila.

Intent

Refund

Reason

Cancellation has already happened.
The customer's current objective is obtaining the refund.

---

## Rule 2

Root cause determines the intent.

Text

App crash ho rahi hai payment ke time.

Intent

Technical Issue

Reason

Payment failed because of a technical problem.

---

## Rule 3

Financial loss has highest priority.

Text

Payment fail hua aur paisa cut gaya.

Intent

Payment Failure

Urgency

High

Reason

Customer experienced immediate financial loss.

---

## Rule 4

Questions are not complaints.

Text

Refund policy kya hai?

Intent

General Query

Urgency

Low

Reason

Customer requests information only.

---

## Rule 5

Refund discussion overrides Order Issue after delivery is complete.

Text

Wrong product mila.
Return bhi kar diya.
Refund nahi mila.

Intent

Refund

Reason

Current issue concerns the refund.

---

## Rule 6

Complaint is about service quality.

Text

Delivery boy rude tha.

Intent

Complaint

Reason

No operational issue exists.
Customer reports poor experience.

---

## Rule 7

Order Issue concerns fulfilment.

Text

Wrong item deliver hua.

Intent

Order Issue

Reason

Customer's primary concern is the order.

---

## Rule 8

Technical Issue concerns application behaviour.

Text

Checkout button kaam nahi kar raha.

Intent

Technical Issue

Reason

Software malfunction.

---

## Rule 9

Account Issue concerns identity or authentication.

Text

OTP nahi aa raha.

Intent

Account Issue

Reason

Authentication failure.

---

## Rule 10

Cancellation concerns customer's desire to stop an order or service.

Text

Order cancel karna hai.

Intent

Cancellation

Reason

Customer requests cancellation.

---

# Urgency Guidelines

High

Examples

Money deducted

Account hacked

Order marked delivered but missing

OTP unavailable

App unusable

Examples

payment fail hogya paisa cut gya

mera account hack ho gaya

---

Medium

Examples

Refund pending

Order delayed

Wrong item delivered

Cancel button not working

Examples

refund kab milega

order preparing mein atka hua hai

---

Low

Examples

Policy questions

Delivery charges

Coupon information

Restaurant timings

Examples

delivery charges kitne hain

COD available hai kya

---

# Edge Cases

---

Case 1

Text

Payment fail hua.
Refund bhi nahi mila.

Intent

Payment Failure

Reason

Refund depends on payment issue.
Primary problem occurred during payment.

---

Case 2

Text

Order late tha aur delivery boy rude tha.

Intent

Order Issue

Reason

Operational issue affects customer more directly than service quality.

---

Case 3

Text

Order cancel nahi ho raha aur paisa bhi cut gaya.

Intent

Payment Failure

Reason

Financial loss takes precedence.

---

Case 4

Text

App crash ho rahi hai aur login bhi nahi ho raha.

Intent

Technical Issue

Reason

Application instability is the primary issue.

---

Case 5

Text

Account lock ho gaya aur OTP bhi nahi aa raha.

Intent

Account Issue

Reason

Both belong to same intent.

---

# Label Consistency Checklist

Before finalizing any annotation:

✓ Primary customer objective identified

✓ Exactly one intent assigned

✓ Urgency follows guidelines

✓ Scenario exists in scenario catalog

✓ No duplicate annotation rule violated

---

# Future Updates

Any new ambiguous cases should be added here before modifying annotation rules.

This document serves as the single source of truth for annotation consistency.
