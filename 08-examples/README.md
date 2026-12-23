# Eighteen worked changes

All examples use synthetic data. Product rules, thresholds, service and queue names, identifiers and operational decisions are invented for the exercises. References to public technologies, currencies and payment systems provide realistic test conditions. They imply no particular implementation, affiliation or institutional policy.

Choose a case. Each contains 14 records and a case index. The specifications, source material, checks and evidence plan sit at the case root. The four worked outputs sit in each case’s `outputs/` folder. Start with the agent input or follow the complete sequence from intake. The change number scopes all local IDs. Every scenario is independent. The sizes describe change structure rather than importance.

**Guided walkthrough** · Follow the numbered records in sequence, including the links into and back out of `outputs/`. See [an intent review](PAY-106/outputs/Intent-Review.md), [a feature review](PAY-106/outputs/Feature-Review.md), [a readiness assessment](PAY-106/outputs/Readiness.md) and [a sample PR](PAY-106/outputs/Sample-PR.md).

**Independent assessment** · Provide the inputs for the current stage only. Withhold the corresponding worked output. An approved decision from an earlier stage can be a required input at a later stage. The expected evidence register defines what must be observed and starts empty.

| Case | Route | Size | Units | BV | TV | Direct entry |
|---|---|---|---|---|---|---|
| [PAY-101 · Show a network-accepted payment as processing](PAY-101/README.md) | Product route | XS | 1 | 5 | 5 | [Feature](PAY-101/Feature-Spec.md) · [Agent](PAY-101/Agent-Spec.md) · [Units](PAY-101/Work-Units.md) |
| [PAY-102 · Prevent duplicate payment instructions on simultaneous retry](PAY-102/README.md) | Product route | L | 5 | 5 | 11 | [Feature](PAY-102/Feature-Spec.md) · [Agent](PAY-102/Agent-Spec.md) · [Units](PAY-102/Work-Units.md) |
| [PAY-103 · Filter payment history by debit or credit](PAY-103/README.md) | Product route | S | 3 | 6 | 6 | [Feature](PAY-103/Feature-Spec.md) · [Agent](PAY-103/Agent-Spec.md) · [Units](PAY-103/Work-Units.md) |
| [PAY-104 · Schedule a one-off SGD remittance](PAY-104/README.md) | Product route | L | 10 | 10 | 8 | [Feature](PAY-104/Feature-Spec.md) · [Agent](PAY-104/Agent-Spec.md) · [Units](PAY-104/Work-Units.md) |
| [PAY-105 · Validate an SGD beneficiary before saving](PAY-105/README.md) | Product route | M | 4 | 5 | 6 | [Feature](PAY-105/Feature-Spec.md) · [Agent](PAY-105/Agent-Spec.md) · [Units](PAY-105/Work-Units.md) |
| [PAY-106 · Build a daily payment limit service from scratch](PAY-106/README.md) | Product route | XL | 8 | 6 | 7 | [Feature](PAY-106/Feature-Spec.md) · [Agent](PAY-106/Agent-Spec.md) · [Units](PAY-106/Work-Units.md) |
| [PAY-107 · Connect domestic transfers to a new clearing network](PAY-107/README.md) | Product route | L | 6 | 5 | 7 | [Feature](PAY-107/Feature-Spec.md) · [Agent](PAY-107/Agent-Spec.md) · [Units](PAY-107/Work-Units.md) |
| [PAY-108 · Partition transaction history without losing global uniqueness](PAY-108/README.md) | Service-owner route | L | 6 | 5 | 6 | [Feature](PAY-108/Feature-Spec.md) · [Agent](PAY-108/Agent-Spec.md) · [Units](PAY-108/Work-Units.md) |
| [PAY-109 · Extract transfer amount validation without changing decisions](PAY-109/README.md) | Service-owner route | S | 3 | 5 | 5 | [Feature](PAY-109/Feature-Spec.md) · [Agent](PAY-109/Agent-Spec.md) · [Units](PAY-109/Work-Units.md) |
| [PAY-110 · Enforce account grants on saved payee lists](PAY-110/README.md) | Product route | M | 4 | 6 | 5 | [Feature](PAY-110/Feature-Spec.md) · [Agent](PAY-110/Agent-Spec.md) · [Units](PAY-110/Work-Units.md) |
| [PAY-111 · Reduce transaction search latency on high-volume accounts](PAY-111/README.md) | Service-owner route | L | 5 | 5 | 5 | [Feature](PAY-111/Feature-Spec.md) · [Agent](PAY-111/Agent-Spec.md) · [Units](PAY-111/Work-Units.md) |
| [PAY-112 · Move the receipt service to the approved Spring Boot 3.x baseline](PAY-112/README.md) | Service-owner route | M | 4 | 5 | 6 | [Feature](PAY-112/Feature-Spec.md) · [Agent](PAY-112/Agent-Spec.md) · [Units](PAY-112/Work-Units.md) |
| [PAY-113 · Show the bank trace on a completed transfer receipt](PAY-113/README.md) | Product route | XL | 7 | 5 | 5 | [Feature](PAY-113/Feature-Spec.md) · [Agent](PAY-113/Agent-Spec.md) · [Units](PAY-113/Work-Units.md) |
| [PAY-114 · Review and approve a corporate payment in Angular](PAY-114/README.md) | Product route | M | 4 | 5 | 6 | [Feature](PAY-114/Feature-Spec.md) · [Agent](PAY-114/Agent-Spec.md) · [Units](PAY-114/Work-Units.md) |
| [PAY-115 · Rename or remove a saved beneficiary on iOS](PAY-115/README.md) | Product route | M | 4 | 7 | 6 | [Feature](PAY-115/Feature-Spec.md) · [Agent](PAY-115/Agent-Spec.md) · [Units](PAY-115/Work-Units.md) |
| [PAY-116 · Confirm an Android payment and recover a lost result](PAY-116/README.md) | Product route | M | 5 | 6 | 8 | [Feature](PAY-116/Feature-Spec.md) · [Agent](PAY-116/Agent-Spec.md) · [Units](PAY-116/Work-Units.md) |
| [PAY-117 · Post and reverse a transfer in the core banking ledger](PAY-117/README.md) | Product route | L | 6 | 5 | 6 | [Feature](PAY-117/Feature-Spec.md) · [Agent](PAY-117/Agent-Spec.md) · [Units](PAY-117/Work-Units.md) |
| [PAY-118 · Process IBM MQ return notices without duplicate investigations](PAY-118/README.md) | Product route | L | 6 | 5 | 7 | [Feature](PAY-118/Feature-Spec.md) · [Agent](PAY-118/Agent-Spec.md) · [Units](PAY-118/Work-Units.md) |

**Counting** · Unit and check totals above cover main assignments. PAY-113 includes four additional implementation specs with their own local checks. PAY-104 and PAY-106 use linked workstream views. Do not count those views as new assignments or additional work units.

[Back to start](../README.md)
