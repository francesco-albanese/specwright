# Data Model: {{SPEC_NAME}}

This file is optional. Populate it only when the feature specifically requires a data model.

## Entities

<!-- One section per entity/struct/table -->

### [Entity Name]

**User-Facing**: yes | no | partial(<persona-id>, <persona-id>)

| Field | Type | Constraints | Description | UI-Visible |
| ----- | ---- | ----------- | ----------- | ---------- |
|       |      |             |             |            |

**Indexes**: <!-- List indexes and their purpose -->

**Soft delete**: yes | no

---

## Relationships

<!-- How entities relate to each other -->

| From | To  | Type | Cardinality | Cascade |
| ---- | --- | ---- | ----------- | ------- |
|      |     |      |             |         |

---

## State Machines

<!-- For stateful entities, define valid transitions -->

### [Entity Name] States

| From State | To State | Trigger | Guard Condition |
| ---------- | -------- | ------- | --------------- |
|            |          |         |                 |

**Terminal states**: <!-- States with no outgoing transitions -->

---

## Migrations

<!-- Database migration notes, ordering constraints, rollback strategy -->

| Migration | Description | Reversible | Dependencies |
| --------- | ----------- | ---------- | ------------ |
|           |             |            |              |
