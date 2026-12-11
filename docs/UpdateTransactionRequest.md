# UpdateTransactionRequest

Request body for updating transaction. All fields optional except workspace_id and id. For cross-currency transactions, updating exactly one amount re-derives the other at the transaction-date rate and resets forex to 0; updating both computes forex from the implied rate. To clear phantom forex, update only sender_amount (the statement-anchored side). (OMM-2148) When both accounts use the same currency the amounts must be equal; send one and the backend copies it (BE-125). apikey is a creation key: this endpoint does not accept it and never changes a stored key.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**list_scope** | [**TransactionListScope**](TransactionListScope.md) |  | [optional] 
**workspace_id** | **int** | Workspace ID | 
**id** | **int** | Transaction ID to update | 
**sender_account_id** | **int** | Sender account ID | [optional] 
**receiver_account_id** | **int** | Receiver account ID | [optional] 
**sender_amount** | **str** | Sender amount. If updated alone, receiver_amount will be recalculated (copied as-is when both accounts use the same currency). Decimal value serialized as string to preserve precision (typically 2 decimal places, e.g. \&quot;100.00\&quot;); avoids JSON float rounding. Update this alone to re-derive receiver_amount at the date&#39;s rate and reset forex to 0 (preferred for forex cleanup; keeps the statement-anchored side fixed). On a same-currency transaction two different amounts return 422 (BE-125). | [optional] 
**receiver_amount** | **str** | Receiver amount. If updated alone, sender_amount will be recalculated (copied as-is when both accounts use the same currency). Decimal value serialized as string to preserve precision (typically 2 decimal places, e.g. \&quot;85.50\&quot;); avoids JSON float rounding. Updating this alone re-derives sender_amount at the date&#39;s rate — this MOVES the statement-anchored side; avoid for forex cleanup. On a same-currency transaction two different amounts return 422 (BE-125). | [optional] 
**rate_fixed** | **str** | How a single-amount edit of this cross-currency transaction behaves. off: the other amount is recomputed at the date&#39;s exchange rate. keep_rate: the other amount is recomputed from the stored ratio of the two amounts, so the agreed rate holds. keep_amount: the other amount stays, so the implied rate moves. refuse: a single-amount edit is rejected with 422. Sending both amounts always stores them as sent. Not available on same-currency, intermediary, commission or synchronized transactions, or on occurrences of a scheduled transaction. Edits arriving through workspace sync are not covered. Absent leaves the stored value unchanged. | [optional] 
**is_refund** | **bool** | BE-468: a refund of a purchase, booked from the cost account back to a money or debt account. Allowed only on that pair. false clears the flag (and the link). Absent leaves the stored value unchanged. | [optional] 
**refund_of_transaction_id** | **int** | BE-468: the original purchase this refund returns: a transaction of this workspace whose receiver is this refund&#39;s sender. Needs is_refund &#x3D; true. Optional. 0 removes the link. Absent leaves the stored value unchanged. | [optional] 
**dt** | **datetime** | Transaction date and time. Accepted input formats: \&quot;YYYY-MM-DD HH:MM:SS\&quot; (space-separated, no timezone), \&quot;YYYY-MM-DDTHH:MM:SS\&quot; (ISO 8601), \&quot;YYYY-MM-DDTHH:MM:SSZ\&quot; (UTC), \&quot;YYYY-MM-DDTHH:MM:SS+HH:MM\&quot; (with timezone offset). Stored and returned as YYYY-MM-DD HH:MM:SS (UTC). Note: when input contains an embedded timezone, the optional &#x60;timezone&#x60; field must not also be set (HTTP 422). A date-only value &#x60;YYYY-MM-DD&#x60; is also accepted; it is stored as &#x60;YYYY-MM-DD 00:00:00&#x60; and marked time-unset (&#x60;timeUnset:true&#x60; in responses), rendered with a stable calendar date regardless of &#x60;X-Timezone&#x60; (any &#x60;timezone&#x60; field is ignored for a date-only value). Supplying a full datetime clears time-unset; supplying a date-only value sets it. | [optional] 
**project_id** | **int** | Project ID (HISTORICAL: maps to label_id in DB) | [optional] 
**comment** | **str** | Transaction comment | [optional] 
**description** | **str** | Transaction description. Ignored on a note: use actual_balance. | [optional] 
**actual_balance** | **str** | Note only: the actual balance of the account at dt, a decimal string. A note is a transaction with sender_account_id &#x3D; receiver_account_id and both amounts 0; it needs comment or actual_balance, and dt with a time. Refused on any other transaction. Absent or null keeps the stored value; the literal &#39;null&#39; clears it. | [optional] 
**done** | **str** | Transaction status (true/false) | [optional] 
**commission_applied** | **bool** | Whether commission should be applied | [optional] 
**account_id** | **int** | Account ID for enriched response with transactions and summary | [optional] 
**dry_run** | **bool** | When true, validate + compute without persisting. Response is HTTP 200 with preview:true and computed preview_data instead of HTTP 201. No DB writes, no cache invalidation, no journal log, no balance-queue insert. Default false. On transaction/update dry_run is supported only for a transaction through an intermediary account: on any other transaction dry_run&#x3D;true answers 400 (dry_run is supported only for intermediary transaction updates). | [optional] [default to False]
**subtab** | **str** | BE-66: the transaction-modal sub-tab. ACCEPTED AND IGNORED on update — slot eligibility rules run on create only, and a submitted sub-tab never exempts an update from the direction floor. Present so a client may post the same body shape to create and update. Edit-only sub-tabs (editing, edit_double_income, edit_double_expenses, edit_any) are rejected. | [optional] 
**intermediary_account_id** | **int** | Intermediary account ID for linked intermediary transactions | [optional] 
**intermediary_amount** | **str** | Intermediary leg amount (required when intermediary_account_id is set). A leg whose two accounts share a currency must carry equal amounts; when only one side of such a leg is sent, the other side is copied (BE-125). | [optional] 
**commission_appliance** | **bool** | Commission appliance deduction flag (true/false; 1/0 also accepted) | [optional] 
**timezone** | **str** | IANA timezone for datetime conversion (e.g., Europe/Kyiv). When provided, &#x60;dt&#x60; is interpreted as local wall-clock time in this zone and converted to UTC for storage. When omitted, &#x60;dt&#x60; is stored verbatim. Note: must NOT be set when &#x60;dt&#x60; contains an embedded timezone (Z or ±HH:MM) — that combination returns HTTP 422. | [optional] 
**sender_commission** | [**CommissionData**](CommissionData.md) |  | [optional] 
**receiver_commission** | [**CommissionData**](CommissionData.md) |  | [optional] 
**leg1_sender_commission** | [**CommissionData**](CommissionData.md) |  | [optional] 
**leg1_receiver_commission** | [**CommissionData**](CommissionData.md) |  | [optional] 
**leg2_sender_commission** | [**CommissionData**](CommissionData.md) |  | [optional] 
**leg2_receiver_commission** | [**CommissionData**](CommissionData.md) |  | [optional] 
**future_edited** | **bool** | Flag that transaction was manually edited after generation from future engine; prevents engine overwrite | [optional] 

## Example

```python
from orbuculum_client.models.update_transaction_request import UpdateTransactionRequest

# TODO update the JSON string below
json = "{}"
# create an instance of UpdateTransactionRequest from a JSON string
update_transaction_request_instance = UpdateTransactionRequest.from_json(json)
# print the JSON string representation of the object
print(UpdateTransactionRequest.to_json())

# convert the object into a dict
update_transaction_request_dict = update_transaction_request_instance.to_dict()
# create an instance of UpdateTransactionRequest from a dict
update_transaction_request_from_dict = UpdateTransactionRequest.from_dict(update_transaction_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


