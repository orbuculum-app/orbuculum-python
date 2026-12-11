# CreateTransactionRequest

Request body for creating a new transaction. At least one amount (sender_amount or receiver_amount) must be provided. A provided amount must be greater than zero; a zero or negative amount answers 422 on its own field (\"Sender amount must be greater than zero.\" / \"Receiver amount must be greater than zero.\"). A note (sender_account_id equal to receiver_account_id with both amounts 0) is exempt. The `dt` field is optional — when omitted or empty, the server fills it with the current UTC datetime (Y-m-d H:i:s). The `dt` field accepts multiple input formats (space-separated `Y-m-d H:i:s`, ISO 8601 with `T`, RFC 3339 with `Z` or `±HH:MM` offset); responses always return `Y-m-d H:i:s`. For cross-currency transactions provide exactly one amount; the other is derived at the transaction-date rate and forex is 0. Providing both amounts computes forex from the implied rate — two equal amounts on a cross-currency pair create phantom forex. (OMM-2148) When both accounts use the same currency the amounts must be equal; send one and the backend copies it (BE-125).

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**list_scope** | [**TransactionListScope**](TransactionListScope.md) |  | [optional] 
**workspace_id** | **int** | Workspace ID | 
**sender_account_id** | **int** | Sender account ID | 
**receiver_account_id** | **int** | Receiver account ID | 
**sender_amount** | **str** | Sender amount. Optional if receiver_amount is provided. Must be greater than zero (except in a note). Decimal value serialized as string to preserve precision (typically 2 decimal places, e.g. \&quot;100.00\&quot;); avoids JSON float rounding. For a cross-currency transaction, send only this OR receiver_amount (not both) to keep forex at 0. For a same-currency transaction the two amounts must be equal (a different pair returns 422). | [optional] 
**receiver_amount** | **str** | Receiver amount. Optional if sender_amount is provided. Must be greater than zero (except in a note). Decimal value serialized as string to preserve precision (typically 2 decimal places, e.g. \&quot;85.50\&quot;); avoids JSON float rounding. For a cross-currency transaction, send only this OR sender_amount (not both) to keep forex at 0. For a same-currency transaction the two amounts must be equal (a different pair returns 422). | [optional] 
**rate_fixed** | **str** | How a single-amount edit of this cross-currency transaction behaves. off: the other amount is recomputed at the date&#39;s exchange rate. keep_rate: the other amount is recomputed from the stored ratio of the two amounts, so the agreed rate holds. keep_amount: the other amount stays, so the implied rate moves. refuse: a single-amount edit is rejected with 422. Sending both amounts always stores them as sent. Not available on same-currency, intermediary, commission or synchronized transactions, or on occurrences of a scheduled transaction. Edits arriving through workspace sync are not covered. Absent leaves the stored value unchanged. | [optional] 
**is_refund** | **bool** | BE-468: a refund of a purchase, booked from the cost account back to a money or debt account. Allowed only on that pair; absent means false. | [optional] 
**refund_of_transaction_id** | **int** | BE-468: the original purchase this refund returns: a transaction of this workspace whose receiver is this refund&#39;s sender. Needs is_refund &#x3D; true. Optional. | [optional] 
**dt** | **datetime** | Transaction date and time. Accepted input formats: \&quot;YYYY-MM-DD HH:MM:SS\&quot; (space-separated, no timezone), \&quot;YYYY-MM-DDTHH:MM:SS\&quot; (ISO 8601), \&quot;YYYY-MM-DDTHH:MM:SSZ\&quot; (UTC), \&quot;YYYY-MM-DDTHH:MM:SS+HH:MM\&quot; (with timezone offset). Stored and returned as YYYY-MM-DD HH:MM:SS (UTC). When omitted or empty, the server fills it with the current UTC datetime. Note: when input contains an embedded timezone, the optional &#x60;timezone&#x60; field must not also be set (HTTP 422). A date-only value &#x60;YYYY-MM-DD&#x60; is also accepted; it is stored as &#x60;YYYY-MM-DD 00:00:00&#x60; and marked time-unset (&#x60;timeUnset:true&#x60; in responses), rendered with a stable calendar date regardless of &#x60;X-Timezone&#x60; (any &#x60;timezone&#x60; field is ignored for a date-only value). Required on a note, with a time. | [optional] 
**project_id** | **int** | Project ID — optional. If omitted (or null/empty), the workspace&#39;s default label is used. HISTORICAL: maps to label_id in DB. | [optional] 
**comment** | **str** | Transaction comment | [optional] 
**description** | **str** | Transaction description. Ignored on a note: use actual_balance. | [optional] 
**actual_balance** | **str** | Note only: the actual balance of the account at dt, a decimal string. A note is a transaction with sender_account_id &#x3D; receiver_account_id and both amounts 0; it needs comment or actual_balance, and dt with a time. Refused on any other transaction. | [optional] 
**done** | **str** | Transaction status (true/false). Defaults to true when not specified. | [optional] [default to 'true']
**commission_applied** | **bool** | Whether commission should be applied | [optional] 
**apikey** | **str** | Idempotency key of this transaction, unique per account: a repeat on a transaction that shares its sending or its receiving account is refused with HTTP 409 and writes nothing, on dry_run too. The 409 comes whether or not the repeat&#39;s payload equals the original, and its body carries no id of the original. The same key on transactions with no account in common is allowed. To find the original use GET /api/transaction/get?apikey&#x3D;&lt;key&gt; (the oldest transaction with the key; 404 when absent) or GET /api/transaction/list?apikey&#x3D;&lt;key&gt;. On a transaction through an intermediary account the key is stored on the first leg only; a commission has no key of its own. Keys containing &#39;connection:&#39; are reserved for inter-workspace links. Batch create (POST /api/transaction/create-batch) derives a key for rows sent without one and answers a row whose key already exists with status already_existed and the original&#39;s id (not an error); a single create never derives a key. | [optional] 
**sender_commission** | [**CommissionData**](CommissionData.md) |  | [optional] 
**receiver_commission** | [**CommissionData**](CommissionData.md) |  | [optional] 
**intermediary_account_id** | **int** | Intermediary account ID for linked intermediary transactions | [optional] 
**intermediary_amount** | **str** | Intermediary leg amount (required when intermediary_account_id is set). A leg whose two accounts share a currency must carry equal amounts (BE-125). | [optional] 
**commission_appliance** | **bool** | Commission appliance deduction flag (true/false; 1/0 also accepted) | [optional] 
**timezone** | **str** | IANA timezone for datetime conversion (e.g., Europe/Kyiv) | [optional] 
**account_id** | **int** | Account ID for enriched response with transactions and summary | [optional] 
**leg1_sender_commission** | [**CommissionData**](CommissionData.md) |  | [optional] 
**leg1_receiver_commission** | [**CommissionData**](CommissionData.md) |  | [optional] 
**leg2_sender_commission** | [**CommissionData**](CommissionData.md) |  | [optional] 
**leg2_receiver_commission** | [**CommissionData**](CommissionData.md) |  | [optional] 
**dry_run** | **bool** | When true, validate + compute without persisting. Response is HTTP 200 with preview:true and computed preview_data instead of HTTP 201. No DB writes, no cache invalidation, no journal log, no balance-queue insert. Default false. The apikey is checked as on a real create (a used key answers 409) but not reserved: a later real create with the same key is not a repeat. | [optional] [default to False]
**allow_duplicate** | **bool** | BE-403: write this keyless create even if it is a possible duplicate (same sending and receiving account, same amounts, dates within 1 day). Ignored when apikey is set. The row records that the override was used. | [optional] [default to False]
**source** | **str** | BE-58: origin of the save. Only the literal \&quot;modal\&quot; has any effect — it, together with a non-empty &#x60;subtab&#x60;, records the caller&#39;s Add-modal mode preference (project_user.last_add_mode) so the next modal open reproduces it. Any other value, or omission, writes nothing. The guarantee is by payload, not by caller: no caller-identity check exists. An unknown value is ignored, never a 422. | [optional] 
**subtab** | **str** | BE-66: the transaction-modal sub-tab this write came from. Selects the slot eligibility rules and, for the Custom tab (custom), exempts the write from the direction floor. Optional — its ABSENCE is not an exemption, the floor still applies. Edit-only sub-tabs (editing, edit_double_income, edit_double_expenses, edit_any) are rejected. Also read by BE-58 together with &#x60;source&#x60; &#x3D; \&quot;modal\&quot; to record the Add-modal mode preference (project_user.last_add_mode): &#x60;custom&#x60; records Custom, any other value records typed. | [optional] 

## Example

```python
from orbuculum_client.models.create_transaction_request import CreateTransactionRequest

# TODO update the JSON string below
json = "{}"
# create an instance of CreateTransactionRequest from a JSON string
create_transaction_request_instance = CreateTransactionRequest.from_json(json)
# print the JSON string representation of the object
print(CreateTransactionRequest.to_json())

# convert the object into a dict
create_transaction_request_dict = create_transaction_request_instance.to_dict()
# create an instance of CreateTransactionRequest from a dict
create_transaction_request_from_dict = CreateTransactionRequest.from_dict(create_transaction_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


